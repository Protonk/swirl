// Run with node figures/nine/check.cjs from any directory.
'use strict';
const assert = require('node:assert/strict');
const path = require('node:path');
const {spawnSync} = require('node:child_process');
const Nine = require('./paper.js');

const python = String.raw`
import json
from itertools import permutations
from swirl import nine
from swirl.slips import join, move

trios = []
for stock in (nine.STOCK, ((5, 3), (4, 3), (4, 3))):
    for first in nine.FIRST_PAIRS:
        for stepped in (False, True):
            d = nine.deal(first, stepped, stock)
            trios.append(dict(stock=stock, first=first, stepped=stepped,
                              expected=dict(intermediate=d.intermediate,
                                            afterFirst=d.after_first,
                                            final=d.final,
                                            interimWord=d.interim_word),
                              heard=list(nine.listen(d.final, 4))))

paid = []
for first in nine.FIRST_PAIRS:
    for witness in nine.FIRST_PAIRS:
        product, word, successor = nine.paid_trios(first, witness)
        paid.append(dict(first=first, witness=witness, product=product,
                         heard=[word], successor=successor))

spares = []
for traveller in [(x, 7-x) for x in range(1, 7)] + [(5, 3)]:
    for join_first in (False, True):
        intermediate = join(traveller, (1, 1)) if join_first else move(traveller)
        final = nine.spend_spare(traveller, join_first)
        word = sum(intermediate if join_first else traveller)
        spares.append(dict(traveller=traveller, joinFirst=join_first,
                           expected=dict(intermediate=intermediate, final=final,
                                         interimWord=word),
                           heard=list(nine.listen(final, 2))))

# Actual hand operations remove each selected occurrence and append
# the one resulting slip to the untouched queue.
bench = []
def walk(hand, depth):
    indices = range(len(hand))
    for picks in [(i,) for i in indices] + list(permutations(indices, 2)):
        if len(picks) == 1:
            s = hand[picks[0]]
            produced = move(s)
            if produced is None:
                continue
            word = sum(s)
        else:
            produced = join(hand[picks[0]], hand[picks[1]])
            word = None
        after = [s for i, s in enumerate(hand) if i not in picks] + [produced]
        bench.append(dict(hand=hand, picks=picks, expected=dict(hand=after, word=word)))
        if depth > 1:
            walk(after, depth-1)

walk(list(nine.STOCK), 3)
print(json.dumps(dict(stock=nine.STOCK, trios=trios, paid=paid, spares=spares, bench=bench)))
`;
const replay = spawnSync('python3', ['-c', python], {
  cwd: path.resolve(__dirname, '../..'), encoding: 'utf8'
});
if (replay.error) throw replay.error;
assert.equal(replay.status, 0, replay.stderr);
const reference = JSON.parse(replay.stdout);
const copy = value => JSON.parse(JSON.stringify(value));

assert.deepEqual(Nine.stock, reference.stock);

for (const row of reference.trios) {
  // Two corresponding benches are prepared independently.
  for (let bench=0; bench<2; bench++) {
    const stock = copy(row.stock);
    const first = copy(row.first);
    const actual = Nine.trio(first, row.stepped, stock);
    assert.deepEqual(actual, row.expected);
    assert.deepEqual(stock, row.stock);
    assert.deepEqual(first, row.first);
    const delivered = copy(actual.final);
    assert.deepEqual(Nine.listen(delivered, 4), row.heard);
    assert.deepEqual(delivered, actual.final);
  }
}

for (const row of reference.paid) {
  const product = Nine.trio(row.first, false).final;
  const witness = Nine.trio(row.witness, true).final;
  assert.deepEqual(product, row.product);
  assert.deepEqual(Nine.listen(witness, 1), row.heard);
  assert.deepEqual(Nine.play([witness], [0]), {
    hand: [row.successor], word: row.heard[0]
  });
}

for (const row of reference.spares) {
  const traveller = copy(row.traveller);
  const actual = Nine.spare(traveller, row.joinFirst);
  assert.deepEqual(actual, row.expected);
  assert.deepEqual(traveller, row.traveller);
  assert.deepEqual(Nine.listen(actual.final, 2), row.heard);
}

for (const row of reference.bench) {
  const hand = copy(row.hand), picks = copy(row.picks);
  assert.deepEqual(Nine.play(hand, picks), row.expected);
  assert.deepEqual(hand, row.hand);
  assert.deepEqual(picks, row.picks);
}

// The listener sees just words from the delivered pair. Different
// preparations with identical deliveries have the same longer report.
const left = Nine.trio([0,1], false);
const right = Nine.trio([1,2], false);
assert.notDeepEqual(left.intermediate, right.intermediate);
assert.deepEqual(left.final, right.final);
assert.deepEqual(Nine.listen(left.final, 6), Nine.listen(right.final, 6));
const genuine = Nine.trio([0,1], true);
const counterfeit = Nine.trio([1,2], true, [[5,3],[4,3],[4,3]]);
assert.notDeepEqual(genuine.intermediate, counterfeit.intermediate);
assert.equal(genuine.interimWord, counterfeit.interimWord);
assert.deepEqual(genuine.final, counterfeit.final);
assert.deepEqual(Nine.listen(genuine.final, 6), Nine.listen(counterfeit.final, 6));
assert.deepEqual(Nine.listen(Nine.spare([4,3], true).final, 2), [14,23]);
assert.deepEqual(Nine.listen(Nine.spare([5,2], false).final, 2), [14,22]);
const paidGenuine = Nine.spare([5,2], true).final;
const paidCounterfeit = Nine.spare([5,3], false).final;
assert.deepEqual(paidGenuine, paidCounterfeit);
assert.deepEqual(Nine.listen(paidGenuine, 6), Nine.listen(paidCounterfeit, 6));
assert.deepEqual(Nine.listen([1,1], 2), []);
assert.deepEqual(Nine.listen([5,8], 0), []);

const hand = copy(Nine.stock);
for (const picks of [[], [-1], [3], [0.5], [0,0], [0,3], [0,1,2]]) {
  assert.throws(() => Nine.play(hand, picks), RangeError);
  assert.deepEqual(hand, Nine.stock);
}
assert.throws(() => Nine.play([[3,3]], [0]), RangeError);
assert.deepEqual(Nine.play([[3,3],[1,2]], [0,1]), {hand:[[4,5]],word:null});
assert.throws(() => Nine.play([[0,2]], [0]), RangeError);
assert.throws(() => Nine.play([[3.5,2]], [0]), RangeError);
assert.throws(() => Nine.play([[Number.MAX_SAFE_INTEGER,1]], [0]), RangeError);
assert.throws(() => Nine.listen([5,8], -1), RangeError);
assert.throws(() => Nine.listen([5,8], 1.5), RangeError);
assert.throws(() => Nine.listen([Number.MAX_SAFE_INTEGER,1], 1), RangeError);
assert.throws(() => Nine.spare([1,1], true), RangeError);
assert.throws(() => Nine.spare([1,1], false), RangeError);
assert.throws(() => Nine.trio([0,0], false), RangeError);

console.log('Nine replay agrees with Python: '+reference.trios.length+
  ' trio preparations, '+reference.paid.length+' paid pairs, '+
  reference.spares.length+' spare orders, '+reference.bench.length+
  ' legal hand-operation prefixes. Listener and validation checks passed.');
