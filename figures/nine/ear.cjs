'use strict';
const assert=require('node:assert/strict');
const Nine=require('./paper.js'),Ear=require('./ear.js');
const allowed={13:[false],14:[false,true],15:[false,true],16:[true]};
for(let left=1;left<7;left++)for(const joinFirst of [false,true]){
  const values=[(left-.5)/6,joinFirst?.25:.75],game=Ear.make(()=>values.shift());
  const hand=Nine.spare([left,7-left],joinFirst).final;
  const expected=Nine.listen(hand,2);
  assert.deepEqual(game.read(),{words:[],orders:[false,true]});
  assert.equal(game.reveal(),null);
  assert.equal(game.hear(),true);
  assert.deepEqual(game.read(),{words:expected.slice(0,1),orders:allowed[expected[0]]});
  assert.equal(game.reveal(),null);
  assert.equal(game.hear(),true);
  assert.deepEqual(game.read(),{words:expected,orders:[joinFirst]});
  assert.equal(game.hear(),false);
  assert.deepEqual(game.reveal(),{opening:[left,7-left],joinFirst,delivered:hand});
  const exposed=game.read();exposed.words.push(99);
  assert.deepEqual(game.read().words,expected);
}
assert.deepEqual(Ear.possibilities([13,22]),[]);
console.log('All 12 covered preparations, both local turns, early inference and delayed reveal passed.');
