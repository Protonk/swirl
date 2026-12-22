// Prediction recorded in survey.md before this count.
'use strict';
const assert=require('node:assert/strict');
const Roads=require('../../figures/five-returns/roads.js');
const table=Roads.nine(false),n=table.n;
const key=(a,b)=>Math.min(a,b)+','+Math.max(a,b);
const edges=[],edgeIndex=new Map();
for(let a=0;a<n;a++)for(let b=a+1;b<n;b++){
  edgeIndex.set(key(a,b),edges.length);edges.push([a,b]);
}
const index=(a,b)=>edgeIndex.get(key(a,b)),bit=(a,b)=>1n<<BigInt(index(a,b));
const incidence=edges.map(()=>[]);
for(const [face,flags] of table.faces.entries()){
  assert.equal(flags.length,3);
  for(const [a,b] of flags)incidence[index(a,b)].push(face);
}
assert.ok(incidence.every(f=>f.length===2));
const adjacency=table.faces.map(()=>[]);
for(const [e,[a,b]] of incidence.entries()){
  adjacency[a].push([e,b]);adjacency[b].push([e,a]);
}
const even=[],degree=Array(n).fill(0);
let allPairings=0;
function match(remaining,chosen){
  if(!remaining){
    allPairings++;
    if(degree.every(d=>d%2===0))even.push(chosen);
    return;
  }
  const a=31-Math.clz32(remaining&-remaining),rest=remaining^(1<<a);
  for(const [e,b] of adjacency[a])if(rest&(1<<b)){
    const [i,j]=edges[e];degree[i]++;degree[j]++;
    match(rest^(1<<b),chosen|(1n<<BigInt(e)));
    degree[i]--;degree[j]--;
  }
}
match((1<<24)-1,0n);
assert.deepEqual([allPairings,even.length],[120,6]);
const positive=(mask,a,b)=>mask&bit(a,b)?1:-1;
const maskOf=sign=>edges.reduce((mask,[a,b])=>sign(a,b)===1?mask|bit(a,b):mask,0n);
const base=maskOf((a,b)=>table.transport[a][b]);
function product(values){return values.reduce((p,s)=>p*s,1)}
function stationProducts(mask){
  return Array.from({length:n},(_,a)=>product(edges.filter(([i,j])=>i===a||j===a).map(([i,j])=>positive(mask,i,j))));
}
function degrees(mask){
  return Array.from({length:n},(_,a)=>edges.filter(([i,j])=>(i===a||j===a)&&positive(mask,i,j)===1).length);
}
// For K9 and any frame vector a, P'_i=P_i*A*a_i. Fix a_0=+1.
const products=stationProducts(base),a=products.map(p=>p*products[0]);
const evenBase=maskOf((i,j)=>a[i]*positive(base,i,j)*a[j]);
assert.ok(stationProducts(evenBase).every(p=>p===1));
assert.deepEqual(degrees(evenBase),Array(n).fill(4));
assert.ok(even.every(mask=>degrees(mask).reduce((x,y)=>x+y,0)===24));
assert.ok(!even.includes(evenBase));
console.log('Even representative of table: nine degree-four stations, eighteen positive roads.');
console.log('Even paired choices:',even.length);

// A closed itinerary is a list of successive stations, including
// the initial station again at the end. Same route in each table.
const returned=(mask,walk)=>product(walk.slice(1).map((v,i)=>positive(mask,walk[i],v)));
function response(walk){
  const sign=returned(base,walk);
  return even.reduce((m,mask,i)=>m|(returned(mask,walk)!==sign?1<<i:0),0);
}
const full=(1<<even.length)-1;
for(const face of table.faces){
  assert.equal(response(Roads.walk(face)),0);
  assert.equal(returned(base,Roads.walk(face)),1);
}
const shortest=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
  const walk=[i,j,k,i];
  if(response(walk)===full)shortest.push(walk);
}
console.log('Common distinguishing three-road itineraries:',shortest.map(w=>w.join('')).join(' ')||'none');

// Search arbitrary closed walks with the six-bit relative response
// carried as investigator state. No requirement that paths follow
// the signed next rule.
const edgeResponse=edges.map(([a,b])=>even.reduce((m,mask,i)=>m|(positive(mask,a,b)!==positive(base,a,b)?1<<i:0),0));
function shortestClosed(start){
  const queue=[{at:start,bits:0,walk:[start]}],seen=new Set([start+',0']);
  for(let h=0;h<queue.length;h++){
    const {at,bits,walk}=queue[h];
    if(at===start&&bits===full)return walk;
    for(let to=0;to<n;to++)if(to!==at){
      const next=bits^edgeResponse[index(at,to)],key=to+','+next;
      if(seen.has(key))continue;
      seen.add(key);queue.push({at:to,bits:next,walk:[...walk,to]});
    }
  }
  return null;
}
const closed=Array.from({length:n},(_,i)=>shortestClosed(i)).filter(Boolean).sort((a,b)=>a.length-b.length);
console.log('Shortest arbitrary common-sign distinguishing closed walk:',closed[0]?.join(' ')||'none');
assert.equal(closed.length,0);
const triangles=[];
for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
  const walk=[i,j,k,i],mask=response(walk);
  if(mask)triangles.push({walk,mask});
}
const triangleMasks=[...new Set(triangles.map(t=>t.mask))].sort((a,b)=>a-b);
console.log('Nonzero relative triangle masks:',triangleMasks.map(m=>m.toString(2).padStart(6,'0')).join(' '));
const pairs=[];
for(let i=0;i<triangles.length;i++)for(let j=i+1;j<triangles.length;j++)
  if((triangles[i].mask|triangles[j].mask)===full)pairs.push([triangles[i].walk,triangles[j].walk]);
console.log('Pairs of triangles covering all six:',pairs.length,pairs[0]?.map(w=>w.join('')).join(' and ')||'none');

// Every closed response is an XOR of rooted triangle responses. Find
// an odd set of alternatives whose relative signs multiply to a frame
// change, which precludes the all-six negative response.
const basis=[];
for(let i=1;i<n;i++)for(let j=i+1;j<n;j++)basis.push(response([0,i,j,0]));
const parity=x=>{let p=0;while(x){p^=1;x&=x-1}return p};
const obstruction=Array.from({length:full},(_,i)=>i+1)
  .find(mask=>parity(mask)&&basis.every(vector=>parity(mask&vector)===0));
assert.ok(obstruction);
const witnesses=even.map((_,i)=>i+1).filter(i=>obstruction&(1<<(i-1)));
assert.deepEqual(witnesses,[2,3,6]);
console.log('Three alternatives whose relative signs cancel on all circuits:',witnesses.join(' '));
const relativeProduct=edges.reduce((mask,[i,j])=>{
  const minus=parity(edgeResponse[index(i,j)]&obstruction);
  return minus?mask|bit(i,j):mask;
},0n);
const changedFrame=Array.from({length:n},(_,i)=>i===0?1:relativeProduct&bit(0,i)?-1:1);
assert.ok(edges.every(([i,j])=>Boolean(relativeProduct&bit(i,j))===(changedFrame[i]*changedFrame[j]===-1)));
console.log('Relative product is a frame reversal at',changedFrame.map((s,i)=>s===-1?i:-1).filter(i=>i>=0).join(' '));
function turns(walk){
  return walk.slice(0,-1).map((j,i)=>{
    const incoming=walk[(i+walk.length-2)%(walk.length-1)],outgoing=walk[i+1],ring=table.order[j];
    const d=(ring.indexOf(outgoing)-ring.indexOf(incoming)+ring.length)%ring.length;
    return d>ring.length/2?d-ring.length:d;
  });
}
function report(walk){
  console.log('Itinerary',walk.join(''),'table sign',returned(base,walk),'alternative signs',
    even.map(mask=>returned(mask,walk)).join(' '),'local turns',turns(walk).join(' '));
}
assert.equal(pairs.length,588);
assert.deepEqual(pairs[0],[[0,1,5,0],[0,1,7,0]]);
assert.deepEqual([...pairs[0], [0,1,4,0]].map(w=>[base,...even].map(m=>returned(m,w))),[
  [-1,-1,1,1,1,-1,-1],
  [1,-1,1,-1,1,-1,-1],
  [-1,1,-1,-1,-1,-1,-1]
]);
for(const walk of pairs[0])report(walk);
report([0,1,4,0]);

const adjacent=w=>turns(w).every(d=>Math.abs(d)===1);
const opposite=w=>turns(w).every(d=>Math.abs(d)===4);
const adjacentOrOpposite=w=>turns(w).every(d=>[1,4].includes(Math.abs(d)));
const nonAdjacent=w=>turns(w).filter(d=>Math.abs(d)!==1).length;
const best=pairs.slice().sort((a,b)=>a.reduce((n,w)=>n+nonAdjacent(w),0)-b.reduce((n,w)=>n+nonAdjacent(w),0))[0];
console.log('Min nonadjacent junctions in a covering pair of triangles:',
  best.reduce((n,w)=>n+nonAdjacent(w),0));
best.forEach(report);
for(const [name,accept] of [['adjacent',adjacent],['opposite',opposite],['adjacent/opposite',adjacentOrOpposite]]){
  const eligible=triangles.filter(t=>accept(t.walk));
  const union=eligible.reduce((m,t)=>m|t.mask,0);
  const covering=pairs.filter(pair=>pair.every(accept));
  console.log(name,'nonzero triangular routes',eligible.length,'coverage',union.toString(2),
    'covering pairs',covering.length);
  if(covering.length)covering[0].forEach(report);
}

// Keep the rings fixed and actually use the alternative transport tables.
const triangleKey=face=>face.map(([i])=>i).sort((a,b)=>a-b).join('');
const original=new Set(table.faces.map(triangleKey));
for(const [i,mask] of even.entries()){
  const changed=Roads.complete(table.order,(a,b)=>positive(mask,a,b));
  const histogram={};
  for(const face of changed.faces)histogram[face.length]=(histogram[face.length]||0)+1;
  const triples=changed.faces.filter(f=>f.length===3);
  assert.ok(triples.every(f=>original.has(triangleKey(f))));
  const retained=table.faces.filter(face=>face.every(([a,b])=>positive(mask,a,b)===positive(base,a,b)));
  assert.deepEqual(triples.map(triangleKey).sort(),retained.map(triangleKey).sort());
  assert.equal(retained.length,[2,10,6,10,10,6][i]);
  console.log('Choice',i+1,'actual boundary lengths',JSON.stringify(histogram),'old triangles retained',retained.length);
}
