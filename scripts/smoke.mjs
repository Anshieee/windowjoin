import { readFile } from "node:fs/promises"
import assert from "node:assert/strict"
import { snapshot } from "../site/kernel.mjs"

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
console.log("Browser kernel passed", process.argv[2])
