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

## Install 0.2.0

Use **64-bit Python 3.10+ and an x86-64-v3 CPU**. The release includes Windows
x64 and Linux x64 wheels tested on Windows Server 2022 and Ubuntu 24.04.
The Linux wheel is platform-specific and makes no manylinux portability claim.
Choose the matching command. Packages are distributed via GitHub Releases.

```sh
# Windows
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.2.0/windowjoin-0.2.0-py3-none-win_amd64.whl

# Linux
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.2.0/windowjoin-0.2.0-py3-none-linux_x86_64.whl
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

## What changed in 0.2.0

For time-ordered events with compact group codes, Blood writes the time offset
and original row position into a single word in a per-group page. The builder
skips the full row sort and gather. Dense, time-ordered probes can walk each
group once. If time goes backward in a batch, the remaining rows switch to
binary search. Each reader owns its cursors.

Use the default constructor with interleaved groups. Check `idx.layout` and
`idx.nbytes` to see which representation was selected and how much it retains.
The packed path needs at least 4,096 rows, no validity buffer, nonnegative
codes below `min(4096, N // 128)` and a time span that fits alongside
the row ID. Arbitrary signed keys, wider time spans, missing rows, unsorted
histories and explicit `sorted=True` use the general column layout.

Read the [complete API and native examples](docs/API.md) for sorted inputs,
timestamp units, overflow, memory bounds and threading.

## First-batch performance

Median total milliseconds across five fresh snapshots, including conversion,
construction and the first backward query. Both inputs are time-ordered.
Each row compares all libraries on the same runner. The previous release
was rerun alongside 0.2.0. Absolute times vary between machines.

| History / probes | Groups | 0.2.0 | 0.1.0 | pandas | Polars |
|---|---|---:|---:|---:|---:|
| 1M / 1,024 | Uniform | **3.09** | 37.15 | 8.94 | 7.11 |
| 1M / 1,024 | Skew | **4.47** | 15.90 | 13.80 | 17.88 |
| 1M / 1M | Uniform | **19.45** | 166.97 | 31.92 | 28.34 |
| 1M / 1M | Skew | **20.53** | 84.11 | 37.68 | 30.15 |
| 10M / 1,024 | Uniform | **26.69** | 400.00 | 61.28 | 101.22 |
| 10M / 1,024 | Skew | **35.75** | 322.36 | 60.47 | 182.43 |

**Group codes matter.** Relabeling the 1M uniform groups with widely spaced
signed codes kept every expected match but switched Windowjoin to the column
builder. With 1M probes Polars won in 27.33 ms, pandas took 31.32 ms and
Windowjoin took 249.84 ms. Account for dictionary encoding if needed.

For 10M uniform rows, the original warm protocol measured **27.39 ms** for
construction versus 378.27 ms in 0.1.0. Sampled peak RSS fell from 505.3 to
356.3 MiB. Sparse warm latency was similar at 0.232 versus 0.230 ms.
For a million uniform probes on 1M rows, the single warm query fell from
142.63 to 17.68 ms.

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
