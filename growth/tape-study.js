// node growth/tape-study.js [output-directory]
"use strict";
const {pair}=require("./tapes.js");
const fs=require("node:fs"),path=require("node:path"),assert=require("node:assert/strict");

// Clock the same detector in a second opening, along its winding axis.
// Only compare histories with enough follow-up for all three schedules.
function controls() {
  const rows=[["warm","rule","axis","side","limit","knocks","word","junctions"]];
  for(const warm of [80,90]) for(const p of pair(warm)) {
    while(p.room.time<8192) p.step();
    const axis=warm===80?0:1;
    for(const side of [-1,1]) {
      const limit=warm===90?32:side>0?650:230;
      const schedules=[[7,8,22],[8,26],[86,156]];
      const counts=schedules.map(()=>new Map());
      for(const row of p.rows) {
        const x=row.xyz[axis];
        if((side>0?x:-1-x)<limit || row.first>8192-156) continue;
        const hits=new Set(row.visits.map(v=>Math.floor(v/p.radix)-row.first));
        schedules.forEach((times,j)=>{
          const word=times.map(t=>+hits.has(t)).join("");
          counts[j].set(word,(counts[j].get(word)||0)+1);
        });
      }
      schedules.forEach((times,j)=>{
        for(const [word,n] of [...counts[j]].sort())
          rows.push([warm,p.room.rule,"xy"[axis],side,limit,times.join("/"),word,n]);
      });
    }
  }
  return rows;
}

function study(folder) {
  const totals=[],hist=[["warm","rule","elapsed","length","completed"]];
  for(const warm of [80,0,89,90,91]) {
    const posts=pair(warm,false),end=warm===80?65536:4096;
    const keys=Object.keys(posts[0].summary());
    if(!totals.length) totals.push(["warm","rule",...keys]);
    for(let t=0;t<=end;t++) {
      if(t) for(const p of posts) p.step();
      if(t>8 && (t&(t-1))!==0) continue;
      // Match physical junctions across posts, never internal sheet ids.
      const first=new Map(posts[0].rows.map(r=>[r.key,r.first]));
      assert.equal(first.size,posts[1].rows.length);
      for(const r of posts[1].rows) assert.equal(first.get(r.key),r.first);
      for(const p of posts) {
        const s=p.summary();
        totals.push([warm,p.room.rule,...keys.map(k=>s[k])]);
        if(t===end || (warm===80 && t===4096))
          for(const [k,n] of [...p.closed].sort((a,b)=>a[0]-b[0]))
            hist.push([warm,p.room.rule,t,k,n]);
        if(t===end) console.log(warm,p.room.rule,JSON.stringify(s));
      }
    }
  }
  fs.mkdirSync(folder,{recursive:true});
  for(const [name,data] of [["census",totals],["completed",hist],["controls",controls()]])
    fs.writeFileSync(path.join(folder,name+".csv"),data.map(r=>r.join(",")+"\n").join(""));
}
if(require.main===module) study(process.argv[2]||path.join(__dirname,"tape-data"));
