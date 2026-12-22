// Prediction before running: the two sets of twelve triangles should
// make a cubic bipartite face-adjacency graph. I expect more than three
// complete pairings, every road to be selectable, and none to be forced.
// I make no prediction that every road occurs equally often.
// The carried flag [0,1,+1] should return after three steps, six if
// the supplied sign of road 01 is changed.
'use strict';
const assert=require('node:assert/strict');
const Roads=require('../../figures/five-returns/roads.js');
const map=Roads.nine(false);
assert.equal(map.faces.length,24);
const edgeKey=(i,j)=>[Math.min(i,j),Math.max(i,j)].join('');
const incidence=new Map();
for(const [i,face] of map.faces.entries()){
  assert.equal(face.length,3);
  assert.equal(new Set(face.map(([a])=>a)).size,3);
  for(const [j,flag] of face.entries()){
    assert.deepEqual(map.next(flag),face[(j+1)%3]);
    const key=edgeKey(flag[0],flag[1]);
    if(!incidence.has(key))incidence.set(key,[]);
    incidence.get(key).push(i);
  }
}
assert.equal(incidence.size,36);
const neighbours=map.faces.map(()=>[]);
const roads=[...incidence.entries()].sort(([a],[b])=>a.localeCompare(b));
for(const [,faces] of roads){
  assert.equal(faces.length,2);
  const [a,b]=faces;
  assert.notEqual(a,b);
  neighbours[a].push(b);neighbours[b].push(a);
}
assert.ok(neighbours.every(list=>list.length===3));

const size=map.faces.length,all=(1<<size)-1,memo=new Map([[0,1n]]);
function count(mask){
  if(memo.has(mask))return memo.get(mask);
  const i=31-Math.clz32(mask&-mask);
  const rest=mask^(1<<i);
  let total=0n;
  // Count distinct road choices, even if two sides have the same neighbour.
  for(const j of neighbours[i])if(rest&(1<<j))total+=count(rest^(1<<j));
  memo.set(mask,total);
  return total;
}
const total=count(all);
const byRoad=roads.map(([road,[a,b]])=>[road,count(all^(1<<a)^(1<<b))]);
assert.equal(byRoad.reduce((n,[,count])=>n+count,0n),12n*total);
for(let i=0;i<size;i++){
  const incident=roads.map(([,faces],j)=>faces.includes(i)?byRoad[j][1]:0n);
  assert.equal(incident.reduce((a,b)=>a+b,0n),total);
}

// Independent count by the permanent of the actual bipartite adjacency
// matrix, with a fixed road's two incident faces removed for its count.
const colour=Array(size).fill(-1);
for(let start=0;start<size;start++)if(colour[start]<0){
  const queue=[start];colour[start]=0;
  for(let h=0;h<queue.length;h++){
    const i=queue[h];
    for(const j of neighbours[i]){
      if(colour[j]<0){colour[j]=1-colour[i];queue.push(j)}
      else assert.notEqual(colour[j],colour[i]);
    }
  }
}
const left=colour.map((c,i)=>c===0?i:-1).filter(i=>i>=0);
const right=colour.map((c,i)=>c===1?i:-1).filter(i=>i>=0);
assert.deepEqual([left.length,right.length],[12,12]);
function permanent(excluded=[]){
  const a=left.filter(i=>!excluded.includes(i)),b=right.filter(i=>!excluded.includes(i));
  let partial=new Map([[0,1n]]);
  for(const i of a){
    const next=new Map();
    for(const [used,n] of partial){
      for(const j of neighbours[i]){
        const k=b.indexOf(j);
        if(k<0||used&(1<<k))continue;
        const mask=used|(1<<k);
        next.set(mask,(next.get(mask)||0n)+n);
      }
    }
    partial=next;
  }
  return partial.get((1<<b.length)-1)||0n;
}
assert.equal(permanent(),total);
for(const [i,[,faces]] of roads.entries())assert.equal(permanent(faces),byRoad[i][1]);

console.log('24 faces, 36 shared roads, 12 + 12 bipartition.');
console.log('Complete pairings:',String(total));
for(let i=0;i<8;i++){
  console.log(byRoad.filter(([road])=>road[0]===String(i))
    .map(([road,n])=>road+'='+n).join(' '));
}
console.log('Forced roads:',byRoad.filter(([,n])=>n===total).map(([road])=>road).join(', ')||'none');
console.log('Absent roads:',byRoad.filter(([,n])=>n===0n).map(([road])=>road).join(', ')||'none');
assert.ok(total>3n);
assert.ok(byRoad.every(([,n])=>n>0n&&n<total));
// Reproduce the observed finite counts on subsequent runs.
assert.equal(total,120n);
assert.ok(byRoad.every(([,n])=>n===40n));

function returnFlag(world){
  const start=[0,1,1],flags=[start];
  let flag=start;
  do {
    flag=world.next(flag);
    flags.push(flag);
    assert.ok(flags.length<=4*world.e+1);
  }while(flag.some((v,i)=>v!==start[i]));
  return flags;
}
const before=returnFlag(map),after=returnFlag(Roads.nine(true));
assert.equal(before.length-1,3);
assert.equal(after.length-1,6);
console.log('Unchanged road flag:',JSON.stringify(before));
console.log('Changed road flag:  ',JSON.stringify(after));

// Prediction before this second count: 01 and 12 cannot both occur,
// since they bound the same triangle 012. Around station 1, 01 and 14
// are opposite (positions zero and four), so I expect a co-occurrence.
// Each pairing selects twelve roads, hence the degree sum is 24. At a
// station no two consecutive roads can be selected, since their corner
// belongs to one triangle. The eight-road ring therefore allows at most
// degree four, forcing at least three stations away from degree two.
// I do not yet know whether that bound is attained or whether 0,1,2
// can all have degree two.
const atOne=map.order[1];
assert.equal((atOne.indexOf(4)-atOne.indexOf(0)+8)%8,4);
const faceOf=new Map(roads);
function together(a,b){
  const faces=[...faceOf.get(a),...faceOf.get(b)];
  if(new Set(faces).size<4)return 0n;
  return count(faces.reduce((mask,i)=>mask^(1<<i),all));
}

const sidesAt=map.faces.map(()=>[]);
for(const [road,[a,b]] of roads){
  sidesAt[a].push({road,other:b});
  sidesAt[b].push({road,other:a});
}
const degrees=Array(9).fill(0),selected=new Set();
const degreeCounts=Array.from({length:9},()=>Array(5).fill(0));
const twos=Array(10).fill(0);
let assignments=0,zeroOneTwo=0,pair0112=0,pair0114=0,even=0;
function visit(mask){
  if(!mask){
    assignments++;
    assert.equal(selected.size,12);
    assert.equal(degrees.reduce((a,b)=>a+b,0),24);
    assert.ok(degrees.every(n=>n<=4));
    for(const [i,degree] of degrees.entries()){
      const ring=map.order[i];
      for(const [j,v] of ring.entries())
        assert.ok(!(selected.has(edgeKey(i,v))&&selected.has(edgeKey(i,ring[(j+1)%8]))));
      degreeCounts[i][degree]++;
    }
    twos[degrees.filter(n=>n===2).length]++;
    if(degrees.every(n=>n%2===0))even++;
    if(degrees.slice(0,3).every(n=>n===2))zeroOneTwo++;
    if(selected.has('01')&&selected.has('12'))pair0112++;
    if(selected.has('01')&&selected.has('14'))pair0114++;
    return;
  }
  const i=31-Math.clz32(mask&-mask),rest=mask^(1<<i);
  for(const {road,other} of sidesAt[i])if(rest&(1<<other)){
    const [a,b]=road.split('').map(Number);
    selected.add(road);degrees[a]++;degrees[b]++;
    visit(rest^(1<<other));
    selected.delete(road);degrees[a]--;degrees[b]--;
  }
}
visit(all);
assert.equal(BigInt(assignments),total);
assert.equal(BigInt(pair0112),together('01','12'));
assert.equal(BigInt(pair0114),together('01','14'));
assert.equal(twos.reduce((a,b)=>a+b,0),assignments);
for(const histogram of degreeCounts){
  assert.equal(histogram.reduce((a,b)=>a+b,0),assignments);
  assert.equal(histogram.reduce((a,b,d)=>a+b*d,0),8*40);
}
assert.equal(degreeCounts.reduce((total,h)=>total+h.reduce((a,b,d)=>a+b*d,0),0),24*assignments);
assert.equal(twos.reduce((a,b,n)=>a+b*n,0),degreeCounts.reduce((a,h)=>a+h[2],0));
const maxTwo=twos.findLastIndex(n=>n>0);
console.log('Station 1 ring:',atOne.join(' '));
console.log('Co-selected roads 01+12:',pair0112,'01+14:',pair0114);
console.log('Degree histogram at each station (degrees 0..4):');
for(const [i,h] of degreeCounts.entries())console.log(i,h.join(' '));
console.log('Number of degree-two stations -> assignments:',
  twos.map((n,i)=>i+'='+n).join(' '));
console.log('Assignments with degree two at stations 0,1,2:',zeroOneTwo);
console.log('At least',9-maxTwo,'stations are not degree two; bound attained.');
assert.equal(pair0112,0);
assert.ok(pair0114>0);
assert.ok(maxTwo<=6);
// Fix the newly observed counts for subsequent reruns.
assert.equal(pair0114,14);
assert.ok(degreeCounts.every(h=>h.join(',')==='0,8,38,60,14'));
assert.deepEqual(twos,[21,0,27,30,18,18,6,0,0,0]);
assert.equal(zeroOneTwo,8);
assert.equal(maxTwo,6);
assert.equal(even,6);
console.log('Assignments with even degree at every station:',even);
