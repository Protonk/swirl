// Run from the checkout with node figures/eclipse/check.cjs.
'use strict';
const assert=require('node:assert/strict');
const ride=require('./eclipse.js');
const paper=require('../../site/freehand/field.js');
const scale=require('../../site/freehand/ruler.js');
const bottle=require('../ant-sky/freehand/bottle.js');
const print=require('../ant-sky/freehand/print.js');

const frames=ride.journey(),opening=frames[0].field;
assert.equal(frames.length,505);
assert.equal(new Set(opening.tables.map(t=>t.lane)).size,21);
for(const [i,t] of opening.tables.entries()){
  const [b,a]=opening.queue[2*i].pair;
  assert.equal(a+b,t.n);
  assert.ok(a>b);
  assert.equal((scale.rank(a)+scale.rank(b))/2%6,4.5);
  assert.deepEqual(opening.queue[2*i+1].pair,[a,b]);
}
let lifts=0;
for(const {field,step,positions,call} of frames){
  const view=ride.view(field),hash=paper.pack(field,view);
  assert.deepEqual(paper.unpack(hash),{field,view});
  assert.equal(field.tables.length,21);
  assert.equal(field.queue.length+field.tables.filter(t=>t.guest).length,42);
  assert.equal(positions.length,294);
  if(!step)continue;
  if(step.seat)assert.equal(step.source.lane,step.seat.lane);
  if(step.seat?.guest){
    assert.ok(step.made&&!step.made.guest);
    lifts++;
  }
  if(call%84===0){
    const before=frames[call-84].field;
    assert.deepEqual(field.tables.map(t=>t.lane),before.tables.map(t=>t.lane));
    for(let i=0;i<21;i++){
      const [b,a]=before.queue[2*i].pair;
      assert.equal(field.tables[i].n,2n*a+b);
      assert.deepEqual(field.queue[2*i].pair,[a,a+b]);
      assert.deepEqual(field.queue[2*i+1].pair,[a+b,a]);
    }
  }
}
assert.equal(lifts,126);
assert.deepEqual(frames[42].field.tables,frames[84].field.tables);
for(const [call,places] of [[0,1],[42,1],[84,20],[168,21]]){
  const home=bottle.install(frames[call].field,0).positions;
  assert.equal(new Set(home.map(point=>point.join())).size,places);
}
const links=frames[84].field.queue.filter((_,i)=>i%2===0).map(p=>p.pair);
for(const [a,b,m] of [[5150n,5473n,19],[92413n,98209n,25]]){
  assert.ok(links.some(([x,y])=>x===a&&y===b));
  assert.equal(scale.rank(a),m+3/8);
  assert.equal(scale.rank(b),m+1/2);
}
console.log('505 Freehand links, 126 matched lifts and six advances of all 21 gliders.');

// Check before projecting, after the angular cut and after the palette.
// The current width can change how many different rays share a pixel.
const lit=row=>row.filter(n=>n!==0).length;
const total=row=>row.reduce((x,y)=>x+y,0);
for(let seat=0;seat<21;seat++){
  const {samples,stops}=ride.ride(frames,seat);
  assert.equal(samples.length,1267);
  for(const {call,field} of frames){
    const {lane,x,y,t}=samples[stops[call]];
    const table=field.tables.find(s=>s.lane===lane);
    assert.equal(t,1);
    assert.deepEqual([x,y],bottle.point(bottle.unfold(0)[0],scale.rank(table.n),1/8));
  }
  const w=730,counts=ride.expose(frames,samples,w);
  for(let i=0;i<samples.length;i++){
    const row=counts.subarray(i*w,(i+1)*w);
    assert.equal(total(row),294);
    for(const n of row)assert.equal(print.colour[n]!==print.colour[0],n>0);
  }
}
const {samples,stops}=ride.ride(frames,0);
for(const [call,rays,columns,marks] of [[0,7,[7,7,7],7],[42,7,[7,7,7],7],[84,140,[85,95,97],74]]){
  const {positions,field}=frames[call],here=samples[stops[call]];
  const angles=new Set(positions.map(([x,y])=>Math.atan2(y-here.y,x-here.x)));
  assert.equal(angles.size,rays);
  assert.deepEqual([390,730,1920].map(w=>lit(ride.expose(frames,[here],w))),columns);
  const walk=bottle.record(field,{alignment:'oldest'}).look(0);
  assert.equal(lit(walk),marks);
  assert.equal(total(walk),294);
  if(call!==84)assert.ok(walk.every(n=>!n||n===42));
}
console.log('Every reading in all 21 seats retains 294 sights. First seat at call 84 gives 140 bearings and 95 lit columns at 730 pixels.');
