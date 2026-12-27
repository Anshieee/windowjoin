import { readFile } from "node:fs/promises"
import assert from "node:assert/strict"
import { snapshot, shuffledSnapshot } from "../site/kernel.mjs"

const { instance } = await WebAssembly.instantiate(await readFile(process.argv[2]))
const query = snapshot(instance.exports, [0, 1, 1, 1, 1], [1, 6, 2, 6, 10])
assert.equal(query(1, 6, 0, true, 0), 3)
assert.equal(query(1, 6, 1, true, 0), 1)
assert.equal(query(1, 6, 2, false, 4), 2)
assert.equal(query(1, 6, 2, false, 3), -1)
assert.equal(query(0, 2, 0, true, 1), 0)
assert.equal(query(2, 2, 0, true, 1), -1)
// Exercise the compact ABI in wasm32 as well as the general demo path.
const e = instance.exports, n = 4096, words = Number(e.wj_packed_size(BigInt(n)))
assert.ok(words > n && words < 3*n)
const data = e.blood_alloc(8 * (words + 3*n), 8)
const g = data + words*8, t = g + n*8, out = t + n*8
const column = p => new BigInt64Array(e.memory.buffer, p, n)
const keys = column(g), ticks = column(t)
for (let i = 0; i < n; i++) {
  keys[i] = BigInt(i % 13)
  ticks[i] = BigInt(3*i)
}
assert.equal(e.wj_pack(g, n, t, n, data, words), 2)
assert.equal(e.wj_probe(data, words, g, n, t, n, 0, 0, 0, 1, 0, 0n, out, n), 1)
assert.ok(column(out).every((value,i) => value === BigInt(i)))
// Reuse the same arena with negative, colliding and full-width group keys.
const labels = [0n, -1n, -(1n << 63n), (1n << 63n) - 1n, 493934530091n]
const signed = column(g)
for (let i = 0; i < n; i++) signed[i] = labels[i % labels.length]
assert.equal(e.wj_pack(g, n, t, n, data, words), 2)
column(g)[1] = 1n
assert.equal(e.wj_probe(data, words, g, n, t, n, 0, 0, 0, 1, 0, 0n, out, n), 1)
assert.ok(column(out).every((value,i) => value === (i===1 ? -1n : BigInt(i))))
// Check both large chronological paths and a non-power-of-two schedule.
const rows = 65536, normal = Number(e.wj_packed_size(BigInt(rows)))
const expanded = Number(e.wj_extended_size(BigInt(rows)))
const arena = e.blood_alloc((expanded + 3*rows)*8,8)
const groups = arena + 8*expanded, times = groups + 8*rows, ids = times + 8*rows
const big = p => new BigInt64Array(e.memory.buffer, p, rows)
const left = big(groups), right = big(times)
for(let i=0; i<rows; i++) {
  left[i] = BigInt((i % 5021)*104729-1000001)
  right[i] = BigInt(i)
}
assert.equal(e.wj_pack(groups,rows,times,rows,arena,normal),2)
assert.equal(e.wj_strategy(arena,normal),3)
assert.equal(e.wj_probe(arena,normal,groups,rows,times,rows,0,0,0,1,0,0n,ids,rows),1)
assert.ok(big(ids).every((v,i)=>v===BigInt(i)))
big(groups)[rows-2] = -75n
assert.equal(e.wj_pack(groups,rows,times,rows,arena,normal),1)
assert.equal(e.wj_pack(groups,rows,times,rows,arena,expanded),2)
assert.equal(e.wj_strategy(arena,expanded),2)
assert.equal(e.wj_probe(arena,expanded,groups,rows,times,rows,0,0,0,1,0,0n,ids,rows),1)
assert.ok(big(ids).every((v,i)=>v===BigInt(i)))
// Change the permutation each round. Verify original row positions even
// when the order differs from both the first round and the query order.
const permuted=big(groups)
for(let i=0;i<rows;i++) permuted[i]=BigInt(((i+Math.floor(i/4096))%4096)*104729-1000001)
assert.equal(e.wj_pack(groups,rows,times,rows,arena,normal),2)
assert.equal(e.wj_strategy(arena,normal),4)
assert.equal(e.wj_probe(arena,normal,groups,rows,times,rows,0,0,0,1,0,(1n<<64n)-1n,ids,rows),1)
assert.ok(big(ids).every((v,i)=>v===BigInt(i)))
const demo=shuffledSnapshot(e)
for (const [station,events] of demo.stations.entries()) {
  assert.equal(events.length,8)
  for (const {i,t} of events) assert.equal(demo.find(station,t,0,true,0),i)
  for(let t=0;t<=100;t++) {
    const hits=events.filter(x=>x.t<=t)
    assert.equal(demo.find(station,t,0,true,100),hits.at(-1)?.i??-1)
  }
}
const stream=shuffledSnapshot(e,true)
for(const [station,events] of stream.stations.entries()) {
  for(let t=0;t<=100;t++) {
    for(const exact of [false,true]) {
      const before=events.filter(x=>x.t<t || (exact && x.t===t)).at(-1)
      const after=events.find(x=>x.t>t || (exact && x.t===t))
      const nearest=!after || (before && t-before.t<=after.t-t) ? before : after
      for(const [d,hit] of [before,after,nearest].entries())
        assert.equal(stream.find(station,t,d,exact,100),hit?.i??-1)
    }
  }
}
assert.equal(query(1,6,0,true,0),3)
console.log("Browser kernel passed", process.argv[2])
