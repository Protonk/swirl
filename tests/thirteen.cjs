// Compare the browser's queue, releases and seats with the unbounded Python replay.
const {execFileSync} = require('node:child_process');
const path = require('node:path');
const assert = require('node:assert/strict');
const {Road} = require('../site/thirteen/road.js');
const expected = JSON.parse(execFileSync('python3', ['-m', 'tests.test_thirteen'],
  {cwd:path.join(__dirname,'..'), encoding:'utf8'}));

for (const exchange of [false, true]) {
  const road = new Road(exchange);
  for (const [events, tables] of expected[Number(exchange)]) {
    const frame = road.sweep();
    assert.equal(frame.number, road.turn);
    assert.deepEqual(frame.events.map(e => [e.from,e.slip,e.word,e.returns]), events);
    assert.deepEqual(Object.fromEntries(road.tables), tables);
    const seen = new Map(frame.before);
    for (const e of frame.events) {
      assert.equal(e.spent, seen.has(e.word) && e.seat === undefined);
      if (e.seat === undefined) seen.delete(e.word);
      else seen.set(e.word,e.seat);
    }
    assert.deepEqual(seen, road.tables);
  }
  const state = () => JSON.stringify([Array.from(road.tables),road.queue]);
  const start = state();
  for (let n=0; n<2000; n++) road.sweep();
  assert.equal(state(),start);
  assert.equal(road.tables.size,Number(exchange));
}
console.log('Both queues match 48 full sweeps. The visible states return after 2,000 more.');
