# Scope and prior work

Windowjoin targets a specific workload, a stream of small, possibly out-of-order
query batches against one unchanging history. A result is a row position that
can address any payload stored alongside that history.

| Existing work | Relevant behavior |
|---|---|
| [pandas merge_asof](https://pandas.pydata.org/docs/reference/api/pandas.merge_asof.html) | Direction, tolerance and exact-match options on time-sorted frames. The tests compare all three directions with common options. |
| [Polars join_asof](https://docs.pola.rs/api/python/stable/reference/dataframe/api/polars.DataFrame.join_asof.html) | Grouped columnar joins on ordered keys. Especially useful when both inputs are large. |
| [DuckDB ASOF](https://duckdb.org/docs/stable/sql/query_syntax/from#as-of-joins) | A left ASOF join can preserve misses. Explicit ORDER BY restores probe order for comparisons. |
| [Iceblood 0.2.2](https://github.com/nicosuave/iceblood/blob/v0.2.2/pkg/engine/asof.blood) | Blood already has a SQL ASOF implementation. Its [own speed test](https://github.com/nicosuave/iceblood/blob/v0.2.2/tests/sql-compare/asof_speed.py) exercises SQL joins over analytical tables. |
| [NumPy searchsorted](https://numpy.org/doc/stable/reference/generated/numpy.searchsorted.html) | A useful building block when maintaining your own sorted buffers. Windowjoin performs stable indexing, eligibility, group checks, duplicate handling and tolerance in Blood. |

A merge can scan two ordered inputs efficiently in one pass. Repeated independent
lookups change the cost model. Windowjoin pays once to materialize ordered
(group, tick, position) columns and binary-searches them per batch. Rebuilding
the index for every call forfeits that benefit. Choose a SQL engine when you
need projections, complex filters, or integration with tables already in that
engine. The benchmarks compare specific released entry points.

## Name check

On 27 December 2026 the exact Bloodstride-Labs repository path was available
before creation. GitHub search found an unrelated
[parcel-event project](https://github.com/Sanjana432/windowjoin) using the
same short name. The PyPI JSON endpoints for `windowjoin` and
`blood-windowjoin` returned 404 at the time of the check. No package name
was reserved. Use the GitHub release links to identify the published artifacts.
