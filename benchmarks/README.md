# Windowjoin 0.6.0 measurements

## Random visits across 65,536 irregular signed groups

Windowjoin had the lowest median first-call total in all six replacement
tests on these runners. The original 1M / 1M case fell from 68.72 to
25.32 ms. Its first-call range was 24.96–25.40 ms for 0.6.0, 58.35–72.48 ms
for Polars and 66.82–69.16 ms for pandas. The 10M / 1,024 case fell from
198.09 to 52.66 ms. When sampling began at row zero it took 54.78 ms.
See [all trial ranges](FIRST.md).

The new [stream strategy](../docs/API.md#random-visits-with-replacement)
links repeated visits without sorting the snapshot. It uses up to four
Blood tasks for the build. The 0.5.0 builder is single-threaded. All
Windowjoin queries use one thread per call. These measurements capture
both the representation change and parallel construction.

In the 10M reuse run, total costs through 1, 10 and 100 batches were
60.00, 61.28 and 73.36 ms. These totals use a different constructor run
from the fresh-snapshot measurements. Peak sampled RSS reached 549.5 MiB
for 0.6.0, 534.3 MiB for 0.5.0 and 526.6 MiB for pandas. For a million
dense probes against 1M rows, both releases retained 15.58 MiB. The
single warm query fell from 49.07 ms to 15.89 ms.

The earlier fast paths can be faster for structured histories. For instance,
the dense fixed-order workload with 1,024 irregular labels took 15.38 ms
in 0.6.0 and 13.86 ms in 0.5.0. High concentration or a large time span
within a single block can trigger the page or column fallback. Recheck
performance on your own visit distribution.

## First-call totals in milliseconds

Medians over five fresh snapshots per cell. Both sides contain original
signed IDs. **Initial sweep** visits every station once before drawing
with replacement. **Random from start** draws with replacement from row zero.
The new path includes all group discovery and checkpoint construction.

| Visit pattern | History / probes | Distribution | 0.6.0 | 0.5.0 | pandas | Polars |
|---|---|---|---:|---:|---:|---:|
| Initial sweep | 1M / 1,024 | Uniform | **11.62** | 23.45 | 28.47 | 16.57 |
| Initial sweep | 1M / 1M | Uniform | **25.32** | 68.72 | 68.33 | 61.26 |
| Initial sweep | 10M / 1,024 | Uniform | **52.66** | 198.09 | 105.95 | 106.38 |
| Random from start | 1M / 1,024 | Uniform | **13.08** | 21.02 | 25.02 | 16.49 |
| Random from start | 1M / 1M | Uniform | **28.25** | 65.24 | 71.11 | 61.66 |
| Random from start | 10M / 1,024 | Uniform | **54.78** | 191.33 | 109.44 | 121.36 |

**Tradeoffs.** At 10M rows the initial-sweep index retained 115.30 MiB,
up from 92.83 MiB. Median warm latency for 1,024 probes was 0.135 ms,
up from 0.127 ms. A million dense warm probes on 1M rows fell from 49.07
to 15.89 ms. These are separate measurements from the first-call trials.
Use the same hardware and visit distribution when comparing results.

## Measurement protocol

[First calls and ranges](FIRST.md) · [Warm queries and totals](RESULTS.md) · [Memory and release comparison](CHANGES.md) · [Other match rules](MODES.md)

The [main run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52105016470)
and [match-rule run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52105021582)
used [the same kernel and drivers](https://github.com/Bloodstride-Labs/windowjoin/commit/45360797804ce7f6a939328fbd48ad78174a88fd).
Each primary job runs libraries sequentially in separate processes on one
Ubuntu 24.04 runner for one size and distribution. Compare engines within
a row. Hardware can vary across jobs. The prior version is the [published
0.5.0 Linux wheel](https://github.com/Bloodstride-Labs/windowjoin/releases/tag/v0.5.0),
verified using [its pinned checksum](../scripts/previous.sh). Its records
identify the current harness revision separately from the binary version.
The original [0.5.0 results](https://github.com/Bloodstride-Labs/windowjoin/tree/v0.5.0/benchmarks)
came from other runners.

### Repeated visits

The original random workload is unchanged. Both controls use the same
65,536 distinct signed int64 labels, generated with seed 61073 and including
zero and both signed endpoints. Each time tick is twice the history position.
A separate generator seeded with 4109 draws history visits with replacement.

- **Initial sweep** (`WJ_KEYS=random`) replaces the first 65,536 visits
  with a permutation containing every group. Counts vary in the rest
  of the history. This is the 0.5.0 control.
- **Random from start** (`WJ_KEYS=iid`) uses the draws unchanged, without
  an initial permutation. The first 65,536 rows in the retained million-row
  input contained only 41,474 distinct groups. All groups were present
  by the end. This test includes the cost of discovering late labels.
  It has first-call trials only.

Probes select random positions from the history to sample groups in
proportion to their frequency. Query times are sorted. The independent
reference sorts composite integers `group × (N + 1) + original_row`, uses
NumPy searchsorted to find the predecessor and checks its group. No map,
composite key, sorted order or oracle result is supplied to any engine.
The input arrays contain the original signed int64 group values.

### Earlier workloads

| Case | Groups | History | Expected 0.6.0 strategy |
|---|---:|---|---|
| Random and random from start | 65,536 | Repeats and missing visits | stream |
| Shuffled | 65,536 | Independent permutations per round | rounds |
| Fixed | 65,536 | Equally spaced signed IDs in a repeating order | schedule |
| Irregular | 1,024 | Random signed int64 labels | schedule or pages |
| Wide | 1,024 | Code × 104729 − 1000001 | schedule or pages |
| Compact | 1,024 | Small integer codes | schedule or pages |

Shuffled visits use seed 4109 for permutations and the same full-width labels.
The reference uses inverse permutations to find the visit in the current or
previous round. Uniform fixed, irregular, wide and compact histories cycle
through the same labels in order. In skew, nine rows out of ten have group
zero and the remaining rows cycle through 1,023 groups. The reference computes
the last applicable position algebraically. Batches use seed 31415 plus the
batch number. Primary cases use globally time-ordered int64 arrays with no
input nulls or duplicate times, backward direction, exact matches allowed and
no tolerance.

### What the numbers include

1. [First calls](first/) contain 132 records. Each has five fresh snapshots.
   A separate untimed preflight must match every reference position. Each
   trial converts the right input, creates the index when applicable, converts
   the first probe batch and queries it exactly once. The timed result is
   checked again outside its timer. Compare medians of totals. The phase
   medians need not add up to that value. Processes, connections and source
   arrays can be warm. Imports, reference generation, validation and garbage
   collection between trials are excluded.
2. [Warm queries](raw/) include 93 primary and [27 prior-version](previous/)
   records. Before timing each distinct batch, an untimed execution must match
   the full reference. Then measure the query and check it again. This warms
   caches. The 1, 10 and 100 batch totals are actual prefixes of that sequence,
   with setup once and all timed conversions and queries through the prefix.
   The dense case has one warm sample. Crossover is the first prefix from
   which 0.6.0 stays strictly ahead to the end of the run.
3. The warm driver samples peak process-tree RSS approximately every 10 ms.
   It includes inputs, the reference arrays, validation and native runtime.
   Brief peaks can be missed and shared pages counted twice. Retained index
   storage is reported separately. Memory comparisons across different
   workloads include different oracle storage.
4. [Directional and ordering checks](MODES.md) time three prevalidated warm
   batches per rule, excluding setup and conversion. History times are 4i.
   Every fourth probe uses the group at i. Odd times prevent nearest ties.
   SQL reverses the inequality for forward and uses CASE for tolerance at
   400 ticks. Two-sided nearest is omitted from single directional SQL ASOF.
   Separate shuffled and grouped construction trials check original positions
   at stride 977. The NumPy argsort reference excludes gathering. See [1M](modes-1000000.json),
   [10M](modes-10000000.json) and [baseline files](previous/).

The clock includes all native group discovery, validation, failed attempts,
allocation, task dispatch, checkpoint reconciliation and fallback. Packed
builds fuse validation and materialization, so the separate ordering phase
is zero. Columns time stable ordering separately. Conversion includes frame
creation and Arrow registration. DuckDB registers Arrow tables. Iceblood
writes temporary Parquet files on registration. SQL uses ASOF LEFT JOIN and
ORDER BY to restore original order. Timings include producing the result and
representing misses as −1. DataFrame joins can materialize extra columns.
Existing databases or lakes may have different conversion costs.

Python 3.12, NumPy 2.5.5, PyArrow 27.0.0, pandas 3.1.2, Polars 2.2.0,
DuckDB 2.0.1, Iceblood 0.2.2 and Blood 0.0.25. Four logical CPUs per job.
Polars and the SQL engines are configured with four threads. Windowjoin
0.6.0 can split stream construction across up to four Blood tasks. The
0.5.0 baseline, other Windowjoin builders and all Windowjoin queries are
single-threaded per call. The comparison measures the released Python APIs.
The compact matrix includes all four competing engines. Other cases compare
the two Windowjoin releases, pandas and Polars. Raw times are nanoseconds.

## Reproduction

Run **Measure** with quick mode disabled and **Match rules** on the same
revision. Follow [artifact collection](../docs/MAINTENANCE.md) to regenerate
the four reports and the website using `python benchmarks/report.py`. The
[workflow](../.github/workflows/measure.yml) defines the matrix. Quick mode
runs a subset of first-call trials only. For a spot check in a new checkout
use Python 3.12, Blood and LLVM.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
export WJ_FIRST=results/first WJ_RESULTS=results/raw
WJ_KEYS=random python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
WJ_KEYS=random python benchmarks/measure.py windowjoin 10000000 uniform 1024 100
WJ_KEYS=iid python benchmarks/first.py pandas 1000000 uniform 1000000 5
```

Substitute `polars` or `pandas` for the corresponding comparison.
