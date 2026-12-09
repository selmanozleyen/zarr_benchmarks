#!/bin/bash
cd ~/projects/zarr_benchmarks
export PYTHONPATH=src ARMS="main=/private/tmp/claude-501/s/218909399160/scratchpad/venv-main/bin/python::::128 idx=/private/tmp/claude-501/s/218909399160/scratchpad/venv-idx/bin/python::::128 runs=/private/tmp/claude-501/s/218909399160/scratchpad/venv-runs/bin/python::::128 box=/private/tmp/claude-501/s/218909399160/scratchpad/venv-box/bin/python:8:8::128"
CASES="random,csr,csr-slices,chunks@compress_shard,read_all" BEST_OF=5 /private/tmp/claude-501/s/874490569849/scratchpad/venv-driver/bin/python -m zarr_benchmarks.run_benchmark_arms > /Users/selman/projects/zarr_benchmarks/measurements/2026-12-09-zarrs-main/cold.log 2>&1
mv measurements/benchmark_arms.csv /Users/selman/projects/zarr_benchmarks/measurements/2026-12-09-zarrs-main/cold.csv; mv measurements/benchmark_arms.md /Users/selman/projects/zarr_benchmarks/measurements/2026-12-09-zarrs-main/cold.md
git checkout -- measurements/benchmark_arms.csv measurements/benchmark_arms.md
echo RUN_DONE $(date)
