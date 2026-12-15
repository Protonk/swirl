"use strict";
// The same engine as index.html. Expose it to the optional cross-check.
const assert=require("node:assert/strict");
const {World,testLap,threePoints,windingTrial}=require("./post.js");
const [n,seed,ticks,stride,mode,sigma]=process.argv.slice(2);
if(mode==="mixed") {
  const {wind,rows}=windingTrial();
  assert.deepEqual(wind,[0,0,-1]);
  assert.deepEqual(rows[64],{t:64,circuits:21512,wound:0,height:-4,i:1414,report:1});
}
const p=new World(+n,+seed,mode,+sigma);
const tags=p.letters.slice(), routes=p.exits.slice();
const rows=[];
for(let t=0;t<=ticks;t++){
  if(t) p.step();
  if(t%stride && t!==+ticks) continue;
  const {count,longest}=p.inspect(), digest=p.digest();
  for(const {w,peak,ssd} of p.scales()) {
    rows.push([t,digest,p.length,count,longest,w,peak,ssd].map(String));
  }
}
const {start,longest}=p.inspect();
const lap=testLap(p,p.order.subarray(start,start+longest),16);
for(let t=0;t<ticks;t++) p.step(true);
assert.deepEqual(p.letters,tags);
assert.deepEqual(p.exits,routes);
const stamps=threePoints(+sigma).map(({t,home,bit,slot})=>[t, home, bit, slot]);
console.log(JSON.stringify({rows,lap,stamps}));
