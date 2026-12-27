# Windowjoin 0.5.0 measurements

## Shuffled rounds and uneven visit counts

Windowjoin 0.5.0 recorded the lowest median first-call time in all three
**shuffled-round** cases with 65,536 signed int64 groups. At 10M rows and
1,024 probes, the first call fell from 124.63 ms to 44.28 ms. For a
million probes on a million rows, the 0.5.0 range was 27.32–28.13 ms.
The [raw trials](first/) include setup, construction of the signed-key
directory, conversion, the first query and verification outside the timers.

| History / probes | Visit pattern | 0.5.0 | 0.4.0 | pandas | Polars |
|---|---|---:|---:|---:|---:|
| 1M / 1,024 | Shuffled | **8.35** | 18.36 | 27.48 | 14.92 |
| 1M / 1M | Shuffled | **27.66** | 65.45 | 78.58 | 69.66 |
| 10M / 1,024 | Shuffled | **44.28** | 124.63 | 80.46 | 88.52 |
| 1M / 1,024 | With replacement | 20.73 | 19.19 | 29.36 | **16.04** |
| 1M / 1M | With replacement | 67.74 | 68.69 | **58.22** | 73.05 |
| 10M / 1,024 | With replacement | 133.32 | 139.35 | 100.34 | **94.96** |

These are median total milliseconds over five fresh builds. A shuffled
round has exactly one visit per group, in any order. A final round can be
partial. With replacement, each group is present once at the start, then
later counts can differ. These histories used the extended page index.
Polars won both sparse controls and pandas won the dense control. At 1M
rows and 1,024 probes the control also regressed against 0.4.0, from
19.19 to 20.73 ms. An unsuccessful check can add work before fallback.
Use [the strategy rules](../docs/API.md#shuffled-rounds) to check your case.

## Reuse and memory

In the separate 10M shuffled reuse run, 0.5.0 retained 79.87 MiB versus
92.83 MiB in 0.4.0. Peak sampled process memory was 585.9 MiB for Windowjoin
and 582.4 MiB for pandas. The 0.5.0 median warm query took 0.0253 ms per
1,024 probes. Totals through 1, 10 and 100 batches were 45.75, 46.00 and
48.57 ms respectively, including setup once. These use a separate build
and the warm protocol below.

For the 1M dense shuffled case, construction in this run fell from 19.01
to 8.42 ms. The single measured warm query fell from 46.25 to 19.17 ms.
Retained storage fell from 15.58 to 9.63 MiB. These results depend on
hardware, input order and the cost of materializing each API's result.

## Measurement protocol

[First calls and ranges](FIRST.md) · [Warm queries and cumulative costs](RESULTS.md) · [Release comparison](CHANGES.md) · [Other match rules](MODES.md)

The [main matrix](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52100077792)
and [match-rule run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52100083003)
used [the same kernel and driver revision](https://github.com/Bloodstride-Labs/windowjoin/commit/2a03baff8cd4da4b75ce7de54d4a2b64e02ccbf3).
Each primary job runs the libraries sequentially in separate processes
on one Ubuntu 24.04 runner for a single size and distribution. Hardware
varies between jobs. For each row, the released [0.4.0 Linux wheel](https://github.com/Bloodstride-Labs/windowjoin/releases/tag/v0.4.0)
is verified by [SHA-256](../scripts/previous.sh) and run on that same host.
The baseline record's revision identifies the current driver and the version
identifies the binary. See the [archived 0.4.0 report](https://github.com/Bloodstride-Labs/windowjoin/tree/v0.4.0/benchmarks)
for the earlier measurements on different runners.

### Data and independent checks

The history is globally time-ordered. Row i has tick 2i. Primary workloads use
backward lookup with exact matches allowed, no tolerance and no input nulls.
Queries use seed 31415 plus the batch number. Fresh trials reuse batch zero.
Both sides are int64 NumPy arrays. Group labels are input data. No dense
code or inverse permutation from the oracle is supplied to any library.

| Case | Groups | Generation | 0.5.0 path |
|---|---:|---|---|
| Shuffled visits | 65,536 | Irregular labels, a new permutation every round | rounds |
| Random visits | 65,536 | Irregular labels, sampled with replacement after a complete round | extended |
| Fixed high cardinality | 65,536 | Equally spaced signed IDs, same order each round | schedule |
| Irregular int64 | 1,024 | Full-width random labels | schedule for uniform, pages for skew |
| Wide signed | 1,024 | Code × 104729 − 1000001 | schedule for uniform, pages for skew |
| Compact | 1,024 | Small integer codes | schedule for uniform, pages for skew |

- For shuffled visits, the original 0.4.0 workload is unchanged. Generate
  distinct signed labels with seed 61073, including both int64 endpoints
  and zero. Permute the visits independently in each round using seed 4109.
  Truncate the last round at the requested history size. The reference uses
  the inverse permutations to locate the current visit or the preceding one.
  Probes select random history groups with the original frequency distribution.
- For random visits, use the same set of group labels. Visit each group once
  initially so every key appears. Subsequent draws are independent with
  replacement. Repeats and gaps invalidate the shuffled layout. The reference
  independently sorts composite integers of the form `group × (N + 1) + row`
  and checks the group of every predecessor. This control has first-call
  trials only.
- In the other uniform histories, groups cycle in order. The skewed histories
  put 90% of the rows in one group, cycling the remaining 10% through the
  other 1,023 groups. The reference computes the last position from the
  periodic group pattern. Changing only the labels preserves those results.

### Cost boundaries

1. [First calls](first/) include 120 records, five fresh snapshots per
   record. A separate preflight must match the full independent reference.
   Each trial converts the history, builds the index if applicable, converts
   the probe input and runs the first query exactly once. The timed output
   is checked again after the clock stops. The median total need not equal
   the sum of the phase medians. Source arrays and initialized connections
   are reused. Process startup, imports, reference generation, validation
   and garbage collection between trials are excluded.
2. [Warm measurements](raw/) cover 84 primary and [24 prior-release](previous/)
   records. Each distinct input is queried and checked before that same
   query is timed, then checked again. This warms caches. Prefixes of 1,
   10 and 100 are observed totals through each batch, including setup once,
   all conversions and the timed queries. They are prefixes of one run.
   The million-probe case has one warm sample. Crossover means the first
   observed prefix from which 0.5.0 stays strictly faster through the end.
3. Peak RSS samples the process tree roughly every 10 ms during setup,
   validation and timing in the warm matrix. It includes input and oracle
   arrays, including the visit permutations for the shuffled case. Short
   spikes can be missed and shared pages counted twice. Compare peaks within
   one workload. Retained index bytes are reported independently.
4. [Additional match rules](MODES.md) use three validated warm batches per
   cell, excluding conversion and setup. History ticks are 4i. Every fourth
   probe shares the group at i and odd probes avoid nearest ties. SQL uses
   reversed inequality for forward and CASE for tolerance at 400 ticks.
   A single directional SQL ASOF cannot express two-sided nearest. The
   separate preprocessing test shuffles the entire history, including times,
   and checks original positions at stride 977. The NumPy time argsort
   excludes gathering. See [1M](modes-1000000.json), [10M](modes-10000000.json)
   and the [prior version](previous/).

All internal key mapping, round validation, rejected attempts and fallback
costs are timed. Packed construction fuses ordering checks and materialization,
so its separate ordering column is zero. The column path reports ordering
separately. Conversion includes frame creation and Arrow registration.
DuckDB registers Arrow tables. Iceblood's registration writes temporary
Parquet files. SQL uses ASOF LEFT JOIN and restores probe order with ORDER BY.
Queries include output generation and miss conversion. DataFrame joins may
materialize more columns than a position lookup. Starting from a database
or lake may give very different results.

The runner uses Python 3.12, NumPy 2.5.5, PyArrow 27.0.0, pandas 3.1.2,
Polars 2.2.0, DuckDB 2.0.1, Iceblood 0.2.2 and Blood 0.0.25. Polars and SQL
engines use four threads. Windowjoin uses one thread per call. The original
compact matrix measures all four competing engines. Other primary comparisons
cover pandas, Polars and both Windowjoin releases. Raw times are nanoseconds.

## Reproduction

Run **Measure** with quick mode disabled and **Match rules** at the same
revision. Follow [artifact collection](../docs/MAINTENANCE.md) to rebuild
the tables and website with `python benchmarks/report.py`. Quick mode runs
a subset of first-call trials. The [workflow](../.github/workflows/measure.yml)
defines the full grid. For local checks use Python 3.12, Blood and LLVM in
a fresh checkout.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
export WJ_FIRST=results/first WJ_RESULTS=results/raw
WJ_KEYS=shuffled python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
WJ_KEYS=shuffled python benchmarks/measure.py windowjoin 10000000 uniform 1024 100
WJ_KEYS=random python benchmarks/first.py polars 1000000 uniform 1000000 5
```

Substitute `pandas` or `polars` for comparison on the same inputs.
