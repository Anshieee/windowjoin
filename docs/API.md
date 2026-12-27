# Windowjoin 0.1.0 API

## Prepare a snapshot

```python
import numpy as np
from windowjoin import Index

group = np.array([7, 3, 7, 7, 7])
ticks = np.array([40, 9, 10, 20, 20])
values = np.array(["d", "x", "a", "b", "c"])
index = Index(group, ticks)
rows = index.query([7, 7, 3, 8], [20, 30, 5, 100], direction="nearest")
assert rows.tolist() == [4, 4, 1, -1]
print(values[rows[rows >= 0]])  # c, c, x
```

**Always mask misses before NumPy indexing.** NumPy interprets `-1` as the last row.
Returned positions are zero-based offsets into the original right input,
including rows skipped for nulls. Map positions to custom IDs by gathering
from a parallel array. Results are in probe order.

`Index(groups, times, *, sorted=False)` takes equal-length, one-dimensional
columns. Groups are signed integer codes. Use the same dictionary for both
sides of categorical or string data. Unsigned columns must fit in int64.
For a single time series pass a vector of zero group codes. Inputs can be
strided and need not share a dtype. The index retains its own copy and never
reads the source arrays again. Construct a new index to publish a changed
snapshot. Keep the payload and IDs consistent with that snapshot.

- Default construction detects lexicographic and chronological order, including
  when input is empty. Global time order allows the builder to skip time sorting.
- `sorted=True` verifies nondecreasing **(group, timestamp)** order on valid
  rows and raises `ValueError` on the first invalid ordering detected by the scan.
  Globally time-sorted, interleaved groups should use the default.
- `len(index)` counts valid rows. `index.nbytes` reports retained column buffers.
  `index.order_ns` measures the native validation and ordering call during construction.
  `index.unit` is the timestamp unit or `None` for integer ticks.

## Match rules

```python
rows = index.query([7], [20], direction="nearest", allow_exact_matches=False,
                   duplicates="directional", tolerance=10)
assert rows.tolist() == [2]
```

| Direction | Eligible timestamp | Directional duplicate rule |
|---|---|---|
| `backward` (default) | Greatest time at or before probe | Last original position |
| `forward` | Least time at or after probe | First original position |
| `nearest` | Smallest absolute distance, earlier time on a tie | Backward rule for earlier or equal, forward rule for later |

With `allow_exact_matches=False` the entire equal-time run is ineligible.
Default is `True`. Set `duplicates="first"` or `"last"` to choose a fixed
original position within the winning timestamp. Equal times across different
groups never interact. A missing group, invalid probe, absent candidate or
out-of-tolerance distance produces a miss.

`tolerance=None` allows the full range. Integer tolerance is **inclusive**,
in the snapshot's own ticks, from 0 through 2⁶⁴−1. A negative, floating-point,
boolean or out-of-range tolerance is invalid. An integer time has no implicit
epoch or scale. Choose a common unit before construction. NumPy datetime64
and Arrow timestamp columns use single-step s, ms, us or ns. Both sides must
use the same unit, including the distinction between integer ticks and typed
timestamps. Arrow timezone-aware inputs use their stored UTC instants.
No timezone or calendar arithmetic is performed. Normalize naive times yourself.
A datetime64 NaT is missing. The same signed bit pattern in an integer or
valid Arrow timestamp column is a real value. Distances use unsigned 64-bit
arithmetic after signed ordering, including the distance 2⁶⁴−1 between the
two signed extremes. The kernel never forms probe plus or minus tolerance.

## Nulls, Arrow and streams

Use masked integer arrays, NumPy NaT or typed Arrow nulls. A missing key in
either right column drops that row. The left side preserves missing rows.
Floating NaN and object arrays (including Python lists with None) are rejected.
Convert to a typed nullable column first.

```python
import pyarrow as pa
import pyarrow.compute as pc
from windowjoin import Index

g = pa.chunked_array([[7, None], [7, 7]])
t = pa.array([12, 14, None, 28], type=pa.int64())
idx = Index(g, t)
ids = idx.query_arrow(pa.array([7, 4]), pa.array([21, 30]))
assert pc.take(pa.array(["a", "b", "c", "d"]), ids).to_pylist() == ["a", None]
```

`query_arrow` accepts all query options and returns a nullable int64 Arrow
array. `query` always returns an int64 ndarray. Contiguous, aligned native
int64 NumPy columns pass through. Arrow conversion may combine chunks,
fill null slots and allocate validity bytes. Use bounded batches for large probes.

```python
for start, positions in idx.chunks(g, t, size=2, direction="forward"):
    print(start, positions)
```

`chunks` yields the left offset and an ndarray, with a default size of 65,536.
Columns must support length and slicing. Process and discard each block to keep
memory bounded. For an Arrow RecordBatchReader, iterate record batches and
call `query_arrow(batch.column(0), batch.column(1))` per batch.

## Memory and threads

For N original rows and V valid rows the index retains 16N + 8V bytes.
The stable radix builder reuses the output IDs and group buffer as alternating
permutations. Each active counting pass uses 256 unsigned counters. Budget for
source columns, array headers, the native runtime, null masks and any converted
buffers separately. Construction is in memory and needs space proportional to
N. It does not spill. A batch of B queries writes 8B result bytes and needs
constant kernel scratch per call. Each converted input column can cost another
8B bytes, plus masks and any Arrow temporary buffers. Query time is O(B log(V+1))
with at most three searches per probe. Construction uses a linear scan, at most
16 stable byte passes and a gather.

Concurrent readers can share a fully built index. The ctypes calls release
the GIL. There is no mutable query cursor. Each call owns its output and all
buffer owners must stay alive and unmodified until the call returns. Do not
reinitialize the object, mutate private arrays or change caller buffers while
another thread is using them. Serialize iterator advancement or use one
iterator per reader. Each reader needs its own batch memory.

## Blood and C

For Blood callers, `build` returns an owned `Index`. Reuse it with `search` and
a caller-sized result vector. This example runs inside a Blood test with
the package available as `windowjoin`.

```blood
let g: Vec<i64> = [1, 2, 1]
let t: Vec<i64> = [10, 12, 20]
let valid: Vec<u8> = []
let index = windowjoin.build(g, t, valid, false)?
let out = Vec.filled<i64>(3, -1)
assert windowjoin.search(index, g, t, valid, 0, true, 0, std.u64.MAX, mut out)
assert out[2] == 2
```

For finer control over allocations use the [Blood functions](../native/lib.blood)
directly or the [generated C header](../windowjoin.h).
The native interface takes signed int64 group and time slices. A validity
slice is empty for all valid, otherwise one byte per row, zero for missing.
Prepare with `order` (`wj_order`) using group and ID buffers of length N.
It returns V+1, −2 for an incorrect order assertion, −1 for invalid dimensions,
or zero for a trapped ABI call. Slice IDs and group storage to V, allocate V
ticks, then call `gather` (`wj_gather`). Keep the three materialized slices
unchanged and pass them to `query` (`wj_query`) with one output slot per probe.
Both calls return 1 on success. Reject every other result. Do not use outputs
after a failure. For a trapped native call read `blood_last_trap_code()` on the
calling thread immediately. Respect the header's disjoint mutable buffer rule.

| Option | 0 | 1 | 2 |
|---|---|---|---|
| direction | backward | forward | nearest |
| exact | exclude | allow | invalid |
| duplicates | directional | first | last |
| sorted | detect | verify | invalid |

The [native tests](../native/lib_tests.blood) give executable examples.
