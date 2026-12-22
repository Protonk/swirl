const assert=require('node:assert/strict');
const Find=require('./find.js');
const AntSky=require('../road.js');
const Bottle=require('../freehand/bottle.js');
const Paper=require('../../../site/freehand/field.js');
const {windowOf,papers,candidate,heldOut,bins,compareBins}=Find;
const original=windowOf(null,'all',110,256,57);
assert.deepEqual(original.map(r=>r.count),[0,...Array(55).fill(1),0]);
for(const r of original.slice(1,-1)){
  const p=r.reports[0];
  assert.deepEqual(p.ray,[-537,215]);
  assert.equal(p.id,623-2*r.k);
  assert.equal(p.roadPlace,(r.k+p.id)&2047);
  assert.ok(p.offset<.5);
}
const [a,b]=windowOf(null,'all',42,243,2);
assert.equal(a.reports.find(p=>p.id===1986).roadPlace,181);
assert.equal(b.reports.find(p=>p.id===1986).roadPlace,182);
assert.equal(b.reports.find(p=>p.roadPlace===181).id,1985);
const library=papers();
assert.equal(library.length,34);
for(const p of library)assert.deepEqual(Paper.unpack(p.hash).field,p.field);
const scores=library.map(p=>candidate(p,'all',110,original.map(r=>r.count)));
scores.sort((a,b)=>a.score-b.score);
assert.equal(scores[0].start,684);
assert.equal(scores[0].score,0);
assert.equal(scores[0].field.tables[0].n,36n);
assert.deepEqual(scores[0].field.tables[0].guest,[36n,31n]);
const match=windowOf(scores[0].source,'all',110,684,57);
assert.deepEqual(original.map(r=>r.count),match.map(r=>r.count));
assert.deepEqual(heldOut(original,match),{split:110,neighbours:15});
const cuts=[0,.249999,.25,.499999,.5,.749999,.75,.999999].map(offset=>({offset}));
assert.deepEqual(bins(cuts,2),[4,4]);
assert.deepEqual(bins(cuts,4),[2,2,2,2]);
// The diamond remainder for r=256 and side=0,1,2,3 yields .5,.75,0,.25.
assert.deepEqual(bins([0,1,2,3].map(side=>({side,r:256})),4),[1,1,1,1]);
assert.equal(compareBins(original,match,1).disagree,0);
for(const parts of [2,4]){
  const comparison=compareBins(original,match,parts);
  assert.equal(comparison.disagree,55);
  assert.equal(comparison.first,1);
  assert.deepEqual(comparison.a[1],parts===2?[1,0]:[1,0,0,0]);
  assert.deepEqual(comparison.b[1],parts===2?[0,1]:[0,0,0,1]);
  assert.equal(comparison.errors.reduce((sum,n)=>sum+n),110);
  for(let i=0;i<original.length;i++){
    assert.equal(comparison.a[i].reduce((sum,n)=>sum+n),original[i].count);
    assert.equal(comparison.b[i].reduce((sum,n)=>sum+n),match[i].count);
  }
}
assert.ok(match.slice(1,-1).every(r=>r.reports[0].id===209&&r.reports[0].offset>.5));
assert.equal(scores.filter(s=>s.score===0).length,3);
const wrap=windowOf(null,'all',0,2046,4);
assert.deepEqual(wrap.map(r=>r.k),[2046,2047,0,1]);
for(const r of wrap)assert.equal(r.before,AntSky.look(r.k)[255]);
const source=Bottle.record(library[0].field,{alignment:'oldest'});
for(const aim of ['ahead','inward','outward','behind']){
  const first=windowOf(source,aim,0,2047,2);
  const last=windowOf(source,aim,63,2047,2);
  for(const r of first){
    assert.equal(r.before,null);
    assert.equal(r.after,source.look(r.k,null,aim)[1]);
  }
  for(const r of last){
    assert.equal(r.after,null);
    assert.equal(r.before,source.look(r.k,null,aim)[62]);
  }
}
let sum=0,changes=0,previous;
for(let k=0;k<AntSky.size;k++){
  const count=AntSky.look(k).reduce((a,b)=>a+b);
  sum+=count;
  if(k&&count!==previous)changes++;
  previous=count;
}
assert.equal(sum,421836);
assert.equal(changes,1683);
assert.equal(changes+(previous!==AntSky.look(0).reduce((a,b)=>a+b)),1684);
// The direct sky has exactly one full-sky report per installed image.
// This verifies the entire tested library, all 2048 readings per paper.
for(const p of library){
  const s=Bottle.record(p.field,{alignment:'oldest'});
  for(let k=0;k<2048;k++)
    assert.equal(s.look(k).reduce((a,b)=>a+b),s.frame(k).positions.length);
}
console.log('Filament witness, scores, split, adjacent walls, wrap and full-lap totals checked.');
