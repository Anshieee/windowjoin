<p align="center"><img src="site/logo.svg" alt="Windowjoin folded timelines" width="80"></p>

# Windowjoin

[![Check](https://github.com/Bloodstride-Labs/windowjoin/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Bloodstride-Labs/windowjoin/actions/workflows/check.yml)
[Playground](https://windowjoin.vercel.app/#lookup) · [Downloads](https://github.com/Bloodstride-Labs/windowjoin/releases/latest) · [API](docs/API.md) · [Measurements](benchmarks/README.md)

**Build a grouped time-series index once and query it across batches.** Windowjoin
returns original row positions from a fixed snapshot. The Blood kernel sorts,
indexes and matches. Small Python bindings accept NumPy and Apache Arrow columns.
The [browser demo](https://windowjoin.vercel.app/) runs the same kernel in WebAssembly.

Use it for repeated event lookups such as finding the most recent quote for a
symbol or the closest sensor reading for a station. Keep the payload separate
and gather only what you need. For SQL joins, [Iceblood](https://github.com/nicosuave/iceblood)
already supports ASOF. See [prior work](docs/PRIOR_ART.md).

## Install 0.3.0

Use **64-bit Python 3.10+ and an x86-64-v3 CPU**. The release includes Windows
x64 and Linux x64 wheels tested on Windows Server 2022 and Ubuntu 24.04.
The Linux wheel is platform-specific and makes no manylinux portability claim.
Choose the matching command. Packages are distributed via GitHub Releases.

```sh
# Windows
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.3.0/windowjoin-0.3.0-py3-none-win_amd64.whl

# Linux
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.3.0/windowjoin-0.3.0-py3-none-linux_x86_64.whl
```

NumPy is a dependency. For Arrow use `python -m pip install "pyarrow>=16"`.

## One history, many probes

```python
from windowjoin import Index

# Unsorted station codes and event times, with two readings at tick 20.
idx = Index([7, 3, 7, 7, 7], [40, 9, 10, 20, 20])

assert idx.query([7, 3, 8], [21, 12, 15]).tolist() == [4, 1, -1]
assert idx.query([7], [20], direction="forward").tolist() == [3]
assert idx.query([7], [30], direction="nearest").tolist() == [4]
assert idx.query([7], [20], allow_exact_matches=False, tolerance=5).tolist() == [-1]

for offset, rows in idx.chunks([7, 3, 7], [15, 9, 41], size=2):
    print(offset, rows)  # 0 [2 1], then 2 [0]
```

- A NumPy miss is **−1**. Mask misses before indexing a payload. Arrow's
  `idx.query_arrow(...)` returns null for a miss and can feed `pyarrow.compute.take`.
- Backward takes the last duplicate, forward the first. Nearest breaks ties
  toward the earlier time. Override with `duplicates="first"` or `"last"`.
- Missing keys skip a history row or produce a probe miss. Use Arrow nulls,
  masked integer columns or NumPy NaT. Times must share a unit. Distances
  remain exact between the signed int64 endpoints.
- An index retains at most 24 bytes per input row in column storage. Share it
  across readers. Size query chunks to bound conversion and output memory.

## Signed groups in 0.3.0

Pass your signed int64 group IDs directly. Blood now builds a bounded mapping
for time-ordered snapshots with widely spaced keys. It checks the entire
key on a hit, so a new ID that shares a slot with a known group still misses.
The same mapping is reused by every query. No Python recoding is needed.

```python
import numpy as np
from windowjoin import Index

t = np.arange(100_000, dtype=np.int64)
station = (t % 128) * 104729 - 1000001
idx = Index(station, t)
assert idx.layout == "packed"
assert idx.query([-1000001, -895272, 17], [256, 256, 256]).tolist() == [256, 129, -1]
```

Packing requires 4,096 or more chronological rows, no validity buffer,
a bounded tick span and at most `min(4096, N // 128)` groups. The general
column implementation preserves semantics on other histories, including
unsorted data. Use `idx.layout` and `idx.nbytes` to inspect the result.
See the [API and storage limits](docs/API.md#packed-chronological-snapshots).

## First batch with widely spaced signed group IDs

Median total milliseconds over five fresh snapshots. Each row includes
conversion, index creation and the first backward lookup on the same runner
for all engines. Lower is better. The previous release was rerun from its
published wheel. Compare numbers within a row, as hardware can vary.

| History / probes | Groups | 0.3.0 | 0.2.0 | pandas | Polars |
|---|---|---:|---:|---:|---:|
| 1M / 1,024 | Uniform | **3.56** | 84.38 | 10.93 | 9.41 |
| 1M / 1,024 | Skew | **3.32** | 23.48 | 9.79 | 11.37 |
| 1M / 1M | Uniform | **23.01** | 191.47 | 34.94 | 23.74 |
| 1M / 1M | Skew | **17.81** | 78.90 | 29.98 | 22.16 |
| 10M / 1,024 | Uniform | **23.82** | 1,002.05 | 42.29 | 79.15 |
| 10M / 1,024 | Skew | **34.83** | 595.95 | 47.20 | 146.20 |

The million-row dense comparison was close. Windowjoin took 23.01 ms
and Polars 23.74 ms. With random full-width IDs, Polars took
23.03 ms and Windowjoin 23.93 ms. With 65,536 groups, the
column fallback took 215.73 ms and pandas took 53.14 ms.
For a one-off dense join, measure with your own key distribution.

[First-call ranges](benchmarks/FIRST.md) · [Release comparison](benchmarks/CHANGES.md) ·
[1, 10 and 100 batches](benchmarks/RESULTS.md) · [Other match rules](benchmarks/MODES.md) ·
[Protocol and raw data](benchmarks/README.md)

## Build and test

Install [Blood 0.0.25](https://github.com/anomalyco/blood/releases/tag/v0.0.25)
and Clang 16+ on PATH. On Windows use Visual Studio C++ Build Tools, the Windows
SDK and LLVM with lld-link. Use a fresh Python 3.12 environment.

```sh
python -m pip install build pytest numpy pandas pyarrow
python scripts/build.py
python -m pytest -q
python -m build
```

The build runs Blood check, lint and native tests, then emits a shared library
and [C header](windowjoin.h). Blood callers can use the [owned Index](native/index.blood)
directly. For the website, install Node.js and LLVM with wasm-ld.

```sh
cd native
blood build windowjoin --target wasm32-unknown-unknown --emit cdylib -o ../site/windowjoin.wasm
cd ..
node scripts/smoke.mjs site/windowjoin.wasm
python -m http.server 8000 --bind 127.0.0.1 --directory site
```

Open [the local demo](http://127.0.0.1:8000/). The site has no runtime CDN dependency.

[Contributing](CONTRIBUTING.md) · [Maintenance and releases](docs/MAINTENANCE.md) · [Security](SECURITY.md) · [MIT license](LICENSE)
