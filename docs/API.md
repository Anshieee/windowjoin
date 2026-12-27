# Windowjoin 0.3.0 API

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
  `index.layout` reports `"packed"` or `"columns"`. `index.order_ns` measures
  the separate native ordering call. A packed build fuses validation and
  materialization, so this property is zero. Time the entire constructor to
  compare costs across layouts.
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

### Packed chronological snapshots

The default builder can pack a snapshot when **all** of these conditions hold.

- N is between 4,096 and 2³²−1 rows inclusive. There is no validity buffer
  and timestamps are globally nondecreasing. Masked arrays request the
  general path even if all mask bits are false.
- There are at most `C = min(4096, floor(N / 128))` distinct groups. Keys
  can be any signed int64 values. The dictionary must also satisfy the
  bounded collision rule below. You can supply signed IDs directly, with
  no dense recoding step. If you already have categorical codes, keep the
  same dictionary on both sides.
- With `b = ceil(log2(N))`, the last tick minus the first fits in
  `63 − b` bits. The check uses differences from the first tick, so an
  epoch far from zero is fine. At 10M rows the maximum span is 549,755,813,887
  ticks, about 550 seconds at nanosecond resolution. **No rounding occurs.**

Blood appends each event to the next free slot of a 32-word group page.
Each word combines a time offset and an original position. A directory orders
the pages per group. This preserves stable duplicate order and avoids a full
row permutation and gather. The builder selects among three ways of locating
a group. Each produces the same immutable packed layout.

1. Codes from zero through C−1 directly select their cursor.
2. Wider codes can select slots using their low bits. The slot count is the
   largest power of two no greater than C. Each occupied slot stores its full
   signed key. If different keys select the same slot during the build,
   the builder restarts with the dictionary. Unknown probe keys never match
   through a shared low-bit pattern.
3. The dictionary uses open addressing and checks the entire key. Each slot
   stores a key and a one-based tag, so zero, −1 and both int64 endpoints
   are usable as keys. The table contains S slots, the smallest power of two
   at least 2C. Insertion examines at most 64 consecutive slots, wrapping at
   the end. If this limit or the group count is exceeded, the general column
   builder takes over. A probe missing from a successfully built dictionary
   returns a miss.

Construction can restart after a late wide key or collision. At most three
linear packing attempts precede any general build. There is no allocation
proportional to the numeric key range. With `P = ceil(N / 32) + C`, each packed
snapshot reserves `8 × (round_up(5 + C + P, 32) + 32P + 2S)` bytes. The
dictionary reservation is at most 128 KiB, including on the direct path.
Temporary cursor and page-owner arrays use 8(C + P) bytes. Rebuild packed
buffers from source when upgrading. Their contents are private to the
library version.

Independent probes binary-search only their group. At least `floor(N / 8)`
unmasked probes with nondecreasing endpoint times enable a sweep. Each call
allocates its own C cursors (at most 32 KiB). For wide keys the output
buffer temporarily holds the resolved group positions. No additional
probe-sized mapping array is needed. The first decrease switches
the remainder to independent searches. The common ordered backward case
takes O(N + B + C) time for B probes. Strict nearest and explicit duplicate
overrides can require additional binary searches. Narrow ranges late in
the snapshot can pay to advance past earlier events. Chunk size determines
the path independently for each call.

### General column layout

Other histories, including `sorted=True`, use the existing stable builder.
This also handles arbitrary signed codes and spans, null rows and unsorted
input. A late eligibility failure discards the candidate before building the
columns and can cost an extra scan. For N original rows and V valid rows,
the columns retain 16N + 8V bytes. ID and group buffers alternate as
permutations for at most 16 stable radix passes with 256 counters per pass,
followed by a gather. Queries take O(B log(V+1)) with constant kernel scratch.

Both builders require O(N) memory and do not spill. A query writes 8B result
bytes. Budget separately for source columns, array headers, runtime allocations,
masks, Arrow temporaries and up to 8B bytes per converted input column.

### Concurrent readers

Concurrent readers can share a fully built index. The ctypes calls release
the GIL. The index has no shared mutable cursor. Each call owns its output and all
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
For an unmasked history, `wj_packed_size(N)` returns a word count. Zero
selects the column path. Otherwise allocate that many int64 words and pass
them to `wj_pack`. Status 2 means the buffer is ready to pass unchanged to
`wj_probe`. Status 1 means discard it and retry with the column path. A
negative status or trap is an error. Only use a buffer from a successful
pack call in the same library version. `wj_probe` returns 1 on success.

For the column path prepare with `order` (`wj_order`) using group and ID buffers of length N.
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
