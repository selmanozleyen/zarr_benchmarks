#!/usr/bin/env python3
"""A synthetic CSR plate: indptr / indices / data, shaped like the Tahoe plates on Lustre.

    python generate_benchmark_csr.py data/benchmark_csr.zarr

Per the plates: ~1,452 nonzeros a row over 62,710 genes, data float32 counts, indices uint16,
inner chunk 91,549 elements, blosc lz4 clevel 3 shuffle. Shards are 128 inner chunks
(11.7M elements) instead of the plates' 178.8M, so the store fits a small machine.
"""
import sys
import numpy as np
import zarr
from zarr.codecs import BloscCodec

ROWS, GENES, NNZ_MEAN, INNER, SHARD_INNER = 100_000, 62_710, 1_452, 91_549, 128
path = sys.argv[1]
rng = np.random.default_rng(0)  # data only; the benchmark's row draws are unseeded
counts = rng.poisson(NNZ_MEAN, ROWS).clip(1, GENES)
indptr = np.concatenate([[0], np.cumsum(counts)]).astype(np.int64)
nnz = int(indptr[-1])
g = zarr.open_group(path, mode="w")
g.create_array("indptr", data=indptr, chunks=(len(indptr),))
blosc = BloscCodec(cname="lz4", clevel=3, shuffle="shuffle")
kw = dict(shape=(nnz,), chunks=(INNER,), shards=(INNER * SHARD_INNER,), compressors=blosc, fill_value=0)
data = g.create_array("data", dtype="float32", **kw)
indices = g.create_array("indices", dtype="uint16", **kw)
step = INNER * SHARD_INNER
row = 0
for start in range(0, nnz, step):
    stop = min(start + step, nnz)
    d = np.empty(stop - start, np.float32); ix = np.empty(stop - start, np.uint16)
    # rows overlapping [start, stop)
    r0 = int(np.searchsorted(indptr, start, side="right")) - 1
    r1 = int(np.searchsorted(indptr, stop, side="left"))
    for r in range(r0, r1):
        lo, hi = int(indptr[r]), int(indptr[r + 1])
        rr = np.random.default_rng(r)  # each row's genes are fixed whichever shard writes it
        genes = np.sort(rr.choice(GENES, hi - lo, replace=False)).astype(np.uint16)
        vals = (1 + rr.geometric(0.6, hi - lo)).astype(np.float32)
        a, b = max(lo, start), min(hi, stop)
        ix[a - start:b - start] = genes[a - lo:b - lo]
        d[a - start:b - start] = vals[a - lo:b - lo]
    data[start:stop] = d
    indices[start:stop] = ix
print(f"Array successfully written to {path}: {ROWS} rows, {nnz} nnz", file=sys.stderr)
