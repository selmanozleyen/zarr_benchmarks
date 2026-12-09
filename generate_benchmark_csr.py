#!/usr/bin/env python3
"""Generate a CSR matrix as a zarr group: 1-D `data` (float32), `indices` (int32), `indptr`.

    python generate_benchmark_csr.py data/benchmark_csr.zarr

Shaped like a single-cell count matrix read by rows: 262,144 rows, ~350 non-zeros per row,
small-integer counts, zstd, 65,536-element inner chunks in 16 Mi-element shards. A random row
is ~350 elements, so it touches one or two inner chunks and uses ~0.5% of each.
"""

import sys

import click
import numpy as np
import zarr
from zarr.codecs import ZstdCodec


@click.command()
@click.argument("output_path", type=str)
@click.option("--rows", type=int, default=1 << 18, show_default=True)
@click.option("--cols", type=int, default=32768, show_default=True)
@click.option("--nnz-per-row", type=int, default=350, show_default=True)
@click.option("--inner", type=int, default=1 << 16, show_default=True)
@click.option("--shard", type=int, default=1 << 24, show_default=True)
def main(output_path, rows, cols, nnz_per_row, inner, shard):
    rng = np.random.default_rng(0)
    counts = rng.poisson(nnz_per_row, rows).clip(1, cols)
    indptr = np.concatenate([[0], np.cumsum(counts)]).astype(np.int64)
    nnz = int(indptr[-1])
    group = zarr.open_group(output_path, mode="w")
    group.create_array("indptr", data=indptr, chunks=(len(indptr),))
    arrays = {
        name: group.create_array(
            name, shape=(nnz,), chunks=(inner,), shards=(shard,), dtype=dtype,
            compressors=ZstdCodec(level=0), fill_value=0,
        )
        for name, dtype in (("data", "float32"), ("indices", "int32"))
    }
    # Fill shard by shard so memory stays at one shard.
    for start in range(0, nnz, shard):
        stop = min(start + shard, nnz)
        n = stop - start
        arrays["data"][start:stop] = rng.geometric(0.4, n).astype(np.float32)
        arrays["indices"][start:stop] = rng.integers(0, cols, n, dtype=np.int32)
    group.attrs["shape"] = [rows, cols]
    print(f"{rows} rows, {nnz} nnz written to {output_path}", file=sys.stderr)


if __name__ == "__main__":
    main()
