"use strict";
// The same engine as index.html. Expose it to the optional cross-check.
const assert=require("node:assert/strict");
const {World,Visits,ports,testLap,threePoints,windingTrial}=require("./post.js");
const {Room,release}=require("./room.js");
const {measure}=require("./room-study.js");
const {Recorder}=require("./tapes.js");
const Exposures=require("./exposures.js");
const Reunion=require("./reunion.js");
const {createHash}=require("node:crypto");
const [n,seed,ticks,stride,mode,sigma]=process.argv.slice(2);
// These observer studies have their own seeds. Repeat them once per sign.
const observers=+n===4 && mode==="mixed" && +seed===25;
if(observers) {
  const {wind,rows}=windingTrial();
  assert.deepEqual(wind,[0,0,-1]);
  assert.deepEqual(rows[64],{t:64,circuits:21512,wound:0,height:-4,i:1414,report:1});
  checkLaunch(+sigma);
}
function checkLaunch(sign) {
  const world=new World(16,25,"mixed",sign), census=new Visits(world);
  const seen=new Set(), tag=world.letters[world.home];
  let slot=world.home, exchange=null, returns=0;
  assert.equal(tag,9980);
  for(let t=0;t<=4096;t++) {
    assert.equal(world.letters[slot],tag);
    if(slot<ports*world.size) {
      const site=Math.floor(slot/ports);
      seen.add(site);
      if(exchange===null) {
        const arrivals=world.letters.subarray(site*ports,(site+1)*ports).filter(Boolean);
        if(arrivals.length===2) exchange=[t,...arrivals];
      }
    }
    if(t && slot===world.home) returns++;
    if(t===64) assert.equal(seen.size,sign===1?4:23);
    if(t===2822 && sign===1) {
      assert.deepEqual(exchange,[2817,9980,9884]);
      assert.equal(returns,705);
    }
    if(t===4096) break;
    census.advance(world);
    slot=world.exits[slot];world.step();
  }
  assert.equal(seen.size,sign===1?232:1624);
  assert.equal(census.fifth(tag,4096),sign===1?2822:6);
  if(sign===1) {
    assert.equal(census.fifth(tag,2048),0);
    assert.deepEqual([64,2048,4096].map(t=>census.totals[t]),[9976,22768,23947]);
    assert.equal(census.example(64,true,tag),9983);
    assert.equal(world.digest(),"dc8cb179");
  }
}
const p=new World(+n,+seed,mode,+sigma);
const visits=new Visits(p);
const tags=p.letters.slice(), routes=p.exits.slice();
const rows=[];
for(let t=0;t<=ticks;t++){
  if(t) {visits.advance(p);p.step();}
  if(t%stride && t!==+ticks) continue;
  const {count,longest}=p.inspect(), digest=p.digest();
  for(const {w,peak,ssd} of p.scales()) {
    rows.push([t,digest,p.length,count,longest,w,peak,ssd].map(String));
  }
}
// Leave out unused capacity and keep the forward state before the rewind.
const state={exits:Array.from(p.exits.subarray(0,p.length)),
             tags:Array.from(p.letters.subarray(0,p.length))};
const {start,longest}=p.inspect();
const lap=testLap(p,p.order.subarray(start,start+longest),16);
for(let t=0;t<ticks;t++) {
  p.step(true);
  assert.equal(visits.totals[p.tick],visits.first.filter(v=>v && v<=p.tick).length);
}
assert.deepEqual(p.letters,tags);
assert.deepEqual(p.exits,routes);
const stamps=observers && threePoints(+sigma).map(({t,home,bit,slot})=>[t, home, bit, slot]);
const rooms=[];
let strips=[];
const exposures={};
if(observers) {
  const map=release(4,4,80,+sigma);
  for(const rule of ["local","held","shared"]) {
    const room=new Room(map,rule);
    const tape=new Recorder(room);
    for(let i=0;i<96;i++) tape.step();
    const addresses=Array.from(room.slot.slice(1),(i,j)=>
      [...room.offsets[room.sheet[j+1]].map(x=>x/map.n),i]);
    const reports=tape.rows.map(row=>[row.xyz, tape.flashes(row).map(e=>[e.t,...e.tags])]);
    rooms.push([measure(room).slice(0,7),addresses,tape.summary(),reports]);
    if(rule!=="shared" && +sigma===1) {
      while(room.time<8192) tape.step();
      if(rule==="local") strips=tape.rows.filter(({xyz:[x]})=>(x>=650&&x<674)||(x>=-242&&x< -230))
        .map(row=>[row.xyz,tape.flashes(row).map(e=>[e.t,...e.tags])]);
      const samples=tape.rows.filter(({xyz:[x]})=>(x>=650&&x<658)||(x>=-234&&x< -230));
      const read=row=>Exposures.measure(new Set(tape.flashes(row).map(e=>e.t-row.first)),
                                         room.time-row.first+1);
      const group=samples.map(read), phases=[0,1,2,3];
      const scores=phases.map(d=>Exposures.census(group,d));
      const penny=Reunion.modes.map(m=>Reunion.penny(group,m,Reunion.gate).errors);
      if(rule==="local") {
        const sky=Reunion.observe(tape);
        exposures.sky=sky.map(r=>[r.xyz,r.good]);
        exposures.plates=[];
        for(const mode of [...Reunion.modes,"exchange"]) {
          const m=mode==="exchange"?"apart":mode;
          const {pairs}=Reunion.join(sky,m,mode==="exchange");
          for(const wait of [0,2,258,260,516]) {
            const list=pairs.filter(r=>r.wait<=wait);
            const full=(mode==="apart" || mode==="restamp") && wait===516;
            const settings=[[false,516,12],[true,516,12]];
            if(full) for(const dial of [516,517]) for(let b=5;b<=16;b++) {
              if(b!==12 || dial!==516) settings.push([false,dial,b]);
            }
            for(const [timed,dial,b] of settings) {
              const book=Reunion.calendar(m,dial,b,wait,timed);
              const {points,clear,repair}=Reunion.plate(list,book);
              const digest=createHash("sha256");
              for(const [key,{cell,index}] of book.send) {
                const [a,d]=Reunion.receive(cell,index);
                assert.equal(a*516+d,key);
                assert.equal(Boolean(Reunion.receive(cell)),cell.choices.length===1);
                digest.update([a,d,cell.x,cell.y,cell.sent].join(",")+"\n");
              }
              exposures.plates.push([mode,wait,dial,b,timed,list.length,
                [points.length,clear,book.unique,repair],digest.digest("hex")]);
            }
          }
        }
        const near=tape.rows.find(r=>String(r.xyz)==="-24,3,0");
        samples.push(near);
        group.push(read(near));
      }
      const trials=group.map((r,i)=>[samples[i].xyz,r.good,
        phases.map(f=>Exposures.watch(r,f,0))]);
      exposures[rule]={scores,trials,penny};
    }
  }
}
console.log(JSON.stringify({rows,state,lap,stamps,fifth:Array.from(visits.first),rooms,strips,exposures}));
