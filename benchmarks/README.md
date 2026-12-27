# Windowjoin 0.2.0 measurements

[First calls](FIRST.md) · [Release comparison](CHANGES.md) · [Warm queries and peak RSS](RESULTS.md) · [Other match rules](MODES.md)

The most important question for a new snapshot is how long it takes to get the
first answer. For a million **uniform history rows and a million probes**,
the median total fell from **166.97 ms** in 0.1.0 to **19.45 ms** in 0.2.0.
Polars took 28.34 ms and pandas 31.92 ms on that runner.

**Changing only the group representation reverses that result.** With the same
history and probe positions, replacing compact codes with widely spaced signed
codes gave 249.84 ms for Windowjoin, 27.33 ms for Polars and 31.32 ms for pandas.
Use the general column layout when you need its semantics, and measure the cost
of recoding if the data does not already have a shared dictionary.

Windowjoin 0.2.0 led all six compact-code first-call cases in this run and
stayed ahead from the first measured warm prefix. Small warm probes did not
always improve. At 10M skew, the median warm query moved from 0.402 to
0.423 ms, while the one-time build fell from 331.89 to 42.91 ms. For 10M
uniform rows, the packed buffer retained 83,614,208 bytes versus 240,000,000
bytes for the three original columns. Sampled process peaks were 356.3 and
505.3 MiB. On the 10M wide-code control pandas finished in 56.69 ms compared
with 1,302.02 ms for Windowjoin.

## Three different timings

1. **First call** measures five fresh snapshots per cell. After one independent
   correctness preflight, each trial converts the history, constructs a new
   index where applicable, converts the probe batch and runs the first query
   on that snapshot exactly once. Each output is checked after its timer stops.
   [FIRST.md](FIRST.md) gives the median of the five totals and their range.
   It also reports phase medians, which need not add to the median total.
   Python imports, SQL connections, source arrays and allocator state can be
   warm. This is a fresh snapshot in an initialized process. It does not measure
   a cold process start. Query results are never reused by the harness.
2. **Warm prefixes** retain the 0.1.0 protocol. For every distinct batch,
   first validate the complete output against a closed-form reference. Then
   time another query on that same input and check its output again. Thus
   the single warm batch in [RESULTS.md](RESULTS.md) is a different measurement
   from the first call. Prefixes of 1, 10 and 100 include setup once and the
   actual measured probe conversion and query times through that batch.
   The dense case has one warm sample. This protocol warms input caches and
   may favor engines that cache work.
3. **Other directions and sorting** use separate runs. [MODES.md](MODES.md)
   gives the median of three validated warm batches for each compatible rule,
   plus individual preprocessing measurements. These exclude input conversion
   from the query time. See [1M](modes-1000000.json) and [10M](modes-10000000.json)
   for the samples and [previous](previous/) for the released 0.1.0 reruns.

## What changed

The compact Blood builder validates chronological input while appending
(time offset, original position) words to group pages. Its order column is
zero because the builder performs no separately timed sort. All validation,
allocation, packing and directory construction are charged to the index.
The column builder still separates validation and ordering from the remaining
constructor cost. Each eligible dense query owns a cursor per group. Sparse
queries use binary search within a group. See [layout requirements and memory
bounds](../docs/API.md#packed-chronological-snapshots).

A shuffled snapshot can still be expensive. In the separate 10M trial, the
general builder spent about 1,443 ms ordering and 120 ms gathering and finishing
the index. A snapshot already ordered by group and time, verified with
`sorted=True`, took about 39 ms to check and 36 ms to finish. These are single
observations. A late inversion can add the cost of an abandoned compact build.

## Workload and cost boundaries

- [Primary and fresh run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52090562893)
  and [match-rule run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52090567143)
  used [the same source revision](https://github.com/Bloodstride-Labs/windowjoin/commit/3522b8e9c9f8ca898f030eefab1e346646794bcb).
  Each (size, distribution) job ran all libraries sequentially in separate
  processes on a single Ubuntu 24.04 runner with four logical CPUs. Runners
  vary between jobs. Each [warm record](raw/) reports its CPU and platform.
  The previous version is the checksum-verified Linux wheel from
  [0.1.0](https://github.com/Bloodstride-Labs/windowjoin/releases/tag/v0.1.0).
  Its data records identify the harness revision and the binary version
  separately. [Original archived run](https://github.com/Bloodstride-Labs/windowjoin/tree/v0.1.0/benchmarks).
- Released pandas 3.1.2, Polars 2.2.0, DuckDB 2.0.1 and Iceblood 0.2.2 with
  Python 3.12, NumPy 2.5.5 and PyArrow 27.0.0. Blood 0.0.25. Four threads
  configured for Polars and SQL engines. Windowjoin uses one thread per call.
- Both sides start as globally time-sorted int64 NumPy columns. History row i
  has tick 2i. Uniform groups cycle over 1,024 codes. In skew, nine rows in ten
  belong to group zero and the others cycle through 1,023 codes. Probe groups
  follow the same distribution. The seed is 31415 + batch number, starting at
  zero. First-call trials reuse batch zero. There are no null or duplicate
  history keys. Each lookup asks for the most recent event at or before the
  probe with no tolerance. The reference computes the preceding occurrence
  algebraically in each periodic group, including absent early matches.
- The wide-code control applies `104729 * code - 1000001` to both sides before
  timing. This is one-to-one and preserves the oracle. It runs on the uniform
  inputs for Windowjoin 0.2.0, pandas and Polars. No dictionary encoding cost
  is included in either input representation.
- No external time sort is needed in the primary matrix. Internal work in a
  library call stays in its timer. Frame construction and Arrow registration
  count as conversion, once per history and once per probe batch. DuckDB
  registers Arrow tables. Iceblood registration writes temporary Parquet
  files, which is included. SQL uses ASOF LEFT JOIN and restores probe order
  with ORDER BY. Queries include producing the result and converting misses
  to −1. DataFrame joins may materialize extra columns. A preexisting database
  or lake can have a different cost profile.
- For each competitor, the crossover is the earliest observed prefix from
  which Windowjoin's total stays strictly lower through the end of the run.
  A value of one means every observed prefix was faster. A tie does not
  count. Repeated batch counts are prefixes of one run, not independent
  replicates. No result predicts a universal crossover.
- Peak RSS is sampled about every 10 ms over the process tree in the warm
  matrix. This includes input arrays, libraries, validation and setup. Brief
  spikes may be missed and shared pages may count twice. This is separate
  from the storage reported by `index.nbytes`.
- In [modes.py](modes.py), times are 4i and every fourth probe uses the
  group at i. Odd probes avoid equidistant nearest ties. Strict backward
  excludes equal times. Tolerance is inclusive at 400 ticks. SQL uses CASE
  for tolerance and the reverse inequality for forward. Nearest requires
  more than one directional ASOF, so the SQL cells are omitted. Shuffled
  and grouped build checks sample original positions at stride 977.
  The NumPy argsort baseline orders time only and excludes payload gathering.

## Reproduction

Use a fresh checkout. Run **Measure** with quick mode disabled, then **Match
rules**. Each includes both release versions. Follow [artifact collection](../docs/MAINTENANCE.md)
to rebuild the Markdown tables and website data. Every phase uses nanoseconds
in [raw](raw/), [first](first/) and [previous](previous/). Do not combine
records across primary runs.

For a single case on Linux, install Blood and LLVM as in the repository README.
Use a new virtual environment and a scratch checkout. These commands replace
the matching records.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
WJ_WIDE=1 python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
python benchmarks/measure.py windowjoin 10000000 skew 1024 100
python benchmarks/modes.py 1000000
```

Substitute `pandas`, `polars`, `duckdb` or `iceblood` in the primary command.
The [workflow](../.github/workflows/measure.yml) defines the full grid and
loads the prior wheel in a separate import path.
