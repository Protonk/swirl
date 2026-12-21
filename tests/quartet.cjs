// Run from the Swirl root with node tests/quartet.cjs
'use strict';
const assert=require('node:assert/strict');
const fs=require('node:fs');
const path=require('node:path');
const vm=require('node:vm');
const Sheets=require('../site/sheets.js');
const source=fs.readFileSync(path.join(__dirname,'../site/journeys.js'),'utf8');
const {pencil}=vm.runInNewContext(source+'\n;Journeys');
const near=(p,q)=>p.every((v,i)=>Math.abs(v-q[i])<1e-10);

// Trace the actual public meshes. Independently use a list of other
// stations in rim order for each choice of the next road.
for(const [n,lengths,chi] of [[3,[6],1],[4,[6,6],0],[5,[20],-4],[6,[10,10,10],-6]]){
  const m=Sheets.model(n);
  const {points,polygons,edgeOf,edgeCount,strips,place,map}=m;
  const steps=lengths[0],e=n*(n-1)/2;
  assert.deepEqual(map.faces.map(f=>f.length),lengths);
  assert.equal(points.length-edgeCount+polygons.length,chi);
  const stations=Array.from({length:n},(_,i)=>i);
  assert.ok(points.every(p=>p.length===3&&p.every(Number.isFinite)));

  // Check all edge incidences in the final mesh. The first n vertices
  // are the original stations, retained through every subdivision.
  const edges=new Map(),counts=new Uint8Array(edgeCount);
  for(const [i,f] of polygons.entries()){
    assert.equal(new Set(f).size,4);
    for(const [k,a] of f.entries()){
      const b=f[(k+1)%4],id=edgeOf[4*i+k];
      const key=Math.min(a,b)*points.length+Math.max(a,b);
      if(edges.has(key))assert.equal(edges.get(key),id);
      else edges.set(key,id);
      counts[id]++;
    }
  }
  assert.equal(edges.size,edgeCount);
  assert.ok(counts.every(c=>c===2));

  // The displayed starts may differ from the enumerator's. Read both
  // directions to check complete, disjoint flag coverage, including signs.
  const seen=new Set(),lanes=new Set(),roads=new Map();
  const stride=Sheets.divisions*m.size;
  for(const [f,face] of map.faces.entries()){
    assert.equal(face.length,steps);
    const grid=strips[f];
    assert.ok(grid.every(r=>r[0]===r.at(-1)&&r.length===steps*stride+1));
    for(const [i,flag] of face.entries()){
      const [a,b,s]=flag;
      const ring=stations.filter(x=>x!==b);
      const next=ring[(ring.indexOf(a)+s+ring.length)%ring.length];
      assert.deepEqual(face[(i+1)%steps],[b,next,-s]);
      for(const dir of [flag,[b,a,s]])seen.add(dir.join());
      const seam=grid[0].slice(i*stride,(i+1)*stride+1);
      assert.equal(seam[0],a);
      assert.equal(seam.at(-1),b);
      if(a>b)seam.reverse();
      const key=Math.min(a,b)*n+Math.max(a,b);
      if(roads.has(key))assert.deepEqual(seam,roads.get(key));
      else roads.set(key,seam);
    }
    for(const id of grid[m.lip/2].slice(0,-1))lanes.add(id);
    for(let j=0;j<steps*8;j++){
      const t=j/8;
      const first=Sheets.state(steps,t),again=Sheets.state(steps,t+steps);
      assert.equal(first.distance,again.distance);
      assert.equal(first.rubbing,false);
      assert.equal(again.rubbing,true);
      assert.deepEqual(first,Sheets.state(steps,t+2*steps));
      const [u,r]=pencil(t,.5);
      assert.equal(u,t+.5);
      assert.equal(r,.5);
      for(let k=0;k<=8;k++){
        const q=k/8,p=place(f,...pencil(t,q));
        assert.ok(near(p,place(f,...pencil(t+steps,q))));
        if(q===.5){
          const column=(t+.5)*stride%(steps*stride);
          assert.ok(near(p,points[grid[m.lip/2][column]]));
        }
      }
    }
  }
  assert.equal(seen.size,4*e);
  assert.equal(roads.size,e);
  assert.equal(lanes.size,2*e*stride);
  for(const seam of roads.values())for(const id of seam)assert.ok(!lanes.has(id));
  console.log(n,'points',map.faces.map(f=>f.length).join(' + '),'steps, χ =',chi);
}

for(const period of [6,20,10]){
  assert.deepEqual(Sheets.state(period,60),{distance:0,rubbing:period===20});
  for(let i=0;i<120*8;i++){
    const t=i/8;
    assert.deepEqual(Sheets.state(period,t),Sheets.state(period,t+120));
  }
}
console.log('All four drawings return with their ink at 120 moves.');
