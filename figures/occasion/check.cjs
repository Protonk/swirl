'use strict';
const assert=require('node:assert/strict');
const {move}=require('../../site/slips.js');
const {press,openings,supply,reader,trial,compare}=require('./press.js');

function* permutations(keys) {
  if(!keys.length) yield [];
  for(const key of keys) {
    for(const other of permutations(keys.filter(k=>k!==key))) yield [key,...other];
  }
}

const third=s=>move(move(s)).reduce((x,y)=>x+y);
const orders=[...permutations(['a','b','spareA','spareB'])];
assert.equal(orders.length,24);
let attempts=0;
for(const a of openings) for(const b of openings) for(const keys of orders) {
  const stock={a,b,...supply};
  for(const [i,j,k] of [[0,0,0],[1,2,3],[13,0,1],[0,55,2],[155,101,320]]) {
    for(const first of ['aOut','bOut']) {
      const floor=press();
      for(const key of keys) {
        floor.offer(key,stock[key]);
        assert.equal(floor.has('road'),false);
        assert.throws(()=>floor.offer(key,stock[key]));
      }
      const second=first==='aOut'?'bOut':'aOut';
      for(const where of [first,second]) {
        const n=where==='aOut'?i:j;
        for(let m=0;m<n;m++) assert.ok(floor.wander(where));
        assert.ok(floor.send(where));
        assert.ok(!floor.wander(where));
        assert.ok(!floor.send(where));
        if(where===first) {
          assert.equal(floor.take(),undefined);
          assert.ok(!floor.wander('road'));
        }
      }
      for(let m=0;m<k;m++) assert.ok(floor.wander('road'));
      const hear=reader(floor.take());
      assert.equal(floor.take(),undefined);
      for(let pair=0;pair<3;pair++) {
        const firstCall=hear();
        const done=!firstCall.readings[0].some(Boolean);
        assert.equal(firstCall.answer,done?false:null);
        assert.ok(!floor.wander('road'));
        const {readings,answer}=done?firstCall:hear();
        assert.equal(readings.length,done?1:2);
        assert.equal(answer,third(a)===third(b));
      }
      attempts++;
    }
  }
}
// Release a visitor before the other private fitting has even received its spare.
const partial=press();
partial.offer('b',openings[0]);
partial.offer('a',openings[1]);
assert.ok(!partial.send('bOut'));
partial.offer('spareA',supply.spareA);
assert.ok(partial.send('aOut'));
assert.equal(partial.take(),undefined);
assert.ok(!partial.send('bOut'));
partial.offer('spareB',supply.spareB);
assert.ok(partial.send('bOut'));
assert.ok(partial.take());
assert.equal(compare([]),null);
for(const missing of [[],[false],[false,undefined]]) assert.throws(()=>compare([missing]));
assert.equal(compare([[false,false]]),false);
assert.deepEqual(trial('ok'),{hand:[122n,204n],words:[326n,530n],answer:true});
assert.deepEqual(trial('blank'),{hand:[124n,141n],words:[265n],answer:false});
assert.deepEqual(trial('shift'),{hand:[213n,199n],words:[412n,625n],answer:false});
assert.deepEqual(trial('skip'),{hand:[102n,102n],words:[],answer:null});
assert.deepEqual(trial('interrupt'),{hand:[331n,207n],words:[538n,2276n],answer:true});
console.log(attempts,'deliveries checked, plus one late fitting and all five worked deals.');
