# Windowjoin 0.3.0 measurements

[First calls and ranges](FIRST.md) · [Release comparison](CHANGES.md) · [Warm queries and peak memory](RESULTS.md) · [Other match rules](MODES.md)

Windowjoin 0.3.0 had the lowest median first-batch time in all six tests
with **1,024 widely spaced signed IDs**. For 10M uniform rows and 1,024
probes the total fell from 1,002.05 ms in the released 0.2.0 wheel to
23.82 ms in 0.3.0. The new constructor took 23.43 ms and the first query
0.37 ms as separate medians. The original layout sorted the history
because the keys did not fit its group directory. The new Blood builder
keeps the packed pages and verifies the original signed keys.

## Widely spaced signed IDs

Median milliseconds including conversion, construction and one first query.
Each row compares libraries on the same runner. Skew places 90% of the rows
in one group.

| History / probes | Groups | 0.3.0 | 0.2.0 | pandas | Polars |
|---|---|---:|---:|---:|---:|
| 1M / 1,024 | Uniform | **3.56** | 84.38 | 10.93 | 9.41 |
| 1M / 1,024 | Skew | **3.32** | 23.48 | 9.79 | 11.37 |
| 1M / 1M | Uniform | **23.01** | 191.47 | 34.94 | 23.74 |
| 1M / 1M | Skew | **17.81** | 78.90 | 29.98 | 22.16 |
| 10M / 1,024 | Uniform | **23.82** | 1,002.05 | 42.29 | 79.15 |
| 10M / 1,024 | Skew | **34.83** | 595.95 | 47.20 | 146.20 |

For 10M uniform rows the retained index shrank from 228.88 to 79.87 MiB.
Sampled process peak fell from 506.0 to 356.1 MiB. The cumulative warm
protocol measured 30.16, 31.21 and 41.26 ms for 1, 10 and 100 batches.
These totals include the measured build once. This run also recorded a
slower median warm query on 10M skew, 0.392 ms versus 0.356 ms in 0.2.0.

## Where the advantage narrows or disappears

- **Dense probes.** The 23.01 ms versus 23.74 ms result is a narrow
  difference across five trials. The ranges overlap at 22.88–23.38 ms
  for Windowjoin and 23.04–26.40 ms for Polars. The order may reverse
  on a different runner.
- **Irregular IDs.** In the same dense uniform workload with irregular int64
  keys, Polars won in 23.03 ms versus 23.93 ms for Windowjoin. These inputs
  exercise the bounded dictionary. The evenly spaced IDs above have distinct
  low-bit slots. The dictionary is also used if two keys share a slot.
- **Group count.** With 65,536 groups the column layout took 215.73 ms for
  1M probes on 1M rows. pandas took 53.14 ms. For 10M rows and 1,024 probes,
  Polars took 60.91 ms and Windowjoin 529.90 ms. This stress case changes
  both the group count and the expected matches.
- **Compact codes.** The 10M skew first call rose from 38.23 to 39.57 ms.
  The direct path retains up to 128 KiB extra dictionary space plus alignment.
  See the [exact limits, restart costs and memory formula](../docs/API.md#packed-chronological-snapshots).

## Timing protocols

The [primary run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52093891618)
and [match-rule run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52093897658)
use [the same kernel revision](https://github.com/Bloodstride-Labs/windowjoin/commit/1051328614c4c95f54c604ef68d704f52f0fc242).
Both use the [released 0.2.0 Linux wheel](https://github.com/Bloodstride-Labs/windowjoin/releases/tag/v0.2.0)
pinned by [SHA-256](../scripts/previous.sh). Each (size, distribution) primary
job compares libraries in separate processes on one Ubuntu 24.04 runner.
Hardware can vary between jobs. Compare versions within the same cell. The
old-version record's revision identifies the harness used for that rerun.

| Input codes | Fresh trials | Warm matrix | Distinct groups |
|---|---|---|---:|
| Compact | Both releases, pandas, Polars, DuckDB, Iceblood | Same | 1,024 |
| Wide signed | Both releases, pandas, Polars | Same | 1,024 |
| Irregular int64 | Both releases, pandas, Polars | — | 1,024 |
| High cardinality | Both releases, pandas, Polars | — | 65,536 |

- **First call.** [FIRST.md](FIRST.md) shows medians and ranges for
  [96 records](first/), each with five fresh builds. Validate an independent
  preflight against the full reference before timing. Each trial converts
  the history, builds an index when applicable, converts the probes and
  runs one first query. Validate every returned row after stopping the clock.
  Source arrays and connections are reused. These are fresh snapshots within
  initialized processes. The median total need not equal the sum of median
  phases. Import, process startup, data generation, garbage collection
  between trials and correctness checks are excluded.
- **Reuse.** The original protocol is retained in [RESULTS.md](RESULTS.md).
  For each batch, check one untimed query against the oracle before measuring
  another call on the same inputs, then check the timed output as well.
  This can warm caches. Prefixes of 1, 10 and 100 batches include setup once
  and the actual conversion and query times through each batch. They are
  prefixes of a single run. The dense case has one warm query. Crossover
  is the earliest observed prefix from which 0.3.0 remains strictly ahead
  through the end. The [48 primary records](raw/) and [12 prior-version
  reruns](previous/) report the CPU, software versions and raw nanoseconds.
- **Memory.** Reported peak RSS samples the process tree about every 10 ms
  during warm-matrix setup, verification and timing. The sample includes
  inputs, libraries and native runtime. Sampling may miss short peaks and
  double-count shared pages. [CHANGES.md](CHANGES.md) separates retained
  index bytes from this process measurement.
- **Additional match rules.** [MODES.md](MODES.md) covers strict backward,
  forward, nearest and inclusive tolerance on the original compact groups.
  These are three validated warm queries per cell, with conversion and setup
  excluded. History ticks are 4i, every fourth query uses the group at i,
  and odd ticks avoid nearest ties. SQL uses a reversed inequality for
  forward and CASE for tolerance at 400 ticks. Two-sided nearest does not fit
  one SQL ASOF and is omitted. Each separate shuffled and grouped build
  trial checks original positions at stride 977. NumPy argsort excludes
  gathering. Raw files are available for [1M](modes-1000000.json) and
  [10M](modes-10000000.json) rows and [the previous release](previous/).

## Input and comparison boundaries

Both sides start as globally time-ordered int64 NumPy columns. Row i of the
history has time 2i. Uniform groups cycle through 1,024 codes. In skew,
nine of ten rows share group zero and the other rows cycle over the remaining
1,023 codes. Probe groups follow the same distribution. Probes use seed
31415 plus the batch number, starting at zero. Fresh trials use batch zero.
The reference computes the preceding occurrence algebraically and includes
early misses. These workloads use backward, exact-allowed matching without
inline nulls, tolerance or duplicate (group, time) keys.

The wide workload applies `code * 104729 - 1000001` to both inputs.
Irregular IDs are 1,024 distinct random int64 values from seed 61073, with
the two signed endpoints and zero explicitly included. Both changes are
injective, so the expected positions remain identical. The high-cardinality
control uses the wide formula with a cycle of 65,536 groups and uniform
queries. That control changes the expected positions and uses a correspondingly
different oracle. Relabeling defines the benchmark input and runs before
timing. **No external recoding occurs inside the Windowjoin adapter.** Building
and using the signed-key directory are timed in the constructor and query.

The packed constructor fuses validation and indexing. Its separate ordering
column is zero. The column fallback reports the stable ordering call
separately and charges any unsuccessful packing attempt to construction.
Frame creation and Arrow registration count as conversion. DuckDB registers
Arrow tables and Iceblood registration writes temporary Parquet files.
SQL uses ASOF LEFT JOIN and restores probe order with ORDER BY. Query costs
include returning results and representing misses as −1. A DataFrame join
may materialize extra columns. A preexisting lake or in-database table
can have very different costs.

Python 3.12, NumPy 2.5.5, PyArrow 27.0.0, pandas 3.1.2, Polars 2.2.0,
DuckDB 2.0.1, Iceblood 0.2.2 and Blood 0.0.25. Four threads are configured
for Polars and SQL engines. Windowjoin uses one thread per call.

## Reproduce

Run **Measure** with quick mode off and **Match rules** on the same revision.
Follow [artifact collection](../docs/MAINTENANCE.md) to generate the reports
and website data. Quick mode runs a subset of first-call trials only.
The [workflow](../.github/workflows/measure.yml) defines the matrix.

For a local spot check use Python 3.12, Blood and LLVM in a fresh checkout.
These commands write cases to a separate results directory.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
export WJ_FIRST=results/first WJ_RESULTS=results/raw
WJ_KEYS=wide python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
WJ_KEYS=wide python benchmarks/measure.py windowjoin 10000000 skew 1024 100
WJ_KEYS=irregular python benchmarks/first.py pandas 1000000 uniform 1024 5
WJ_KEYS=many python benchmarks/first.py polars 1000000 uniform 1000000 5
```

Omit `WJ_KEYS` for the compact baseline. Use a matched set of completed
artifacts to regenerate the four Markdown tables with `python benchmarks/report.py`.
The [0.2.0 report](https://github.com/Bloodstride-Labs/windowjoin/tree/v0.2.0/benchmarks)
retains the previous comparison and its limitations.
