// Prediction before the count. The given signs will leave some triangles
// with three + roads. I doubt any change of local names will fix all of
// them. On 012 alone I expect each of the three single choices and the
// all-+ reading equally often. A consistent renaming preserves every walk.
'use strict';
const assert = require('node:assert/strict');
const Roads = require('../../figures/five-returns/roads.js');
const world = Roads.nine(false);
const stations = world.order.map((_, i) => i);
const positive = (map, i) => map.order[i].filter(j => map.transport[i][j] === 1);
const key = (i, j) => [i, j].sort().join('');
const sides = (map, face) => face.filter(([i, j]) => map.transport[i][j] === 1)
  .map(([i, j]) => key(i, j)).sort().join(' ');
const face012 = world.faces.find(face => face.every(([i]) => i <= 2));
assert.equal(face012.length, 3);

// Reversing a local frame reverses its circular order AND the name of
// the carried sense at that station. Test every possible directed arrival.
function relabel(a) {
  const order = world.order.map((row, i) => a[i] === 1 ? row : [...row].reverse());
  const map = Roads.complete(order, (i, j) => a[i] * world.transport[i][j] * a[j]);
  const rename = ([i, j, s]) => [i, j, a[j] * s];
  for (const i of stations) for (const j of world.order[i]) for (const s of [-1, 1]) {
    const flag = [i, j, s];
    assert.deepEqual(map.next(rename(flag)), rename(world.next(flag)));
  }
  assert.equal(map.faces.length, 24);
  return map;
}

// A simultaneous reversal everywhere leaves the road signs unchanged.
// Hold the names at 0 fixed and enumerate all 2^8 distinct sign tables.
const local = new Map(), accepted = new Map(), even = [];
for (let mask = 0; mask < 1 << world.n; mask += 2) {
  const a = stations.map(i => (mask & (1 << i)) ? -1 : 1);
  const map = relabel(a);
  const degrees = stations.map(i => positive(map, i).length);
  const name = stations.filter(i => a[i] < 0).join('');
  if (degrees.every(d => d % 2 === 0)) even.push(name);
  const reading = sides(map, face012);
  local.set(reading, (local.get(reading) || 0) + 1);
  const failures = [];
  for (const face of map.faces) {
    assert.equal(face.length, 3);
    const n = face.filter(([i, j]) => map.transport[i][j] === 1).length;
    assert.ok(n === 1 || n === 3);
    if (n === 3) failures.push(face.map(([i]) => i).sort().join(''));
  }
  if (mask === 0) assert.deepEqual(failures.sort(), ['156', '178']);
  if (!failures.length) {
    assert.deepEqual([...degrees].sort(), [2,2,2,3,3,3,3,3,3]);
    accepted.set(name, map);
    console.log('Reversed at', name, 'on 012 keep', reading,
      'counts at 0 to 8', degrees.join(' '));
  }
}
assert.deepEqual(Object.fromEntries(local), {'01': 64, '02': 64, '12': 64, '01 02 12': 64});
assert.equal(accepted.size, 6);
// Product of incident signs gives the unique choice up to global
// reversal in which every station has an even number of + ends.
const products = world.order.map((row, i) =>
  row.reduce((p, j) => p * world.transport[i][j], 1));
const balanced = relabel(products.map(p => p * products[0]));
assert.deepEqual(even, ['2367']);
assert.ok(stations.every(i => positive(balanced, i).length === 4));
assert.equal(balanced.faces.filter(f => sides(balanced, f).split(' ').length === 3).length, 6);
console.log('Even everywhere only at', even[0], 'with 18 positive roads instead of 12.');
for (const side of ['01', '02', '12']) {
  assert.equal([...accepted.values()].filter(m => sides(m, face012) === side).length, 2);
}

// Both installations give even a traveller retaining the local lists
// and named signs the same record. She never takes road 13 on this walk.
const first = accepted.get('58'), second = accepted.get('368');
function lap(map) {
  const flags = [[0, 1, 1]];
  for (let i = 0; i < 3; i++) flags.push(map.next(flags.at(-1)));
  return flags;
}
for (const map of [first, second]) {
  assert.deepEqual(lap(map), [[0,1,1], [1,2,-1], [2,0,-1], [0,1,1]]);
  for (const i of [0, 1, 2]) assert.deepEqual(map.order[i], world.order[i]);
}
assert.deepEqual(positive(first, 1), [6, 7]);
assert.deepEqual(positive(second, 1), [5, 7, 3]);
console.log('At station 1 the + roads lead to', positive(first, 1), 'or', positive(second, 1));
// A separate launch, with the other sense. It requires a named reading
// at 3 to distinguish the two settings by this test.
assert.deepEqual(first.next([0, 1, -1]), [1, 3, 1]);
assert.deepEqual(second.next([0, 1, -1]), [1, 3, -1]);
console.log('256 sign tables, 144 arrivals each. All station walks preserved.');

// Luna's first reading of the order. Reverse EVERY list but use the
// same two sign tables as before. This changes how the roads are joined.
function reverseEveryList(signs) {
  const order = world.order.map(([head, ...tail]) => [head, ...tail.reverse()]);
  return Roads.complete(order, (i, j) => signs.transport[i][j]);
}
function control(signs, lengths, period, arrival, nextStation) {
  const map = reverseEveryList(signs);
  assert.deepEqual(map.faces.map(f => f.length).sort((a, b) => a - b), lengths);
  const start = [0, 1, 1];
  let flag = map.next(start);
  assert.deepEqual(flag, arrival);
  assert.equal(map.next(flag)[1], nextStation);
  for (let step = 1; step < period; step++) {
    assert.notDeepEqual(flag, start);
    flag = map.next(flag);
  }
  assert.deepEqual(flag, start);
  console.log('Reverse all lists. Arrival', arrival, 'period', period);
}
control(first, [...Array(10).fill(3), 21, 21], 3, [1, 3, -1], 0);
control(second, [...Array(6).fill(3), 27, 27], 27, [1, 3, 1], 8);
