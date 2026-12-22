'use strict';
const assert=require('node:assert/strict');
const Road=require('../ant-sky/road.js');
const Footfall=require('./walk.js');
const keys=['mark','count'];
const expected=(k,mark)=>({mark,count:Road.look(k&Road.mask)[mark]});
for(const start of [0,1,255,256,257,1023,1024,2047]){
  for(const mark of [0,42,110,255]){
    for(const [kind,delta] of [['carry',1],['hand-one',0],['hand-two',1]]){
      const player=Footfall.make(()=>start/Road.size);
      assert.deepEqual(player.dial(mark),expected(start,mark));
      const got=player.appoint(kind);
      assert.deepEqual(got.before,expected(start,mark));
      assert.deepEqual(got.received,expected(start+delta,mark));
      assert.deepEqual(Object.keys(got.received),keys);
      const next=player.appoint('carry');
      assert.deepEqual(next.before,got.received);
      assert.deepEqual(next.received,expected(start+delta+1,mark));
    }
    const player=Footfall.make(()=>start/Road.size);
    player.dial(mark);
    const got=player.compare();
    assert.deepEqual(got.replies.carry,got.replies['hand-two']);
    assert.deepEqual(got.before,got.replies['hand-one']);
    assert.deepEqual(got.received,expected(start+2,mark));
    assert.deepEqual(player.appoint('carry').received,expected(start+3,mark));
  }
}
assert.throws(()=>Footfall.make().dial(256));
assert.throws(()=>Footfall.make().appoint('future'));
console.log('Local carried and handed latches, two-footfall return, wrap and repeated holder changes passed.');
