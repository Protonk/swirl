const {execFileSync} = require('node:child_process');
const path = require('node:path');
const assert = require('node:assert/strict');
const {opening, move} = require('../site/glider/flight.js');
const records = JSON.parse(execFileSync('python3', ['-m','tests.test_glider'],
  {cwd:path.join(__dirname,'..'),encoding:'utf8'}));
function decimal(value) {
  if (Array.isArray(value)) return value.map(decimal);
  return value === null ? null : value.toString();
}
for (const turned of [false,true]) {
  let state = opening(turned);
  for (const expected of records[Number(turned)]) {
    const {word,after} = move(state);
    assert.deepEqual(decimal([word,[after.table,after.seated,after.queue]]), expected);
    state = after;
  }
}
console.log('All words, tables, seats and queues match through 512 calls in both openings.');

const {Ruler,plan} = require('../site/glider/draw.js');
for (const turned of [false,true]) {
  const ruler = new Ruler();
  let state = opening(turned), last;
  for (let i=0; i<4000; i++) {
    const action = move(state);
    const frame = plan(state,action,ruler);
    if (last) assert.deepEqual(frame.start,last.end);
    if (!turned) {
      const table = 7 + Math.floor(i/4); // F7 = 13
      assert.equal(frame.address,table);
      assert.equal(frame.next,table+Number(i%4===3));
      assert.equal(frame.dest[1],i%4<2 ? table-1 : table-.038);
    } else if (i>=4) {
      assert.equal(frame.table,null);
      assert.ok(frame.dest[1]>frame.address);
    }
    assert.ok(frame.end.flat().every(Number.isFinite));
    last = frame;
    state = action.after;
  }
}
console.log('Both drawings keep their positions through 4,000 calls.');
