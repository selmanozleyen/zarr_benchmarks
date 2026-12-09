| case | image | n | main024 (s) | box64 (s) | box8 (s) | release (s) | box64 / main024 | box8 / main024 | release / main024 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| read_all | benchmark.zarr | 7 | 0.722 | 0.763 | 0.810 | 0.721 | 1.06 | 1.12 | 1.00 |
| read_all | benchmark_compress.zarr | 7 | 0.260 | 0.256 | 0.249 | 0.258 | 0.98 | 0.96 | 0.99 |
| read_all | benchmark_compress_shard.zarr | 7 | 0.462 | 0.443 | 0.450 | 0.441 | 0.96 | 0.97 | 0.95 |
| chunks c=1 | benchmark.zarr | 7 | 0.816 | 0.824 | 0.820 | 0.857 | 1.01 | 1.00 | 1.05 |
| chunks c=2 | benchmark.zarr | 7 | 0.733 | 0.737 | 0.719 | 0.711 | 1.01 | 0.98 | 0.97 |
| chunks c=4 | benchmark.zarr | 7 | 0.732 | 0.745 | 0.735 | 0.740 | 1.02 | 1.00 | 1.01 |
| chunks c=8 | benchmark.zarr | 7 | 0.714 | 0.721 | 0.722 | 0.721 | 1.01 | 1.01 | 1.01 |
| chunks c=1 | benchmark_compress.zarr | 7 | 0.348 | 0.351 | 0.348 | 0.365 | 1.01 | 1.00 | 1.05 |
| chunks c=2 | benchmark_compress.zarr | 7 | 0.211 | 0.220 | 0.212 | 0.224 | 1.04 | 1.01 | 1.06 |
| chunks c=4 | benchmark_compress.zarr | 7 | 0.147 | 0.147 | 0.147 | 0.152 | 1.00 | 1.00 | 1.03 |
| chunks c=8 | benchmark_compress.zarr | 7 | 0.142 | 0.143 | 0.143 | 0.137 | 1.01 | 1.01 | 0.97 |

Paths seen (pools line, distinct values per arm):

- read_all / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- read_all / benchmark_compress_shard.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- read_all / benchmark_compress_shard.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=2 / benchmark_compress.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=2 / benchmark_compress.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=4 / benchmark_compress.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=4 / benchmark_compress.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark_compress.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=8 / benchmark_compress.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark_compress.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=8 / benchmark_compress.zarr / release: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress_shard.zarr / main024: single pool zarrs 0.2.3 fallbacks 0
- chunks c=1 / benchmark_compress_shard.zarr / box64: (64, 64) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress_shard.zarr / box8: (8, 8) zarrs 0.2.3 fallbacks 0 jobs(raw,chunk) (0, 0)
- chunks c=1 / benchmark_compress_shard.zarr / release: single pool zarrs 0.2.3 fallbacks 0
