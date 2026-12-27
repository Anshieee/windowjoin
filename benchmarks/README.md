# How much reuse pays for a snapshot?

[All 30 workload records](raw/) · [Phase timings, totals and peak memory](RESULTS.md) · [Primary run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52087285728) · [Additional modes](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52088140193)

For **10 million uniform rows**, Windowjoin's 317.84 ms setup dominated the
first batch. The total for ten batches of 1,024 probes was 321.27 ms. pandas
took 797.41 ms and Polars took 1,302.22 ms. At one batch pandas won in
76.51 ms. On the skewed 10M workload, pandas won the first batch in 47.98 ms.

For **one million probes against one million uniform rows**, Polars took
29.75 ms, pandas 32.64 ms, and Windowjoin 140.29 ms including setup.
Even excluding setup the indexed query took 107.54 ms. This is a good
reason to keep a one-pass join for dense sorted batches.

## Observed crossover

Each number is the first measured batch count from which Windowjoin's
cumulative time stayed strictly below that competitor through batch 100.
For a given engine the cost at K is right conversion + ordering + construction
+ the sum of probe conversion and query times for batches 1 through K.
The 1/10/100 totals are actual prefixes of a single sequence of distinct
batches. A crossover of 1 means it was ahead at every measured prefix.

| History | pandas | Polars | DuckDB | Iceblood |
|---|---:|---:|---:|---:|
| 1M uniform | 3 | 3 | 1 | 1 |
| 1M skew | 1 | 1 | 1 | 1 |
| 10M uniform | 4 | 3 | 1 | 1 |
| 10M skew | 5 | 2 | 1 | 1 |

These counts describe a single run. Small differences like the first batch
on 1M skew fall within plausible host variability. Re-measure for your mix
of probe sizes, group cardinalities and hardware.

## What the clock includes

- One Ubuntu 24.04 hosted runner per (size, distribution), four logical CPUs.
  All five engines ran sequentially on that runner, each in its own process.
  The 1M jobs reported AMD EPYC 9V74, 10M uniform AMD EPYC 7763 and 10M skew
  Intel Xeon 6975P-C. Hardware varies **between** workloads. Python 3.12.16,
  NumPy 2.5.5, PyArrow 27.0.0, pandas 3.1.2, Polars 2.2.0, DuckDB 2.0.1,
  Iceblood 0.2.2, Blood 0.0.25. Four threads configured for Polars and SQL
  engines. Windowjoin uses one thread per call.
- Both inputs start as globally time-sorted int64 NumPy columns. History row
  i has tick 2i. Uniform groups cycle through 1,024 codes. In skew, nine
  rows in ten have group zero, the remaining rows cycle through 1,023 codes.
  Probe groups follow the same distribution. The fixed seed is 31415 + batch.
  There are no duplicates or null input keys. Each lookup requests the latest
  event in the same group at or before its timestamp, without tolerance.
- No external time sort is needed for these inputs. Windowjoin's order column
  includes validation and stable grouping. Build is the remaining constructor
  time, including allocation, column checks and gathering. The raw NumPy adapter
  passes the existing int64 buffers. Zero costs on other engines mean no
  separately invoked phase. Internal ordering and index construction remain
  in each engine's query time.
- Frame construction and Arrow table registration count as conversion, once
  per snapshot and once per probe batch. DuckDB registers Arrow tables.
  Iceblood's Python registration writes temporary Parquet files and the
  conversion column includes that expense. These APIs start with in-memory
  arrays. A preexisting database table or lake has different costs. SQL uses
  ASOF LEFT JOIN and ORDER BY probe position. Result production, null-to-miss
  conversion and restoring original order are timed. DataFrame joins may also
  materialize columns the lookup-only API never returns.
- Before measurement, a one-row case initializes libraries and validates the
  entry point. For each distinct batch, a separate untimed execution must
  match an independent closed-form oracle **at every position** before starting
  the warm query clock. The timed output is checked again outside its timer.
  This warms input caches and can benefit engines that cache results.
  Totals model warm operation and omit validation, imports, connection startup
  and data generation. They are not cold process wall times.
- Phase tables use medians for probe conversion and query, a single observation
  for setup and a single query for the dense case. Raw files use nanoseconds
  and include the source revision. RSS is sampled roughly every 10 ms across
  the process tree during setup, validation and measurement. It includes input
  arrays and libraries. Sampling can miss brief spikes, and shared pages may
  be counted twice. At 10M uniform, Windowjoin peaked at 505.0 MiB and pandas
  at 366.9 MiB. A full Windowjoin index retained 240,000,000 bytes.

## Other match rules and input order

[1M raw samples](modes-1000000.json) · [10M raw samples](modes-10000000.json) · [Driver](modes.py)

These are supplementary **warm** medians in milliseconds, three new batches
of 1,024 per cell on a uniform snapshot. This separate run uses ticks 4i.
Every fourth probe uses the group at i. Odd query times avoid nearest ties.
Strict backward excludes exact matches. Tolerance is inclusive at 400 ticks.
SQL tolerance uses a CASE projection and forward uses the opposite inequality.
A single directional SQL ASOF has no two-sided nearest rule, so it is omitted.
This comparison excludes conversion and setup. It does not establish crossover.

| Rows | Rule | Windowjoin | pandas | Polars | DuckDB | Iceblood |
|---|---|---:|---:|---:|---:|---:|
| 1M | Strict backward | 0.294 | 7.342 | 6.245 | 51.734 | 19.340 |
| 1M | Forward | 0.290 | 7.306 | 6.692 | 53.439 | 19.738 |
| 1M | Nearest | 0.303 | 13.152 | 9.303 | — | — |
| 1M | Tolerance | 0.257 | 7.881 | 7.528 | 51.397 | 20.050 |
| 10M | Strict backward | 0.260 | 65.159 | 102.283 | 540.728 | 269.608 |
| 10M | Forward | 0.276 | 64.358 | 105.451 | 545.970 | 226.167 |
| 10M | Nearest | 0.547 | 138.771 | 105.904 | — | — |
| 10M | Tolerance | 0.256 | 63.541 | 92.299 | 535.695 | 236.521 |

Ordering costs are sensitive to layout. One supplemental run timed these
phases separately, in milliseconds. The NumPy column is a standalone stable
argsort by time on shuffled ticks. It excludes gathering the payload and
serves as a preprocessing reference, not a join implementation. Grouped data
was presorted by group and time before measuring. Construction was preflighted
and checked with original-position samples at stride 977.

| Rows | NumPy time argsort | Shuffled order | Shuffled build | Grouped order check | Grouped build |
|---|---:|---:|---:|---:|---:|
| 1M | 75.63 | 30.46 | 5.08 | 1.09 | 0.93 |
| 10M | 1196.38 | 1304.96 | 145.80 | 19.18 | 16.76 |

## Reproduce

Run the **Measure** and **Match rules** workflows manually for the full
matrices. On a local Linux machine use a fresh checkout and virtual environment.
Build the kernel, then run from the repository root. Each measurement replaces
the corresponding file. Keep an independent copy for comparisons.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
for n in 1000000 10000000; do
  for shape in uniform skew; do
    for engine in windowjoin pandas polars duckdb iceblood; do
      python benchmarks/measure.py "$engine" "$n" "$shape" 1024 100
      if [ "$n" = 1000000 ]; then
        python benchmarks/measure.py "$engine" "$n" "$shape" 1000000 1
      fi
    done
  done
  python benchmarks/modes.py "$n"
done
python benchmarks/report.py
```

The report script regenerates [RESULTS.md](RESULTS.md) and the website's
[results.json](../site/results.json). Review and refresh the interpretation
and supplementary summary manually when the data changes.
