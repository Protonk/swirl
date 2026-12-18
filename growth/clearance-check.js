/* Compare the independent browser forecast with the staircase bound. */
"use strict";
const assert = require("node:assert/strict");
const {actions,take,forecast,films,observe,atTwo} = require("./clearance.js");
const [records,cameras] = JSON.parse(require("node:fs").readFileSync(0,"utf8"));
for (const [row,requests,offers,choices,bound] of records) {
  assert.deepEqual(actions(row,requests,offers).sort(),Object.keys(choices).sort());
  for (const [action,after] of Object.entries(choices))
    assert.deepEqual(take(row,offers,action),after);
  assert.deepEqual(forecast(row,requests),bound);
}
for (const [groups,sharp,side,order,rows,journals] of cameras) {
  assert.deepEqual(films(groups,sharp)[side],{order,rows});
  for (const [i,journal] of journals.entries()) {
    const result = observe(rows,i);
    assert.deepEqual(result.journal,journal);
    assert.deepEqual(result.all,rows.slice(1).map(w => Number(w.at(i-1)!==w[i])));
    assert.deepEqual(result.local,journal.slice(1).map(w => Number(w[0]!==w[1])));
  }
}
const free = atTwo(false), pinned = atTwo(true);
assert.deepEqual(free[0],free[1]);
assert.deepEqual(pinned[0],["011","001","101","100","110","111"]);
assert.deepEqual(pinned[1],free[1]);
assert.equal(pinned[1][5],"010");
console.log("Room for a witness:",records.length,"states, all forecasts and all cameras agree.");
