// Run with node figures/ant-sky/freehand/check.cjs from the checkout.
'use strict';
const assert=require('node:assert/strict');
const bottle=require('./bottle.js');
const paper=require('../../../site/freehand/field.js');
const link=require('../../../site/freehand/sky-link.js');
const sheets=require('../../../site/sheets.js');
const print=require('./print.js');
const base='https://protonk.github.io/swirl/',sky=base+'sky/',draw=base+'freehand/';
const glider='#1/13.500/5.3.400,3.5.600/6,1',guest='#1/13.500.13.8//6,1';
const alike=glider.replace('3.5.600','5.3.600');
const field=hash=>paper.unpack(hash).field;
const film=hash=>bottle.record(field(hash));
for(const hash of [glider,alike,guest,'#1/13.500,13.200.8.13,13.700,107.800/5.3.400,3.5.600/8,1']){
  const canonical=link.fromPaper(draw+'?motion=on#old',hash);
  assert.equal(canonical,sky+'?freehand='+hash);
  const echoes=base+'wells/?freehand='+hash;
  assert.equal(link.wells(draw,hash),echoes);
  assert.equal(link.wells(canonical,link.read(canonical)),echoes);
  assert.equal(link.paper(echoes,link.read(echoes)),draw+hash);
  const facing=link.sky(canonical,hash,'inward');
  assert.equal(facing,sky+'?view=inward&freehand='+hash);
  for(const value of [canonical,facing,sky+'?'+draw+hash,sky+'?freehand='+hash.slice(1),
    sky+'?freehand='+draw+hash,sky+'?freehand='+encodeURIComponent(draw+hash),
    sky+'?ant=0&freehand='+encodeURIComponent(hash)]){
    assert.equal(link.read(value),hash);
    assert.equal(link.paper(value,link.read(value)),draw+hash);
    assert.equal(paper.pack(...Object.values(paper.unpack(link.read(value)))),hash);
  }
}
assert.equal(link.wells(sky+'?ant=256'),base+'wells/');
const file='file:///home/swirl/site/freehand/index.html';
const offline=link.fromPaper(file,guest);
assert.equal(link.wells(offline,guest),link.wells(file,guest));
assert.equal(link.paper(link.wells(file,guest),guest),file+guest);
assert.equal(link.read(sky+'?ant=0&motion=on#apology'),null);
assert.equal(link.read(sky+'#apology'),null);
assert.throws(()=>field(link.read(sky+'?freehand=#1/13.500.13.2//6,1')));
assert.throws(()=>field(link.read(sky+'?freehand=#1/'+ '1'.repeat(65536)+'.0//6,1')));
console.log('Raw and encoded handoffs, controls and bad papers passed.');

// Independently label the corners from Four. The two copies of each shared
// edge must literally meet, including when both are copies of the same face.
const faces=sheets.model(4,1).map.faces.map(face=>face.map(([a])=>a));
assert.deepEqual(bottle.walks,faces);
const key=t=>[t.x,t.y].join();
for(let peg=0;peg<6;peg++){
  const tiles=bottle.unfold(8,peg),at=new Map(tiles.map(t=>[key(t),t]));
  assert.equal(at.size,217);
  const labels=new Map();
  for(const t of tiles){
    for(let i=0;i<6;i++){
      const angle=Math.PI*((t.zero+t.sign*i)/3-2/3);
      const x=t.x+Math.round(2*Math.cos(angle)),y=t.y+Math.round(2*Math.sin(angle)/Math.sqrt(3));
      const here=[x,y].join(),station=faces[t.face][(i+t.face*peg)%6];
      if(labels.has(here))assert.equal(labels.get(here),station);
      labels.set(here,station);
      const q=bottle.cross(t,i,peg);
      if(at.has(key(q)))assert.deepEqual(q,at.get(key(q)));
    }
  }
}
console.log('Four closes on every seam in eight rings at all six settings.');

const a=film(glider),b=film(alike),still=film(guest),same=film('#1/13.1/5.3.6,3.5.7/4,0.5');
const words=source=>Array.from({length:5},(_,i)=>source.frame((i+1)*source.stride).word);
assert.deepEqual(words(a),[8n,8n,13n,13n,13n]);
assert.deepEqual(words(b),[8n,8n,13n,13n,68n]);
assert.deepEqual([a.frame(0).peg,a.frame(512).peg,b.frame(512).peg],[1,2,0]);
const book=print.expose(a,print.geometry(320,240,'all'),'all',false);
for(let k=0;k<2048;k++){
  const row=a.look(k);
  assert.deepEqual(book.rows[k],row);
  assert.deepEqual(same.look(k),row);
  if(k<512)assert.deepEqual(row,b.look(k));
  assert.equal(still.frame(k).calls,0);
  assert.equal(still.frame(k).positions.length,217);
  assert.equal(row.reduce((x,y)=>x+y,0),254);
}
assert.deepEqual([a.look(512)[16],b.look(512)[16]],[4,0]);
// Hold both lamps and the ant still while changing only the oldest table.
const later=film(glider.replace('13.500','21.500'));
assert.notDeepEqual(later.look(0),a.look(0));
const big=film('#1//'+Array(320).fill('5.3.500').join(',')+'/6,1');
assert.equal(big.rings,0);
assert.equal(Math.max(...big.look(0)),320);
console.log('2,048 eyes, glider and overturned slip, seated guest, changed join and crowded paper passed.');

// Every individual copy must appear in exactly one camera. Independently
// measure its angle from the ant's next displacement, including at corners.
const views=['ahead','inward','behind','outward'];
const origin=bottle.unfold(0)[0];
for(const source of [a,b,still]){
  const at=k=>bottle.point(origin,k/source.stride+.5,1/8);
  for(let k=0;k<2048;k++){
    const [x,y]=at(k),[nx,ny]=at(k+1),angle=Math.atan2(ny-y,nx-x);
    const lights=source.frame(k).positions;
    const seen=new Uint8Array(lights.length);
    for(const [i,view] of views.entries()){
      source.look(k,(s,id,t)=>{
        assert.equal(++seen[id-1],1);
        const [u,v]=lights[id-1];
        const delta=Math.atan2(v-y,u-x)-angle-i*Math.PI/2;
        assert.ok(Math.cos(delta)>=Math.SQRT1_2-1e-12);
        assert.ok(Math.abs(s+t-32*(1+Math.tan(delta)))<1e-10);
      },view);
    }
    assert.ok(seen.every(n=>n===1));
  }
}
console.log('Four disjoint views cover every copy at every reading of the three openings.');

// The direct sight of the guest passes from ahead through the inside
// window and out behind. At 832 the ant turns onto the next side.
function direct(k){
  let sight;
  for(const view of views)still.look(k,(s,id,t)=>{
    if(id===1)sight=[view,s,t];
  },view);
  return sight;
}
assert.deepEqual([730,731,768,805,806,831,832].map(k=>direct(k).slice(0,2)),
  [['ahead',63],['inward',0],['inward',32],['inward',63],['behind',0],['behind',13],['inward',31]]);
assert.equal(direct(768)[2],0);

// Put four exact boundary rays through the camera, including a tie on
// either side of forward. Increasing angle wins each tie.
const cut=film(guest);
const [cx,cy]=bottle.point(origin,.5,1/8);
cut.frame(0).positions=[[1,-1],[1,1],[-1,1],[-1,-1]].map(([x,y])=>[cx+x,cy+y]);
for(const [i,view] of views.entries()){
  const hits=[];
  cut.look(0,(...hit)=>hits.push(hit),view);
  assert.deepEqual(hits,[[0,i+1,0]]);
}

// The sum of the integer pixels in each detector equals the exact
// count the reader gets, even across uneven pixel cuts and film wrap.
for(const [w,h,view,group] of [[257,420,'all',false],[853,480,'inward',false],
    [1170,2532,'ahead',false],[512,512,'behind',true],[390,844,'outward',true]]){
  const g=print.geometry(w,h,view),{rows,ink}=print.expose(a,g,view,group);
  for(let k=0;k<2048;k++){
    for(let s=0;s<g.marks;s++){
      let mass=0;
      for(let i=g.x[s];i<g.x[s+1];i++)mass+=ink[k*w+i];
      assert.equal(mass,rows[k][s]);
      const picked=g.pick(g.y[k],{x:(g.x[s]+.5)/w,y:1});
      assert.equal(picked.k,k);
      assert.equal(picked.s,s);
    }
  }
}
const full=print.expose(big,print.geometry(256,256,'all'),'all',false);
assert.equal(Math.max(...full.ink.subarray(0,256)),320);

// A single fast light skips 511 pixels at each step. Nothing can be
// deposited between consecutive sightings, even at the replay seam.
const jump={look(k,report){
  report(k%2?63:0,1,k%2 ? .99 : 0);
}};
const {ink}=print.expose(jump,print.geometry(512,320,'inward'),'inward',false);
for(let i=0;i<ink.length;i++)assert.equal(ink[i],Number(i%1024===0||i%1024===1023));
console.log('Guest transit, shared edges, ink per mark, 320 coincident lights and empty gaps passed.');
