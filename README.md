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

## Install 0.4.0

Use **64-bit Python 3.10+ and an x86-64-v3 CPU**. The release includes Windows
x64 and Linux x64 wheels tested on Windows Server 2022 and Ubuntu 24.04.
The Linux wheel is platform-specific and makes no manylinux portability claim.
Choose the matching command. Packages are distributed via GitHub Releases.

```sh
# Windows
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.4.0/windowjoin-0.4.0-py3-none-win_amd64.whl

# Linux
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.4.0/windowjoin-0.4.0-py3-none-linux_x86_64.whl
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

## Irregular int64 IDs and 65,536 groups

Windowjoin 0.4.0 recognizes a schedule when the same unique groups arrive in
the same order each round. It verifies every key and timestamp before using it.
The index stores the actual times and each group's position within a round.
Timestamp gaps can vary, ties are allowed and the final round can be partial.

If the order changes, Blood can index up to 65,536 groups using eight-row
pages. This limit requires at least 524,288 history rows. Smaller inputs have
a lower limit. The general column layout handles other inputs. Inspect
`idx.strategy` to see what ran and `idx.nbytes` to check retained storage.

```python
import numpy as np
from windowjoin import Index

t = np.arange(1_000_000, dtype=np.int64)
station = (t % 65_536) * 104729 - 1000001
idx = Index(station, t)
assert idx.strategy == "schedule"
assert idx.query([-1000001, -895272, 17], [65536, 65536, 65536]).tolist() == [65536, 1, -1]
```

Use the default constructor for interleaved groups. When upgrading native
callers, rebuild packed buffers using the new size functions.
See [strategies and eligibility](docs/API.md#packed-chronological-snapshots).

## First call, including setup

Median total milliseconds over five fresh builds, including conversion and
the first backward lookup. Each row compares all engines on one runner.
Irregular refers to the **key values**. Uniform histories repeat a fixed
order except for the separately labeled shuffled cases. Shuffled visits
also use irregular signed keys. The previous release was rerun on each host.

| Group IDs | History / probes | Distribution | 0.4.0 | 0.3.0 | pandas | Polars |
|---|---|---|---:|---:|---:|---:|
| Irregular | 1M / 1,024 | Uniform | **1.35** | 4.96 | 8.33 | 9.55 |
| Irregular | 1M / 1,024 | Skew | 3.70 | **3.39** | 9.70 | 12.95 |
| Irregular | 1M / 1M | Uniform | **13.20** | 22.24 | 29.15 | 27.59 |
| Irregular | 1M / 1M | Skew | 19.79 | **18.39** | 30.64 | 22.77 |
| Irregular | 10M / 1,024 | Uniform | **12.08** | 38.85 | 46.42 | 68.05 |
| Irregular | 10M / 1,024 | Skew | **36.53** | 37.89 | 45.27 | 150.05 |
| 65,536 fixed | 1M / 1,024 | Uniform | **1.84** | 54.15 | 22.05 | 15.42 |
| 65,536 fixed | 1M / 1M | Uniform | **12.05** | 265.36 | 57.68 | 50.81 |
| 65,536 fixed | 10M / 1,024 | Uniform | **12.66** | 558.85 | 78.87 | 66.86 |
| 65,536 shuffled | 1M / 1,024 | Uniform | 17.65 | 101.99 | 22.84 | **14.73** |
| 65,536 shuffled | 1M / 1M | Uniform | 56.45 | 310.72 | 57.33 | **53.43** |
| 65,536 shuffled | 10M / 1,024 | Uniform | 136.12 | 1,308.84 | 85.90 | **81.89** |

**Order matters.** With 1M rows and 1M probes, the 65,536-group case took
12.05 ms with a fixed order and 56.45 ms with shuffled visits and irregular
labels. Polars won the latter in 53.43 ms. For 1,024 irregular groups with
90% skew, the first dense query including setup took 19.79 ms versus 18.39 ms
in 0.3.0. Benchmark your own group frequencies and order before choosing a path.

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
