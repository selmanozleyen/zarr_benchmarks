| case | image | n | main024 (s) | box8 (s) | boxfd8 (s) | main024fd (s) | box8 / main024 | boxfd8 / main024 | main024fd / main024 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| read_all | benchmark.zarr | 5 | 0.787 | 0.785 | 0.815 | 0.757 | 1.00 | 1.04 | 0.96 |
| read_all | benchmark_compress.zarr | 5 | 0.233 | 0.236 | 0.230 | 0.249 | 1.01 | 0.98 | 1.07 |
| read_all | benchmark_compress_shard.zarr | 5 | 0.406 | 0.424 | 0.447 | 0.420 | 1.04 | 1.10 | 1.03 |
| chunks c=1 | benchmark_compress_shard.zarr | 5 | 0.490 | 0.606 | 0.343 | 0.486 | 1.24 | 0.70 | 0.99 |
| chunks c=2 | benchmark_compress_shard.zarr | 5 | 0.442 | 0.474 | 0.301 | 0.460 | 1.07 | 0.68 | 1.04 |
| chunks c=4 | benchmark_compress_shard.zarr | 5 | 0.372 | 0.480 | 0.260 | 0.403 | 1.29 | 0.70 | 1.08 |
| chunks c=8 | benchmark_compress_shard.zarr | 5 | 0.340 | 0.468 | 0.250 | 0.341 | 1.38 | 0.74 | 1.00 |
| subchunks c=1 | benchmark_compress_shard.zarr | 5 | 2.476 | 2.450 | 2.295 | 2.415 | 0.99 | 0.93 | 0.98 |
| subchunks c=2 | benchmark_compress_shard.zarr | 5 | 1.166 | 1.070 | 1.071 | 1.130 | 0.92 | 0.92 | 0.97 |
| subchunks c=4 | benchmark_compress_shard.zarr | 5 | 0.875 | 0.657 | 0.568 | 0.563 | 0.75 | 0.65 | 0.64 |
| subchunks c=8 | benchmark_compress_shard.zarr | 5 | 0.858 | 0.437 | 0.399 | 0.461 | 0.51 | 0.46 | 0.54 |
| roundtrip | benchmark.zarr | 5 | 4.110 | 4.104 | 4.188 | 3.141 | 1.00 | 1.02 | 0.76 |
| roundtrip | benchmark_compress.zarr | 5 | 0.572 | 0.556 | 0.576 | 0.563 | 0.97 | 1.01 | 0.98 |
| roundtrip | benchmark_compress_shard.zarr | 5 | 1.273 | 1.324 | 1.450 | 1.294 | 1.04 | 1.14 | 1.02 |
| random 64 | benchmark.zarr | 5 | 0.736 | 0.759 | 0.759 | 0.752 | 1.03 | 1.03 | 1.02 |
| random 64 | benchmark_compress.zarr | 5 | 0.108 | 0.152 | 0.151 | 0.110 | 1.40 | 1.40 | 1.01 |
| random 64 | benchmark_compress_shard.zarr | 5 | 0.479 | 0.405 | 0.306 | 0.480 | 0.85 | 0.64 | 1.00 |
| random 8192 | benchmark_rows_shard.zarr | 5 | 0.565 | 0.789 | 0.408 | 0.564 | 1.40 | 0.72 | 1.00 |
| csr 512 | benchmark_csr.zarr | 5 | 0.178 | 0.120 | 0.067 | 0.180 | 0.67 | 0.38 | 1.02 |
| csr-slices 512 | benchmark_csr.zarr | 5 | 0.309 | 0.166 | 0.133 | 0.113 | 0.54 | 0.43 | 0.36 |

Paths seen (pools line, distinct values per arm):

- read_all / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=1 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=1 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=1 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=1 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=2 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=2 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=2 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=2 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=4 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=4 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=4 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=4 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=8 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- subchunks c=8 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=8 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- subchunks c=8 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
- roundtrip / benchmark.zarr / main024: single pool zarrs 0.2.3
- roundtrip / benchmark.zarr / box8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark.zarr / boxfd8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark.zarr / main024fd: single pool zarrs 0.2.3
- roundtrip / benchmark_compress.zarr / main024: single pool zarrs 0.2.3
- roundtrip / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark_compress.zarr / boxfd8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark_compress.zarr / main024fd: single pool zarrs 0.2.3
- roundtrip / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3
- roundtrip / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3
- roundtrip / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3
- random 64 / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 1
- random 64 / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 64)
- random 64 / benchmark.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 64)
- random 64 / benchmark.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 1
- random 64 / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 1
- random 64 / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 64)
- random 64 / benchmark_compress.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 64)
- random 64 / benchmark_compress.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 1
- random 64 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 1
- random 64 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 4096)
- random 64 / benchmark_compress_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 4096)
- random 64 / benchmark_compress_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 1
- random 8192 / benchmark_rows_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 1
- random 8192 / benchmark_rows_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 6420); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 6453) ...
- random 8192 / benchmark_rows_shard.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 6442); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 6450) ...
- random 8192 / benchmark_rows_shard.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 1
- csr 512 / benchmark_csr.zarr / main024: single pool zarrs 0.2.3 fallbacks 2
- csr 512 / benchmark_csr.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 850); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 858) ...
- csr 512 / benchmark_csr.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 856); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 866) ...
- csr 512 / benchmark_csr.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 2
- csr-slices 512 / benchmark_csr.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- csr-slices 512 / benchmark_csr.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 1024); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 1026) ...
- csr-slices 512 / benchmark_csr.zarr / boxfd8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 1028); (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 1030) ...
- csr-slices 512 / benchmark_csr.zarr / main024fd: single pool zarrs 0.2.3 fallbacks 0
