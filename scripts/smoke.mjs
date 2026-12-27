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
console.log("Browser kernel passed", process.argv[2])
