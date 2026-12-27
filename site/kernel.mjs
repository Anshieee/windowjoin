// The demo keeps one fixed arena and the same index for every interaction.
export function snapshot(e, groups, times) {
  const n = groups.length
  const base = e.blood_alloc(8 * (5 * n + 3), 8)
  const ptr = offset => base + 8 * offset
  const g = ptr(0), t = ptr(n), keys = ptr(2 * n), ticks = ptr(3 * n), ids = ptr(4 * n)
  const qg = ptr(5 * n), qt = qg + 8, out = qt + 8
  const view = (pos, count = 1) => new BigInt64Array(e.memory.buffer, pos, count)
  view(g, n).set(groups.map(BigInt))
  view(t, n).set(times.map(BigInt))
  const length = e.wj_order(g, n, t, n, 0, 0, 0, keys, n, ids, n)
  if (length !== BigInt(n + 1) || e.wj_gather(g, n, t, n, ids, n, keys, n, ticks, n) !== 1)
    throw Error("Cannot prepare the demo index")
  return (group, time, direction, exact, tolerance) => {
    view(qg)[0] = BigInt(group)
    view(qt)[0] = BigInt(time)
    const status = e.wj_query(keys, n, ticks, n, ids, n, qg, 1, qt, 1,
                              0, 0, direction, Number(exact), 0, BigInt(tolerance), out, 1)
    if (status !== 1) throw Error("Lookup failed")
    return Number(view(out)[0])
  }
}
