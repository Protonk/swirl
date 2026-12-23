'use strict';
const assert=require('node:assert/strict');
const {openings,supply,sum}=require('../occasion/ear.js');
const {move,join}=require('../../site/slips.js');
const {traveller,deal}=require('./walk.js');
const third=s=>sum(move(move(s)));
assert.throws(()=>traveller([1n,1n]));
for(const opening of openings) {
  for(let skip=0;skip<12;skip++) {
    const fast=traveller(opening), slow=traveller(opening);
    let hand=opening;
    for(let i=0;i<=skip;i++) {
      assert.equal(fast.untilMatch(),true);
      for(let j=0;j<(i?12:4);j++) {
        assert.ok(slow.step());
        hand=move(hand);
      }
      assert.deepEqual(fast.see(),slow.see());
      assert.equal(fast.see().offered,third(opening)===33n || i%2===0);
    }
    if(!fast.see().offered) assert.equal(fast.take(supply.spareB),null);
    assert.equal(fast.take(null),null);
    assert.deepEqual(fast.take(supply.spareB,true),join(hand,supply.spareB));
    assert.deepEqual(slow.take(supply.spareB,true),join(hand,supply.spareB));
    assert.equal(fast.take(supply.spareB,true),null);
    assert.ok(!fast.step());
  }
}
let checked=0;
for(let left=0;left<4;left++) for(let right=0;right<4;right++)
  for(let pass=0;pass<6;pass++) for(const travel of [0,1,8,222]) {
    const g=deal(left,right);
    assert.equal(g.hear(),null);
    assert.ok(!g.accept());
    assert.ok(!g.wander());
    for(let i=0;i<=pass;i++) {
      do {g.untilMatch();} while(!g.see().offered);
    }
    assert.ok(g.accept());
    assert.ok(!g.accept());
    assert.equal(g.untilMatch(),false);
    for(let j=0;j<travel;j++) assert.ok(g.wander());
    const first=g.hear();
    assert.ok(!g.wander());
    const answer=first.answer ?? g.hear().answer;
    assert.equal(answer,third(openings[left])===third(openings[right]));
    checked++;
  }
for(const left of [2,3]) {
  const g=deal(left,2);
  g.untilMatch();g.untilMatch();
  assert.ok(!g.accept());
  assert.ok(g.accept(true));
  assert.equal(g.hear().answer,null);
  assert.equal(g.hear().answer,left===2);
}
console.log('Matched every shortcut against real moves across 48 walks and checked',checked,'deliveries.');
