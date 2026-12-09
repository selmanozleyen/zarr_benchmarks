zarrs: zarrs/zarrs main 27f2dc5e (2026-12-09, 0.24.0-dev), every arm.
zarrs-python base for every arm: upstream 4f2e31c (box's base); http/obstore stores dropped (zarrs_storage 0.4 adapters).
- main  = ab/main-27f2      a3b5878  (venv-main)   fd 128
- idx   = ab/main-27f2-idx  022fe30  (venv-idx)    fd 128  sorted axis-0 rows -> Vec<ArraySubset> generic indexer
- runs  = ab/main-27f2-runs a7eed13  (venv-runs)   fd 128  sorted axis-0 rows -> one array-subset partial decode per run
- box   = ab/box-27f2       987cfa5  (venv-box)    8/8, fd 128  fork PR #30 (40dc458) ported; upstream decode_into
zarr 3.4.1, numpy 2.4.0, click 8.3.1 (+pytest, pytest-asyncio) in each venv. Apple M3 8 cores, APFS SSD. Cold: purge before every run.
- boxraw = ab/box-27f2-raw db09946 (venv-boxraw) 8/8, fd 128  box + unsharded bytes is raw + raw when runs average >= 64 KiB
