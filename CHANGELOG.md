# Changelog

## 0.2.0

- Build chronological histories with compact group codes in one pass in Blood.
  A page directory maps each group to its time-ordered rows. Eligible dense
  probe batches advance independent cursors, with binary search after a reversal.
- Keep the stable column implementation for unsupported layouts. Python
  `Index.layout` reports the chosen representation. `order_ns` is zero
  when validation and construction are fused. Measure the whole constructor.
- Add optional `wj_packed_size`, `wj_pack` and `wj_probe` C entry points.
  Existing entry points and match rules are unchanged.
- Rerun the original benchmark matrices and add five-trial first-call totals,
  same-machine 0.1.0 comparisons and a wide-code control.

## 0.1.0

First public release. Immutable grouped indexes in Blood, with stable sorting,
three match directions, exact-match control, duplicate policies, inclusive
tolerance and chunked NumPy and Arrow lookups. Includes a WebAssembly demo.
