/* The browser looks at occupied links. Python supplies reachable switch settings. */
"use strict";
const assert = require("node:assert/strict");
const {start,options,present,take} = require("./callers.js");
const data = JSON.parse(require("node:fs").readFileSync(0,"utf8"));
const encode = s => [s.rows,s.free,s.joined];
assert.deepEqual(encode(start()),data[0][1]);
for (const [seated,[rows,free,joined],busy,choices] of data) {
  const s={rows,free,joined};
  for (const r of [0,1]) for (let i=0;i<10;i++)
    assert.equal(present(s,r,i),busy[r].includes(i));
  assert.deepEqual(options(s,seated),Object.keys(choices).sort());
  for (const [key,next] of Object.entries(choices))
    assert.deepEqual(encode(take(s,key)),next);
}
console.log("Python and browser agree on every local move in",data.length,"states of the two roads.");
