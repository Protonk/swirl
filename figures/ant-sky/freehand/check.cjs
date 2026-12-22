// Run with node figures/ant-sky/freehand/check.cjs from the checkout.
'use strict';
const assert=require('node:assert/strict');
const bottle=require('./bottle.js');
const paper=require('../../../site/freehand/field.js');
const link=require('../../../site/freehand/sky-link.js');
const sheets=require('../../../site/sheets.js');
const threads=require('../threads.js');
const base='https://protonk.github.io/swirl/',sky=base+'sky/',draw=base+'freehand/';
const glider='#1/13.500/5.3.400,3.5.600/6,1',guest='#1/13.500.13.8//6,1';
const alike=glider.replace('3.5.600','5.3.600');
const field=hash=>paper.unpack(hash).field;
const film=hash=>bottle.record(field(hash));
for(const hash of [glider,alike,guest,'#1/13.500,13.200.8.13,13.700,107.800/5.3.400,3.5.600/8,1']){
  const canonical=link.fromPaper(draw+'?motion=on#old',hash);
  assert.equal(canonical,sky+'?freehand='+hash);
  for(const value of [canonical,sky+'?'+draw+hash,sky+'?freehand='+hash.slice(1),
    sky+'?freehand='+draw+hash,sky+'?freehand='+encodeURIComponent(draw+hash),
    sky+'?ant=0&freehand='+encodeURIComponent(hash)]){
    assert.equal(link.read(value),hash);
    assert.equal(link.paper(value,link.read(value)),draw+hash);
    assert.equal(paper.pack(...Object.values(paper.unpack(link.read(value)))),hash);
  }
}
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
const book={source:a};
threads.expose(book,threads.geometry(320,240),false);
for(let k=0;k<2048;k++){
  const row=a.look(k);
  assert.deepEqual(book.rows[k],row);
  assert.deepEqual(same.look(k),row);
  if(k<512)assert.deepEqual(row,b.look(k));
  assert.equal(still.frame(k).calls,0);
  assert.equal(still.frame(k).positions.length,217);
  assert.equal(row.reduce((x,y)=>x+y,0),254);
  assert.equal(a.connects(k,(k+1)%2048),(k+1)%128!==0);
}
assert.deepEqual([a.look(512)[16],b.look(512)[16]],[4,0]);
// Hold both lamps and the ant still while changing only the oldest table.
const later=film(glider.replace('13.500','21.500'));
assert.notDeepEqual(later.look(0),a.look(0));
const big=film('#1//'+Array(320).fill('5.3.500').join(',')+'/6,1');
assert.equal(big.rings,0);
assert.equal(Math.max(...big.look(0)),320);
console.log('2,048 eyes, glider and overturned slip, seated guest, changed join and crowded paper passed.');
