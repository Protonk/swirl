'use strict';
const assert=require('node:assert/strict');
const Roads=require('../five-returns/roads.js');
const Corners=require('./corners.js');
const table=Roads.nine(false);
const rings=Roads.nineRings();
assert.deepEqual(rings,table.order);
const pair=[2n,5n];
const reversed=[5n,2n];
let flags=0;
for(let a=0;a<9;a++)for(let b=0;b<9;b++)if(a!==b)for(const sense of [-1,1]){
  const slots=Corners.slots(rings[a],b);
  // The slot belongs to the actual face on the indicated side.
  const c=slots[sense===1?1:0];
  const face=table.faces.find(f=>f.some(([i,j])=>i===a&&j===b||i===b&&j===a)
    &&f.some(([i])=>i===c));
  assert.ok(face);
  const arrival=Corners.cross(rings,a,b,pair);
  assert.deepEqual(Corners.cross(rings,b,a,arrival),pair);
  flags++;
}
assert.equal(flags,144);
function expected(route){
  let sign=1;
  for(let i=1;i<route.length;i++)sign*=table.transport[route[i-1]][route[i]];
  return sign===1?pair:reversed;
}
const triples=[];
for(let a=0;a<9;a++)for(let b=a+1;b<9;b++)for(let c=b+1;c<9;c++)
  triples.push([a,b,c,a]);
for(const route of triples)assert.deepEqual(Corners.carry(rings,route,pair),expected(route));
assert.deepEqual(Corners.opposite(rings,0,1),[0,1,4,0]);
for(const route of [[0,1,4,0],[0,1,5,0],[0,1,7,0]]){
  console.log(route.join(''),Corners.carry(rings,route,pair),Corners.carry(rings,route,pair,1));
}
assert.deepEqual(Corners.carry(rings,[0,1,4,0],pair),reversed);
assert.deepEqual(Corners.carry(rings,[0,1,4,0],pair,1),pair);
for(let mask=0;mask<512;mask++){
  const reflected=rings.map((ring,i)=>mask&(1<<i)?ring.slice().reverse():ring.slice());
  const rotated=reflected.map((ring,i)=>{
    const offset=(mask+i)%ring.length;
    return ring.slice(offset).concat(ring.slice(0,offset));
  });
  // Apply a cyclic relabelling as well.
  const rename=i=>(i+mask)%9;
  const relabelled=[];
  rotated.forEach((ring,i)=>{relabelled[rename(i)]=ring.map(rename)});
  for(const route of triples){
    const renamed=route.map(rename);
    assert.deepEqual(Corners.carry(relabelled,renamed,pair),expected(route));
    for(const via of route.slice(0,-1))
      assert.deepEqual(Corners.carry(relabelled,renamed,pair,rename(via)),Corners.carry(rings,route,pair,via));
  }
}
assert.deepEqual(Corners.carry(rings,[0,1,4,0], [2,5]),[5,2]);
console.log('144 flags, 84 triangles, 512 frame changes with rotations and relabellings passed.');

// Both arcs have matching ends and four adjacent transfers preserve
// ordering, independently of which direction is chosen.
for(const ring of rings)for(const from of ring)for(const to of ring){
  if(from===to)continue;
  for(const direction of [-1,1]){
    const path=Corners.arc(ring,from,to,direction);
    assert.equal(path[0],from);
    assert.equal(path.at(-1),to);
    const source=Corners.slots(ring,from).indexOf(path[1]);
    const target=Corners.slots(ring,to).indexOf(path.at(-2));
    assert.equal(Corners.turn(ring,from,to,pair)[target],pair[source]);
    if(path.length===5){
      let entries=pair;
      for(let i=1;i<path.length;i++)
        entries=Corners.turn(ring,path[i-1],path[i],entries);
      assert.deepEqual(entries,pair);
    }
  }
}

// An investigator control using the signed table, not the incidence apparatus.
let departures=0;
for(let home=0;home<9;home++)for(let first=0;first<9;first++)if(home!==first)
  for(const initial of [-1,1]){
    let a=home,b=first,s=initial,crossings=1,sign=table.transport[a][b];
    while(b!==home){
      const ring=rings[b],i=ring.indexOf(a);
      const c=ring[(i+2*s+ring.length)%ring.length];
      sign*=table.transport[b][c];
      s*=table.transport[b][c];
      a=b;b=c;crossings++;
      assert.ok(crossings<=144);
    }
    assert.equal(crossings,8);
    assert.equal(sign,1);
    departures++;
  }
assert.equal(departures,144);
console.log('Both four-transfer paths preserve ordering; all 144 two-place departures return in eight crossings with product +1.');
