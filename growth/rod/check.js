/* python3 -m growth.check supplies the independent arithmetic. */
"use strict";
const fs=require("node:fs"), assert=require("node:assert/strict"), path=require("node:path");
const {gunzipSync}=require("node:zlib");
const I=require("./ink.js");

const {rules,marks,films,rows}=JSON.parse(fs.readFileSync(0,"utf8"));
assert.deepEqual([...I.rules],rules);
for (let i=0;i<marks.length;i++) assert.equal(I.opening(i,0),marks[i]);
for (const {k,d,live,frames} of films) {
  const layers=I.compare(k,d,live);
  for(const layer of Object.keys(frames)) {
    const actual=layers[layer].map(f=>[...f].sort((a,b)=>a-b));
    assert.deepEqual(actual,frames[layer]);
  }
}
for (let d=0;d<rows.length;d++) {
  const {log}=I.run(77,d,true,null,true,I.last+1);
  assert.deepEqual(log.map(r=>[r.a,r.aOut,r.ink,r.b,r.read,r.met]),rows[d]);
}
const basic=I.run(77,16,true,null,false,I.last+1);
for (const [site,bits,first] of [[I.other,4,145],[I.A,8,221]]) {
  const shot=I.run(77,16,true,{site,bits},false,I.last+1);
  assert.equal(shot.frames.findIndex((f,t)=>I.xor(f,basic.frames[t]).length),first);
  assert.equal(shot.log[147].read,site===I.other);
  assert.equal(shot.log[147].met,site===I.A);
}

// No eval. The generated file is a comment and one JSON constant.
const raw=fs.readFileSync(path.join(__dirname,"recordings.js"),"utf8");
const cameras=JSON.parse(raw.split("const Recordings = ")[1].trim().slice(0,-1));
assert.equal(cameras.length,2);
for(const [j,c] of cameras.entries()) {
  const [n,w,h,late]=j?[16,368,416,61]:[27,128,360,98];
  assert.deepEqual([c.frames.length,c.width,c.height],[n,w,h]);
  assert.equal(c.frames[n-1].i,late);
  let previous=-1;
  for(const f of c.frames) {
    assert(f.tag>previous && f.exp>0);
    previous=f.tag;
    assert.equal(gunzipSync(Buffer.from(f.bytes,"base64")).length,w*h*5/4);
  }
}
