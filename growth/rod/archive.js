/* Rebuild the two public camera excerpts with Node, no packages.
   node archive.js path/to/V12.cine path/to/V711.cine
   The third, optional path is a local copy of arXiv:1310.4307v2. */
"use strict";
const fs = require("node:fs"), path = require("node:path");
const {createHash} = require("node:crypto"), assert = require("node:assert/strict");
const {gzipSync} = require("node:zlib");
const sha = buf => createHash("sha256").update(buf).digest("hex");
const save = (name,str) => fs.writeFileSync(path.join(__dirname,name),str);

function capture(file, expected, start, end, late) {
  const b=fs.readFileSync(file);
  assert.equal(sha(b), expected, file);
  const short=i=>b.readUInt16LE(i), word=i=>b.readUInt32LE(i);
  assert.equal(b.toString("ascii",0,2),"CI");
  const n=word(20), width=word(48), height=word(52), index=word(32);
  const size=width*height*5/4;
  assert.equal(word(60),256); // BI_PACKED
  assert.equal(word(64),size);
  const tags={};
  let off=word(28)+short(word(28)+142);
  while (off<index) {
    const length=word(off);
    assert(length>=8 && off+length<=index);
    tags[short(off+4)]=off+8;
    off+=length;
  }
  const frames = [];
  for (let i=0;i<n;i++) {
    if ((i<start || i>end) && i!==late) continue;
    const time=tags[1002]+i*8, address=Number(b.readBigUInt64LE(index+8*i));
    assert.equal(word(time+4),1485975670);
    assert.equal(word(time)&1,0); // IRIG synchronous
    const data=address+word(address);
    assert.equal(word(data-4),size);
    const raw=b.subarray(data,data+size);
    assert.equal(raw.length,size);
    frames.push({i,tag:word(time)-word(time)%4,exp:word(tags[1003]+4*i),
      bytes:gzipSync(raw).toString("base64")});
  }
  return {width,height,frames};
}

function archive(v12,v711) {
  const data = [
    capture(v12,"ce7270a92bc73f6d9a9d5ffa18664d22cedf8af19c6da246742fa41668a25848",25,50,98),
    capture(v711,"f30666d9423dc6b316df5b1804b7f1b5bded01e9659a5ef1ad3ee7ba01263e92",21,35,61)
  ];
  save("recordings.js",
    "// Excerpts, Marcelo M. F. Saba (2022), CC BY 4.0, doi:10.5281/zenodo.7244891. See DISCHARGE.md.\n"+
    "const Recordings = "+JSON.stringify(data,null,1)+";\n");
}

function mount(file) {
  const b=fs.readFileSync(file);
  const from=b.indexOf(Buffer.from([0xff,0xd8]),b.indexOf("193 0 obj"));
  const jpg=b.subarray(from,b.indexOf(Buffer.from([0xff,0xd9]),from)+2);
  assert.equal(sha(jpg),"73d461799d5f76b3b9c5a6f36e2ba3890d8542836fbd1408c17b08b68b606f52");
  save("local-plate.js",'window.localPlate="data:image/jpeg;base64,'+jpg.toString("base64")+'";\n');
}

if (require.main===module) {
  const [first,second,plate]=process.argv.slice(2);
  if (first==="--plate") mount(second);
  else { archive(first,second); if (plate) mount(plate); }
}
module.exports={archive,mount};
