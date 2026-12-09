#!/usr/bin/env python3
"""Read random rows of a CSR group (from generate_benchmark_csr.py) through zarrs-python.

    python zarrs_python_benchmark_csr.py --rows 512 data/benchmark_csr.zarr
    python zarrs_python_benchmark_csr.py --rows 512 --slices data/benchmark_csr.zarr

Rows are drawn afresh on every run, without replacement, sorted. indptr is read before the
clock starts. Default: one integer-array read each of `data` and `indices` over the rows'
elements. --slices: one slice read per row and array, all in flight at once (annbatch's shape).
"""

import asyncio
import os
import timeit

import click
import numpy as np
import zarr
import zarrs
from zarr.storage import LocalStore

zarr.config.set({
    "threading.max_workers": None,
    "array.write_empty_chunks": False,
    "codec_pipeline": {
        "batch_size": 1,
        "path": "zarrs.ZarrsCodecPipeline",
        "validate_checksums": True,
        "store_empty_chunks": False,
        "chunk_concurrent_minimum": 4,
        "chunk_concurrent_maximum": None,
    },
})
for key, var in (
    ("read_workers", "ZARRS_READ_WORKERS"),
    ("decode_workers", "ZARRS_DECODE_WORKERS"), ("file_handle_cache_size", "ZARRS_FD_CACHE"),
    ("read_ahead_bytes", "ZARRS_READ_AHEAD_BYTES"),
):
    if os.environ.get(var):
        zarr.config.set({f"codec_pipeline.{key}": int(os.environ[var])})


@click.command()
@click.option("--rows", "n_rows", type=int, default=512, show_default=True)
@click.option("--slices", is_flag=True, default=False)
@click.argument("path", type=str)
def main(n_rows, slices, path):
    group = zarr.open_group(LocalStore(path, read_only=True), mode="r")
    arrays = [group["data"], group["indices"]]
    fallbacks = [0]
    for a in arrays:
        impl = getattr(a._async_array.codec_pipeline, "python_impl", None)
        if impl is not None:
            python_read = impl.read

            async def counted(*args, _read=python_read, **kwargs):
                fallbacks[0] += 1
                return await _read(*args, **kwargs)

            object.__setattr__(impl, "read", counted)

    indptr = group["indptr"][:]
    n = len(indptr) - 1
    rows = np.sort(np.random.default_rng().choice(n, min(n_rows, n), replace=False))
    starts, stops = indptr[rows], indptr[rows + 1]
    print("Rows", len(rows), "of", n, "nnz", int((stops - starts).sum()))

    start_time = timeit.default_timer()
    if slices:
        async def read_all():
            return await asyncio.gather(*(
                a._async_array.getitem(slice(int(s), int(e)))
                for a in arrays for s, e in zip(starts, stops)
            ))
        parts = asyncio.run(read_all())
        out = [np.concatenate(parts[: len(rows)]), np.concatenate(parts[len(rows):])]
    else:
        idx = np.concatenate([np.arange(s, e) for s, e in zip(starts, stops)])
        out = [a.oindex[idx] for a in arrays]
    elapsed = timeit.default_timer() - start_time
    assert out[0].shape == out[1].shape == ((stops - starts).sum(),)
    print(f"Decoded in {elapsed * 1000.0:.2f}ms")
    internal = getattr(zarrs, "_internal", None)
    pool_sizes = getattr(internal, "pool_sizes", None)
    raw = getattr(internal, "raw_path_stats", None)
    extra = f" jobs(raw,chunk) {raw()}" if raw else ""
    print(f"pools: {pool_sizes() if pool_sizes else 'single pool'} zarrs {zarrs.__version__} fallbacks {fallbacks[0]}{extra} fds {len(os.listdir('/dev/fd'))}")


if __name__ == "__main__":
    main()
