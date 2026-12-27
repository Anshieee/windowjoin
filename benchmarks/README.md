# Windowjoin 0.4.0 measurements

[First calls and ranges](FIRST.md) · [Release comparison](CHANGES.md) · [Warm queries and peak memory](RESULTS.md) · [Other match rules](MODES.md)

## Where it helps

On 10M chronological rows with 65,536 groups visited in a repeating order,
the median first call including setup took **12.66 ms** in Windowjoin 0.4.0,
down from **558.85 ms** for the released 0.3.0 wheel on the same machine.
The new representation verifies the group order and stores each group's
offset within the repeated round. No row permutation is needed. In the
separate reuse run, retained memory fell from 228.88 to 79.87 MiB and
sampled process peak from 506.2 to 357.1 MiB. The median warm query fell
from 0.205 to 0.063 ms per 1,024 probes.

With 1,024 irregular signed int64 labels in a fixed order, a million probes
on one million rows took **13.20 ms**, versus 27.59 ms for Polars and
29.15 ms for pandas. The key values are random but the visits repeat.
This distinction matters. See [strategy selection](../docs/API.md#packed-chronological-snapshots).

## Where it costs more

A repeating order is only one form of time series. With 65,536 irregular
signed IDs and a new visit order in every round, Windowjoin used eight-row
pages. On 10M rows with 1,024 probes that reduced the first-call total from
1,308.84 to 136.12 ms, but Polars won at 81.89 ms and pandas took 85.90 ms.
On the dense 1M case, Windowjoin took 56.45 ms versus Polars at 53.43 ms.
These comparisons include mapping every signed key.

Skew can also make a difference. On 1M rows and 1M probes with 90% of visits
in one irregular group, 0.4.0 took 19.79 ms versus 18.39 ms for 0.3.0.
Verifying eligibility is real work. An order change late in a snapshot
can cause several scans. Inspect `idx.strategy` and measure your distribution.
Small differences between versions are subject to shared-runner variability.

## First-call totals

Median milliseconds from five fresh snapshots per row, including input
conversion and the first backward probe batch. Compare engines within a row.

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

## What the benchmark measures

The [main matrix](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52097262027)
and [match-rule run](https://github.com/Bloodstride-Labs/windowjoin/actions/runs/52097267147)
used [the same Blood revision](https://github.com/Bloodstride-Labs/windowjoin/commit/db3546de42bb8fb5d3855d421d894614612ef7f0).
Each primary job used a separate Ubuntu 24.04 runner for one size and
distribution. Libraries ran sequentially in independent processes on that
runner. Hardware can vary across workloads. The old version is the released
[0.3.0 Linux wheel](https://github.com/Bloodstride-Labs/windowjoin/releases/tag/v0.3.0)
verified by [SHA-256](../scripts/previous.sh). The revision in its data
identifies the current harness. The version identifies the binary.

### Data generation

The history is globally time-ordered. Row i has tick 2i. The queries use
the most recent event at or before the probe for its group. Both inputs
start as int64 NumPy arrays. Primary cases have no duplicate history times
or null keys. Batches use a seed of 31415 plus the batch number. Every
fresh-build trial uses batch zero. No library receives dictionary codes
in place of the reported signed keys.

| Case | Groups | History generation | Expected path in 0.4.0 |
|---|---:|---|---|
| Compact | 1,024 | Small integer codes | Schedule for uniform, pages for skew |
| Wide | 1,024 | Code × 104729 − 1000001 | Schedule for uniform, pages for skew |
| Irregular | 1,024 | Full-width random int64 labels | Schedule for uniform, pages for skew |
| Many | 65,536 | Same spacing as wide, larger cycle | Schedule |
| Shuffled | 65,536 | Full-width random int64 labels, independent visit order per round | Extended pages |

In the original uniform workloads, group codes cycle in the same order.
**Irregular describes the labels, not visit order.** The skewed workloads
assign nine of ten rows to group zero and cycle the remaining rows through
the other 1,023 groups. Probe groups follow the same frequency distribution.
The fixed-order oracle computes the last applicable visit mathematically
from the cycle. Changing just the label representation does not change the
correct position. The irregular and shuffled label sequences use seed 61073,
include both int64 endpoints and zero, and are checked for uniqueness.

The new shuffled control uses seed 4109 to permute all 65,536 groups afresh
in each round, including a truncated last round. Its oracle uses an inverse
permutation to locate a group's event in the current or preceding round.
That map is for validation only. It is never passed to a library. The control
changes both the labels and their order, so it does not isolate a single
cause. Other real data can also have missing visits, unpredictable frequencies
and more groups than the index can hold. See [layout requirements](../docs/API.md#packed-chronological-snapshots).

### Timing and memory

1. [First calls](FIRST.md) have [108 records](first/), each with five
   fresh snapshots. A separate preflight must match the full oracle before
   measuring. Each trial converts the history, builds any index, converts
   probes and measures exactly one first call. It checks every resulting
   position outside the timer. Phase medians need not sum to the median total.
   Source arrays and connections are reused. This excludes Python startup,
   imports, data generation, validation and garbage collection between trials.
2. [Repeated batches](RESULTS.md) use [75 primary](raw/) and [21 baseline](previous/)
   records. Each distinct batch is checked in full before its timed query,
   then the timed output is checked again. This can warm caches. Prefixes of
   1, 10 and 100 include setup once and the actual elapsed conversions and
   queries. These are prefixes of one sequence. A million probes on 1M rows
   has one warm sample. Crossover means the first prefix from which 0.4.0
   stays strictly ahead through the end of the run. Shuffled histories
   have first-call trials only.
3. [Release comparisons](CHANGES.md) separate retained index memory from
   process peak. Each reuse process samples RSS across the process tree at
   roughly 10 ms intervals, including inputs, libraries, validation and
   setup. Short spikes may be missed and shared pages can count twice.
4. [Other match rules and preprocessing](MODES.md) cover three distinct
   warm queries per rule with conversion and setup excluded. History ticks
   are 4i. Every fourth probe uses the group at i. Odd probes avoid nearest
   ties. SQL reverses its inequality for forward and uses CASE for tolerance
   at 400 ticks. Single directional SQL ASOF has no two-sided nearest rule.
   Separate shuffled-history and grouped builds sample original IDs at stride
   977. This preprocessing test shuffles the entire history including times,
   unlike the shuffled-visits control. The separate NumPy argsort excludes
   gathering. See [1M](modes-1000000.json), [10M](modes-10000000.json)
   and the [previous version](previous/).

All mapping, verification of repeated rounds, rejected allocations and
fallback work are included in constructor cost. A packed build combines
validation and storage, so its separate order column is zero. The column
path measures ordering separately. Frame creation and Arrow registration
count as conversion. DuckDB registers Arrow tables. Iceblood registration
writes temporary Parquet files and includes that cost. SQL uses ASOF LEFT
JOIN with ORDER BY for original probe order. Result production and miss
conversion are included. A full DataFrame can materialize additional columns.
The timing model can differ for data already available in a SQL engine.

Released pandas 3.1.2, Polars 2.2.0, DuckDB 2.0.1 and Iceblood 0.2.2 were
run with Python 3.12, NumPy 2.5.5, PyArrow 27.0.0 and Blood 0.0.25. Four
threads were configured for Polars and the SQL engines. Windowjoin uses
one thread per call. The original compact workload includes all four
competitors. The other primary workloads compare pandas, Polars and the two
Windowjoin versions. The raw samples use nanoseconds.

## Reproduce

Run **Measure** with quick mode off and **Match rules** at the same revision.
Use the [artifact checklist](../docs/MAINTENANCE.md) and
`python benchmarks/report.py` to regenerate all four reports and the site
data. Quick mode runs a subset of the first-batch comparisons. The
[workflow](../.github/workflows/measure.yml) gives the full set of commands.
For one local case use Python 3.12, Blood and LLVM in a fresh checkout.

```sh
python -m pip install -r benchmarks/requirements.txt
python scripts/build.py
export PYTHONPATH=. POLARS_MAX_THREADS=4
export WJ_FIRST=results/first WJ_RESULTS=results/raw
WJ_KEYS=irregular python benchmarks/first.py windowjoin 1000000 uniform 1000000 5
WJ_KEYS=many python benchmarks/measure.py windowjoin 10000000 uniform 1024 100
WJ_KEYS=shuffled python benchmarks/first.py polars 1000000 uniform 1000000 5
```

The [0.3.0 report](https://github.com/Bloodstride-Labs/windowjoin/tree/v0.3.0/benchmarks)
retains the previous release's measurements.
