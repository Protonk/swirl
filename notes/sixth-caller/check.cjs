'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const paper = require('../../site/freehand/field.js');

// Mark the original free pieces by identity, including the children of
// the original meeting. The marks never enter the paper.
function replay(hash, ticks) {
  let {field} = paper.unpack(hash);
  const originals = new Set(field.queue.slice(0, 2));
  const turns = [];
  for (let i = 0; i < ticks; i++) {
    const move = paper.call(field);
    assert.ok(move, 'paper stopped early');
    const original = originals.has(move.source);
    if (original) for (const child of move.out) originals.add(child);
    const first = Boolean(move.seat && !move.seat.guest);
    turns.push({original, first, move});
    field = move.field;
  }
  console.log(hash, turns.map(({original, first, move}) =>
    (original ? '' : '+') + move.word + (first ? '*' : '')).join(' '));
  return turns;
}

function outcome({move: m}) {
  return [m.source.pair, m.word, m.seat?.guest, m.made?.n, m.made?.guest,
          m.out.map(s => s.pair)];
}

for (const opposite of [true, false]) {
  const queue = '5.3.400,' + (opposite ? '3.5.600' : '5.3.600');
  const bare = replay('#1/13.500/' + queue + '/8,1', 6);
  const hash = '#1/13.500,13.200.8.13,13.700,107.800/' + queue + '/8,1';
  // Seat the extra guest first, then move its table behind the original.
  let setup = paper.unpack('#1/13.100/8.5.100/8,1').field;
  setup = paper.call(setup).field;
  const occupied = setup.tables[0];
  setup = paper.place(setup, 13n, 500);
  setup = paper.relocate(paper.lift(setup, occupied), occupied, 13n, 200);
  setup = paper.place(paper.place(setup, 13n, 700), 107n, 800);
  setup = paper.write(setup, [5n,3n], 400);
  setup = paper.write(setup, opposite ? [3n,5n] : [5n,3n], 600);
  assert.equal(paper.pack(setup, {centre:8, zoom:1}), hash);

  const catchRun = replay(hash, 6);
  assert.deepEqual(catchRun.slice(0,4).map(outcome), bare.slice(0,4).map(outcome));
  for (const [i, {move}] of catchRun.entries()) {
    assert.deepEqual(move.source.pair, bare[i].move.source.pair);
    assert.equal(move.word, bare[i].move.word);
  }
  const fifth = catchRun[4].move;
  const sixth = catchRun[5].move;
  assert.equal(sixth.source, opposite ? catchRun[3].move.out[1] : fifth.out[0]);
  assert.ok(catchRun[5].first);
  assert.equal(sixth.seat.lane, opposite ? 700 : 800);
  assert.deepEqual(sixth.made.guest, bare[5].move.guest);
  assert.deepEqual(sixth.field.queue.map(s => s.pair), opposite ? [[29n,39n]] : []);

  const seventh = replay('#1/13.500,175.800/' + queue + '/8,1', 7);
  assert.deepEqual(seventh.slice(0, 6).map(outcome), bare.map(outcome));
  assert.ok(seventh[6].first);
  assert.equal(seventh[6].move.word, opposite ? 21n : 175n);
  const early = replay('#1/13.500,107.800/' + queue + '/8,1', opposite ? 7 : 6);
  assert.deepEqual(early.flatMap((t,i) => t.first ? [i+1] : []), [3, opposite ? 7 : 6]);
  assert.equal(early.at(-1).move.word, opposite ? 21n : 107n);
  const late = replay('#1/13.500,5.200.5.3,107.800/' + queue + ',3.2.200/8,1', 11);
  const trial = replay('#1/13.500,107.800/' + queue + ',5.3.200/8,1', 9);
  for (const run of [late, trial]) {
    const main = run.filter(t => t.original);
    assert.deepEqual(main.slice(0, 5).map(outcome), bare.slice(0, 5).map(outcome));
    assert.deepEqual(main[5].move.source.pair, bare[5].move.source.pair);
    assert.equal(main[5].move.word, bare[5].move.word);
    assert.equal(main[5].first, !opposite);
  }
  assert.equal(late[opposite ? 10 : 9].move.made.n, 13n);
  assert.deepEqual(trial.flatMap((t,i) => t.first ? [i+1] : []), [4,9]);
  const last = trial[8];
  assert.equal(last.original, !opposite);
  assert.equal(last.move.seat.n, opposite ? 21n : 107n);
  assert.deepEqual(last.move.made.guest, opposite ? [13n,21n] : [107n,68n]);
}

// Run the four published links themselves. A guest in the lane at 850
// can be seen without the auditor's clock or marks on the travellers.
const note = fs.readFileSync(path.join(__dirname, 'README.md'), 'utf8');
const links = [...note.matchAll(/https:\/\/protonk\.github\.io\/swirl\/freehand\/(#1\/[^)\s]+)/g)];
assert.equal(links.length, 4);
for (const [,hash] of links) {
  const {field} = paper.unpack(hash);
  const helper = field.queue.length === 3;
  const opposite = field.queue[1].pair[0] === 3n;
  const turns = replay(hash, helper ? (opposite ? 12 : 11) : (opposite ? 11 : 6));
  const original = turns.filter(t => t.original);
  const six = original[5].move;
  assert.equal(six.source, opposite ? original[3].move.out[1] : original[4].move.out[0]);
  assert.ok(original[5].first);
  assert.equal(six.seat.lane, 850);
  const marks = turns.flatMap(({first, move}, i) =>
    first && move.seat.lane === 850 ? [[i+1, Number(move.word)]] : []);
  if (helper) {
    assert.deepEqual(marks, opposite ? [[9,13],[11,21]] : [[10,21],[11,107]]);
    assert.equal(turns[opposite ? 9 : 8].move.word, 64n);
    assert.equal(turns.at(-1).move.field.queue.length, 0);
    assert.ok(turns.at(-1).move.field.tables.includes(six.made));
  } else {
    assert.deepEqual(marks, opposite ? [[6,13],[11,21]] : [[6,107]]);
    if (!opposite) assert.equal(six.field.queue.length, 0);
  }
}
