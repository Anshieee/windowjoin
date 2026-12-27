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

## Install 0.1.0

Use **64-bit Python 3.10+ and an x86-64-v3 CPU**. The release includes Windows
x64 and Linux x64 wheels tested on Windows Server 2022 and Ubuntu 24.04.
The Linux wheel is platform-specific and makes no manylinux portability claim.
Choose the matching command. Packages are distributed via GitHub Releases.

```sh
# Windows
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.1.0/windowjoin-0.1.0-py3-none-win_amd64.whl

# Linux
python -m pip install https://github.com/Bloodstride-Labs/windowjoin/releases/download/v0.1.0/windowjoin-0.1.0-py3-none-linux_x86_64.whl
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

Read the [complete API and native examples](docs/API.md) for sorted inputs,
timestamp units, overflow, memory bounds and threading.

## When reuse pays

Total milliseconds on **10M globally time-sorted rows, 1,024 uniform groups,
1,024 probes per backward batch**. Each column includes setup once, input
conversion and the indicated number of measured warm queries.

| Engine | 1 batch | 10 batches | 100 batches |
|---|---:|---:|---:|
| Windowjoin 0.1.0 | 318.19 | **321.27** | **348.63** |
| pandas 3.1.2 | **76.51** | 797.41 | 7,860.12 |
| Polars 2.2.0 | 144.33 | 1,302.22 | 13,008.23 |
| DuckDB 2.0.1 | 695.90 | 6,936.80 | 69,877.45 |
| Iceblood 0.2.2 | 897.43 | 3,798.13 | 29,817.32 |

Windowjoin's median warm query was 0.297 ms and setup took 317.84 ms.
It stayed ahead of pandas from batch four in this run. Peak sampled process
memory was 505.0 MiB versus 366.9 MiB for pandas. On one million uniform probes
against one million rows, **Polars won** in 29.75 ms versus 140.29 ms for
Windowjoin. These results depend on input order, batch size, conversion paths
and hardware. [Protocol and limitations](benchmarks/README.md) ·
[Full tables](benchmarks/RESULTS.md) · [Raw samples](benchmarks/raw)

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
