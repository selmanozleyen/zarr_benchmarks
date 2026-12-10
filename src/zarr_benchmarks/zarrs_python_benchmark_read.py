#!/usr/bin/env python3

import numpy as np
import timeit
import asyncio
import click
from functools import wraps
import os
import sys

import zarr
from zarr.storage import LocalStore, FsspecStore
from zarr.core.indexing import BlockIndexer
from zarr.core.buffer import default_buffer_prototype

try:
    import zarrs
except ImportError:  # a zarr-python arm: its own pipeline, configured as upstream's zarr_python script
    zarrs = None
    zarr.config.set({"async.concurrency": 10})
if zarrs is not None:
  zarr.config.set({
    "threading.num_workers": None,
    "array.write_empty_chunks": False,
    "codec_pipeline": {
        'batch_size': 1,
        "path": "zarrs.ZarrsCodecPipeline",
        "validate_checksums": True,
        "store_empty_chunks": False,
        "chunk_concurrent_minimum": 4,
        "chunk_concurrent_maximum": None,
    }
})
# Two-stage builds size their read and decode pools from these; other builds ignore them.
for key, var in (
    ("read_workers", "ZARRS_READ_WORKERS"),
    ("decode_workers", "ZARRS_DECODE_WORKERS"),
    ("read_ahead_bytes", "ZARRS_READ_AHEAD_BYTES"),
    # zarrs_filesystem keeps up to this many files open across reads (0, the default, is off).
    ("file_handle_cache_size", "ZARRS_FILE_HANDLE_CACHE"),
):
    if os.environ.get(var):
        zarr.config.set({f"codec_pipeline.{key}": int(os.environ[var])})


def coro(f):
    @wraps(f)
    def wrapper(*args, **kwargs):
        return asyncio.run(f(*args, **kwargs))

    return wrapper

# annbatch 0.4.0 `annbatch/utils.py`, verbatim: one indexer over many contiguous slices,
# each slice's chunk projections re-based onto one output along axis 0.
class MultiBasicIndexer(zarr.core.indexing.Indexer):
    """Custom indexer to enable joint fetching of disparate slices"""

    def __init__(self, indexers: list[zarr.core.indexing.Indexer]):
        self.shape = (sum(i.shape[0] for i in indexers), *indexers[0].shape[1:])
        self.drop_axes = indexers[0].drop_axes  # maybe?
        self.indexers = indexers

    def __iter__(self):
        total = 0
        for i in self.indexers:
            for c in i:
                out_selection = c[2]
                gap = out_selection[0].stop - out_selection[0].start
                yield type(c)(c[0], c[1], (slice(total, total + gap), *out_selection[1:]), c[3])
                total += gap


def _basic(arr, sel):
    return zarr.core.indexing.BasicIndexer(sel, shape=arr.metadata.shape, chunk_grid=arr._chunk_grid)


async def fetch_dense(dataset, rows, out):
    """annbatch 0.4.0 `Loader._fetch_data_dense`."""
    breaks = np.flatnonzero(np.diff(rows) != 1) + 1
    row_runs = np.split(rows, breaks)
    indexer = MultiBasicIndexer([_basic(dataset, (slice(int(r[0]), int(r[-1]) + 1), Ellipsis)) for r in row_runs])
    prototype = default_buffer_prototype()
    await dataset._get_selection(indexer, prototype=prototype, out=prototype.nd_buffer(out))


async def fetch_sparse(indptr, indices, data, rows, out_data, out_indices):
    """annbatch 0.4.0 `Loader._fetch_data_sparse`: indptr in memory, data and indices gathered."""
    breaks = np.flatnonzero(np.diff(rows) != 1) + 1
    row_runs = np.split(rows, breaks)
    indptr_indices = [indptr[slice(s[0], s[-1] + 2)] for s in row_runs]
    indptr_limits = [slice(i[0].item(), i[-1].item()) for i in indptr_indices]
    indexer_data, indexer_indices = (
        MultiBasicIndexer([_basic(arr, (l,)) for l in indptr_limits]) for arr in [data, indices]
    )
    prototype = default_buffer_prototype()
    await asyncio.gather(
        data._get_selection(indexer_data, prototype=prototype, out=prototype.nd_buffer(out_data)),
        indices._get_selection(indexer_indices, prototype=prototype, out=prototype.nd_buffer(out_indices)),
    )


def axis0_indices(extent, random, unsorted, strided):
    """Indices along axis 0 for a random-access read, drawn afresh on every run."""
    rng = np.random.default_rng()
    if strided:
        return np.arange(rng.integers(strided), extent, strided)
    indices = rng.choice(extent, min(random, extent), replace=False)
    return indices if unsorted else np.sort(indices)


@click.command()
@coro
@click.argument('path', type=str)
@click.option('--concurrent_chunks', type=int, default=None, help='Number of concurrent async chunk reads. Ignored if --read-all is set')
@click.option('--subchunks', is_flag=True, show_default=True, default=False, help='Reader inner-chunk-by-inner-chunk. Ignored if --read-all is set')
@click.option('--read_all', is_flag=True, show_default=True, default=False, help='Read the entire array in one operation.')
@click.option('--random', 'random_k', type=int, default=None, help='Read this many random indices along axis 0 (sorted unless --unsorted).')
@click.option('--unsorted', is_flag=True, show_default=True, default=False, help='With --random, keep the indices in random order.')
@click.option('--strided', type=int, default=None, help='Read every STRIDED-th index along axis 0, from a random offset.')
@click.option('--multi-dense', 'multi_dense', type=int, default=None, help="Read this many random rows the way annbatch's dense fetch does: one MultiBasicIndexer, one out.")
@click.option('--multi-csr', 'multi_csr', type=int, default=None, help="PATH is a CSR group (indptr, indices, data): read this many random rows the way annbatch's sparse fetch does.")
async def main(path, concurrent_chunks, subchunks, read_all, random_k, unsorted, strided, multi_dense, multi_csr):
    # if "benchmark_compress_shard.zarr" in path:
    #     sys.exit(1)

    if path.startswith("http"):
        store = FsspecStore.from_url(url=path) # broken with zarr-python 3.0.0a0
    else:
        store = LocalStore(path, read_only=True)

    if multi_csr:
        group = zarr.open_group(store=store, mode='r')
        indptr = group["indptr"][:]  # annbatch keeps indptr in memory
        data, indices = group["data"]._async_array, group["indices"]._async_array
        fallbacks = [0]
        for arr in (data, indices):
            pipe = arr.codec_pipeline
            if getattr(pipe, "python_impl", None) is not None:
                python_read = pipe.python_impl.read
                async def counted(*a, _r=python_read, **k):
                    fallbacks[0] += 1
                    return await _r(*a, **k)
                object.__setattr__(pipe.python_impl, "read", counted)
        n_rows = len(indptr) - 1
        rows = np.sort(np.random.default_rng().choice(n_rows, multi_csr, replace=False))
        nnz = int((indptr[rows + 1] - indptr[rows]).sum())
        out_data = np.empty(nnz, dtype=data.dtype)
        out_indices = np.empty(nnz, dtype=indices.dtype)
        print("Rows", len(rows), "of", n_rows, "nnz", nnz)
        start_time = timeit.default_timer()
        await fetch_sparse(indptr, indices, data, rows, out_data, out_indices)
        elapsed_ms = (timeit.default_timer() - start_time) * 1000.0
        # Spot-check one row against a plain read, so a wrong fast read cannot pass as fast.
        k = int(np.random.default_rng().integers(len(rows)))
        lo, hi = int(indptr[rows[k]]), int(indptr[rows[k] + 1])
        off = int((indptr[rows[:k] + 1] - indptr[rows[:k]]).sum())
        assert np.array_equal(out_data[off:off + hi - lo], group["data"][lo:hi]), "data mismatch"
        assert np.array_equal(out_indices[off:off + hi - lo], group["indices"][lo:hi]), "indices mismatch"
        print(f"Decoded in {elapsed_ms:.2f}ms")
        pool_sizes = getattr(getattr(zarrs, "_internal", None), "pool_sizes", None)
        print(f"pools: {pool_sizes() if pool_sizes else 'single pool'} zarrs {getattr(zarrs, '__version__', 'none')} fallbacks {fallbacks[0]}" + _shard_jobs() + f" open_files {_open_store_files()}")
        return

    dataset = zarr.open(store=store, mode='r')
    # Count reads handed to zarr-python's own pipeline: a fallback is not a zarrs number.
    fallbacks = [0]
    pipeline = dataset._async_array.codec_pipeline
    if getattr(pipeline, "python_impl", None) is not None:
        python_read = pipeline.python_impl.read
        async def counted(*a, **k):
            fallbacks[0] += 1
            return await python_read(*a, **k)
        object.__setattr__(pipeline.python_impl, "read", counted)

    domain_shape = dataset.shape
    if subchunks:
        chunk_shape = dataset.chunks
    else:
        chunk_shape = dataset.shards or dataset.chunks

    print("Domain shape", domain_shape)
    print("Chunk shape", chunk_shape)
    num_chunks =[(domain + chunk_shape - 1) // chunk_shape for (domain, chunk_shape) in zip(domain_shape, chunk_shape)]
    print("Number of chunks", num_chunks)

    def get_chunk_indexer(chunk_idx, chunk_shape):
        return tuple(slice(i * s, (1 + i) * s) for i, s in zip(chunk_idx, chunk_shape))

    async def chunk_read(indexer):
        return await dataset._async_array.getitem(indexer)

    indices = None
    if random_k or strided:
        indices = axis0_indices(domain_shape[0], random_k, unsorted, strided)
        print("Indices", len(indices), "of", domain_shape[0])

    if multi_dense:
        rows = np.sort(np.random.default_rng().choice(domain_shape[0], multi_dense, replace=False))
        out = np.empty((len(rows), *domain_shape[1:]), dtype=dataset.dtype)
        print("Rows", len(rows), "of", domain_shape[0], "runs", int((np.diff(rows) != 1).sum()) + 1)
        start_time = timeit.default_timer()
        await fetch_dense(dataset._async_array, rows, out)
        elapsed_ms = (timeit.default_timer() - start_time) * 1000.0
        k = int(np.random.default_rng().integers(len(rows)))
        assert np.array_equal(out[k], dataset[int(rows[k])]), "row mismatch"
        print(f"Decoded in {elapsed_ms:.2f}ms")
        pool_sizes = getattr(getattr(zarrs, "_internal", None), "pool_sizes", None)
        print(f"pools: {pool_sizes() if pool_sizes else 'single pool'} zarrs {getattr(zarrs, '__version__', 'none')} fallbacks {fallbacks[0]}" + _shard_jobs() + f" open_files {_open_store_files()}")
        return

    start_time = timeit.default_timer()
    if indices is not None:
        print(dataset.oindex[indices].shape)
    elif read_all:
        print(dataset[:].shape)
    elif concurrent_chunks is None:
        async with asyncio.TaskGroup() as tg:
            for chunk_index in np.ndindex(*num_chunks):
                tg.create_task(chunk_read(get_chunk_indexer(chunk_index, chunk_shape)))
    elif concurrent_chunks == 1:
        for chunk_index in np.ndindex(*num_chunks):
            dataset[get_chunk_indexer(chunk_index, chunk_shape)]
    else:
        semaphore = asyncio.Semaphore(concurrent_chunks)
        async def chunk_read_concurrent_limit(chunk_index):
            async with semaphore:
                return await chunk_read(get_chunk_indexer(chunk_index, chunk_shape))
        async with asyncio.TaskGroup() as tg:
            for chunk_index in np.ndindex(*num_chunks):
                tg.create_task(chunk_read_concurrent_limit(chunk_index))

    elapsed = timeit.default_timer() - start_time
    elapsed_ms = elapsed * 1000.0
    print(f"Decoded in {elapsed_ms:.2f}ms")
    # What was built, not what was asked for: pools are sized by the first read.
    pool_sizes = getattr(getattr(zarrs, "_internal", None), "pool_sizes", None)
    print(f"pools: {pool_sizes() if pool_sizes else 'single pool'} zarrs {getattr(zarrs, '__version__', 'none')} fallbacks {fallbacks[0]}" + _shard_jobs() + f" open_files {_open_store_files()}")


def _shard_jobs() -> str:
    """Whole-shard jobs this process ran, read back from the library when it has the counter."""
    f = getattr(getattr(zarrs, "_internal", None), "whole_shard_jobs", None)
    out = f" shard_jobs {f()}" if f else ""
    g = getattr(getattr(zarrs, "_internal", None), "read_stats", None)
    if g:
        calls, nbytes, reads = g()
        out += f" read_calls {calls} reads {reads} read_bytes {nbytes}"
    return out


def _open_store_files() -> int:
    """Store files this process still holds open: nonzero only if the handle cache arrived."""
    n = 0
    for fd in os.listdir("/proc/self/fd"):
        try:
            if ".zarr/" in os.readlink(f"/proc/self/fd/{fd}"):
                n += 1
        except OSError:
            pass
    return n

if __name__ == "__main__":
    asyncio.run(main())
