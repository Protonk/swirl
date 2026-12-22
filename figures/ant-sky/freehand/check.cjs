// Run with node figures/ant-sky/freehand/check.cjs from the checkout.
'use strict';
const assert=require('node:assert/strict');
const bottle=require('./bottle.js');
const paper=require('../../../site/freehand/field.js');
const link=require('../../../site/freehand/sky-link.js');
const sheets=require('../../../site/sheets.js');
const print=require('./print.js');
const scale=require('../../../site/freehand/ruler.js');
const eye=require('../road.js');
const base='https://protonk.github.io/swirl/',sky=base+'sky/',draw=base+'freehand/';
const glider='#1/13.500/5.3.400,3.5.600/6,1',guest='#1/13.500.13.8//6,1';
const alike=glider.replace('3.5.600','5.3.600');
const field=hash=>paper.unpack(hash).field;
const film=(hash,alignment='oldest')=>bottle.record(field(hash),{alignment});
for(const hash of [glider,alike,guest,'#1/13.500,13.200.8.13,13.700,107.800/5.3.400,3.5.600/8,1']){
  const canonical=link.fromPaper(draw+'?motion=on#old',hash);
  assert.equal(canonical,sky+'?align=fixed&freehand='+hash);
  assert.equal(link.alignment(canonical),'fixed');
  assert.equal(link.alignment(sky+'?freehand='+hash),'oldest');
  assert.equal(link.fromPaper(draw,hash,'oldest'),sky+'?align=oldest&freehand='+hash);
  const echoes=base+'wells/?freehand='+hash;
  assert.equal(link.wells(draw,hash),echoes);
  assert.equal(link.wells(canonical,link.read(canonical)),echoes);
  assert.equal(link.paper(echoes,link.read(echoes)),draw+hash);
  assert.equal(link.sky(canonical,hash,'behind',{alignment:'meeting'}),sky+'?align=meeting&freehand='+hash);
  const facing=link.sky(canonical,hash,'inward');
  assert.equal(facing,sky+'?view=inward&align=fixed&freehand='+hash);
  for(const value of [canonical,facing,sky+'?align=meeting&freehand='+hash,sky+'?'+draw+hash,sky+'?freehand='+hash.slice(1),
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

// Same stationary lamps and two empty tables that no caller reaches.
// The first meeting at 17 can hand over one note; reverse the queue and
// the same call occurs after the observer has passed the table.
const opening='#1/21.100,34.200,17.300,13.400/8.9.500,5.8.600/7,1';
const swapped=opening.replace('21.100,34.200','34.200,21.100');
const reverse=opening.replace('8.9.500,5.8.600','5.8.600,8.9.500');
function ended(hash){
  let f=field(hash),visits=[];
  while(f.queue.length){const next=paper.call(f);visits.push(next.seat?.n);f=next.field}
  return {f,visits};
}
assert.deepEqual(ended(opening).visits,[17n,13n]);
assert.deepEqual(ended(reverse).visits,[13n,17n]);
assert.deepEqual(ended(opening).f,ended(reverse).f);

const neutral=film(opening,'fixed'),idle=film(swapped,'fixed'),missedNeutral=film(reverse,'fixed');
const meeting=film(opening,'meeting'),idleMeeting=film(swapped,'meeting'),missed=film(reverse,'meeting');
const prior=film(opening,'oldest'),priorSwap=film(swapped,'oldest');
assert.deepEqual([prior.frame(0).peg,priorSwap.frame(0).peg],[2,3]);
assert.notDeepEqual(prior.look(0),priorSwap.look(0));
function reports(source,k,view='all'){
  const reports=[],row=source.look(k,(...sight)=>reports.push(sight),view);
  return {row,reports};
}
let shiftWitness;
for(let k=0;k<2048;k++){
  const now=reports(neutral,k),observed=reports(meeting,k);
  for(const view of ['all',...views])
    assert.deepEqual(reports(neutral,k,view),reports(idle,k,view));
  assert.deepEqual(observed,reports(idleMeeting,k));
  assert.deepEqual(meeting.frame(k).positions,neutral.frame(k).positions);
  assert.equal(meeting.frame(k).peg,0);
  assert.ok(!('word' in meeting.frame(k))&&!('calls' in meeting.frame(k))&&!('still' in meeting.frame(k)));
  assert.equal(missed.frame(k).note,false);
  assert.deepEqual(missed.frame(k).positions,missedNeutral.frame(k).positions);
  assert.deepEqual(reports(missed,k),reports(missedNeutral,k));
  assert.equal(observed.row.reduce((a,b)=>a+b,0),now.row.reduce((a,b)=>a+b,0));
  if(k<128){
    assert.equal(meeting.frame(k).note,false);
    assert.deepEqual(observed,now);
  }else{
    assert.equal(meeting.frame(k).note,true);
    const [x,y]=atEye(k),positions=meeting.frame(k).positions;
    for(const [s,id,offset] of observed.reports){
      const [u,v]=positions[id-1],dx=u-x,dy=v-y,r=Math.abs(dx)+Math.abs(dy);
      const side=dx<0?2*r-dy:dy<0?4*r+dy:dy;
      const q=64*side/r,whole=Math.floor(q);
      assert.equal(s,whole%256);assert.equal(offset,q-whole);
    }
  }
  if(k>=256){
    assert.deepEqual(neutral.frame(k).positions,missedNeutral.frame(k).positions);
    if(!shiftWitness){
      const other=missed.look(k);
      const mark=observed.row.findIndex((n,m)=>n!==other[m]);
      if(mark>=0)shiftWitness=[k,mark,observed.row[mark],other[mark]];
    }
  }
}
function atEye(k){return bottle.point(origin,k/128+.5,1/8)}
assert.deepEqual(shiftWitness,[256,0,4,3]);
for(const observation of [meeting,missed])
  assert.equal(observation.look(256).reduce((a,b)=>a+b,0),254);
assert.throws(()=>meeting.look(256,null,'inward'),/whole compass/);
console.log('Idle permutations preserve fixed and meeting reports; first contact distinction',shiftWitness);

// For this second pair every table is below both opening sums. Lean's
// below_same_words applies for every prefix. Test the finite optics too.
const low='#1/3.100,5.200/5.3.500,5.3.600/6,1';
const otherLow=low.replace('3.100,5.200','5.200,3.100');
for(const alignment of ['fixed','meeting','oldest']){
  const one=film(low,alignment),two=film(otherLow,alignment);
  let different=0;
  for(let k=0;k<2048;k++){
    const row=one.look(k),other=two.look(k);
    if(row.some((n,j)=>n!==other[j]))different++;
    if(alignment==='meeting')assert.ok(!one.frame(k).note&&!two.frame(k).note);
  }
  assert.equal(different,alignment==='oldest'?2048:0);
}

// An unseated same word is no contact, and a rounded half-address cannot
// counterfeit the exact integer midpoint.
const unseated=film(opening.replace(',17.300',''),'meeting');
assert.equal(paper.call(field(opening.replace(',17.300',''))).word,17n);
assert.equal(unseated.frame(128).note,false);
const i=49,[lo,hi]=scale.fib(i),n=(lo+hi)/2n+1n;
assert.equal(scale.rank(n),49.5);
assert.equal(scale.interval(n),49);
const near=film('#1/'+n+'.500/'+(n-1n)+'.1.500/49,1','meeting');
assert.equal(near.frame(128).note,false);
assert.ok(!('word' in near.frame(128))&&!('calls' in near.frame(128))&&!('still' in near.frame(128)));

// Creating a local exposure acquires nothing. Replaying through a cut
// calls the source only for its prefix, and can continue without rereading.
let worldCalls=0;
const actualCall=paper.call;
paper.call=field=>{worldCalls++;return actualCall(field)};
try{
  const lazy=film(opening,'meeting');
  assert.equal(worldCalls,0);
  lazy.look(127);assert.equal(worldCalls,0);
  lazy.look(128);assert.equal(worldCalls,1);
  lazy.look(256);assert.equal(worldCalls,2);
  lazy.look(0);assert.equal(worldCalls,2);
}finally{paper.call=actualCall}
const calls=[],local={look(k,report,view){calls.push(k);return meeting.look(k,report,view)}};
const localGrid=print.geometry(390,844,'all'),prefix=print.begin(local,localGrid,'all',false);
assert.equal(prefix.rows.length,0);
prefix.through(127);
assert.deepEqual(calls,Array.from({length:128},(_,k)=>k));
prefix.through(256);
assert.deepEqual(calls,Array.from({length:257},(_,k)=>k));
for(let k=0;k<prefix.rows.length;k++){
  assert.deepEqual(prefix.rows[k],meeting.look(k));
  assert.equal(prefix.ink.subarray(k*390,(k+1)*390).reduce((a,b)=>a+b,0),prefix.rows[k].reduce((a,b)=>a+b,0));
}
assert.ok(prefix.ink.subarray(257*390).every(n=>n===0));
for(const [w,group] of [[257,false],[853,true]]){
  const g=print.geometry(w,800,'all'),exposure=print.begin(meeting,g,'all',group);
  exposure.through(256);
  for(const k of [127,128,256]){
    const exact=new Uint16Array(w);
    meeting.look(k,(s,id,offset)=>{
      exact[g.x[s]+Math.floor((group?.5:offset)*(g.x[s+1]-g.x[s]))]++;
    },'all');
    assert.deepEqual(exposure.ink.subarray(k*w,(k+1)*w),exact);
    for(let m=0;m<256;m++)
      assert.equal(exact.subarray(g.x[m],g.x[m+1]).reduce((a,b)=>a+b,0),exposure.rows[k][m]);
  }
}
console.log('Exact local contact, rounded false contact and acquired ink prefix checked.');
