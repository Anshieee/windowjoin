<p align="center"><img src="site/logo.svg" alt="Windowjoin folded timelines" width="80"></p>

# Windowjoin

[![Star windowjoin on GitHub](https://img.shields.io/github/stars/Bloodstride-Labs/windowjoin?style=flat&label=Star%20on%20GitHub&color=ef4b37)](https://github.com/Bloodstride-Labs/windowjoin)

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

## Install 0.5.0

Use **64-bit Python 3.10+ and an x86-64-v3 CPU**. The release includes Windows
x64 and Linux x64 wheels tested on Windows Server 2022 and Ubuntu 24.04.
The Linux wheel is platform-specific and makes no manylinux portability claim.
Choose the matching command. Packages are distributed via GitHub Releases.

```sh
# Windows
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.5.0/windowjoin-0.5.0-py3-none-win_amd64.whl

# Linux
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.5.0/windowjoin-0.5.0-py3-none-linux_x86_64.whl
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

## Shuffled visits in 0.5.0

A network of stations can report once per sweep without arriving in a fixed
order. Blood now verifies that every complete round contains exactly one
visit per group. It stores a time and original position for each visit.
The last round can be partial. A missing or repeated group in a complete
round selects a fallback automatically.

```python
import numpy as np
from windowjoin import Index

rng = np.random.default_rng(61073)
labels = rng.integers(-(2**63), 2**63, size=65_536, dtype=np.int64)
labels[:3] = [-(2**63), 2**63 - 1, 0]
visits = np.random.default_rng(4109).permuted(np.broadcast_to(labels, (8, 65536)), axis=1)
station = visits.ravel()
idx = Index(station, np.arange(station.size))
assert idx.strategy == "rounds"
assert idx.query([station[123456]], [123456]).tolist() == [123456]
```

For 65,536 groups this strategy needs at least 524,288 chronological
rows. The shuffled path supports a timestamp span up to 2⁴⁷−2 ticks.
All existing query options remain available. Rebuild packed buffers when
upgrading native callers. Inspect `idx.strategy` and `idx.nbytes` to check
your snapshot. See [storage limits](docs/API.md#shuffled-rounds) or
[try 524,288 events locally in the browser](https://windowjoin.vercel.app/#lookup).

## First call, including setup

Median milliseconds over five fresh snapshots per cell. Each comparison ran
on a single host, including input conversion, construction and the first
backward query. Both cases use 65,536 irregular signed int64 labels.
Shuffled rounds visit each station once. The control samples stations
with replacement after the first round, so visit counts can vary.

| History / probes | Visit pattern | 0.5.0 | 0.4.0 | pandas | Polars |
|---|---|---:|---:|---:|---:|
| 1M / 1,024 | Shuffled | **8.35** | 18.36 | 27.48 | 14.92 |
| 1M / 1M | Shuffled | **27.66** | 65.45 | 78.58 | 69.66 |
| 10M / 1,024 | Shuffled | **44.28** | 124.63 | 80.46 | 88.52 |
| 1M / 1,024 | With replacement | 20.73 | 19.19 | 29.36 | **16.04** |
| 1M / 1M | With replacement | 67.74 | 68.69 | **58.22** | 73.05 |
| 10M / 1,024 | With replacement | 133.32 | 139.35 | 100.34 | **94.96** |

The 10M shuffled case was 2.81× faster than 0.4.0 on this runner.
With unequal counts the extended page layout took over. Polars won
both sparse controls and pandas won the dense one. Measure your own visit
pattern before choosing an implementation.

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

## More from Bloodstride Labs

If Windowjoin helps your work, [star the repository](https://github.com/Bloodstride-Labs/windowjoin) to find it again. [Explore the other tools](https://bloodstride-labs.vercel.app/#projects) or [follow Bloodstride Labs](https://github.com/Bloodstride-Labs) for new projects.
