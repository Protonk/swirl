/* A passive recorder on the open post. An integer address on the cover
   owns one tape, shared by all 24 inputs. The stored history is sparse. */
"use strict";
const Tapes=(()=>{
  const lab=typeof module==="undefined"?RoomLab:require("./room.js");

  function increment(hist,length) {
    hist.set(length,(hist.get(length)||0)+1);
  }

  class Recorder {
    constructor(room,keep=true) {
      this.room=room;
      this.keep=keep;
      this.rows=[];
      this.byGate=new Map();
      this.closed=new Map();
      this.several=0;
      this.ones=0;
      this.radix=room.count+1;
      this.read();
    }
    read() {
      const {room}=this;
      const {slot,sheet,map,time}=room,limit=map.volume*map.ports;
      for(let tag=1;tag<slot.length;tag++) {
        const i=slot[tag];
        if(i>=limit) continue; // Private mid-edge waits have no junction.
        const gate=sheet[tag]*map.volume+Math.floor(i/map.ports);
        let row=this.byGate.get(gate);
        if(!row) {
          const xyz=room.point(tag).map(x=>x-map.n/2);
          row={xyz,key:lab.pack(xyz),first:time,last:-1,penult:-1,
               ones:0,many:false,closed:new Map(),visits:this.keep?[]:null};
          this.byGate.set(gate,row);
          this.rows.push(row);
        }
        if(row.visits) row.visits.push(time*this.radix+tag);
        if(time===row.last) {
          if(!row.many && row.penult>=0 && time>row.penult+1) this.several++;
          row.many=true;
          continue;
        }
        const gap=time-row.last-1;
        if(row.last>=0 && gap>0) {
          increment(row.closed,gap);
          increment(this.closed,gap);
        }
        row.penult=row.last;
        row.last=time;
        row.many=false;
        row.ones++;this.ones++;
      }
    }
    step() {
      this.room.step();
      this.read();
    }
    // Reconstitute occupied knocks with every public seal present at once.
    flashes(row) {
      if(!row.visits) throw Error("Replay with seals enabled");
      const reports=[];
      for(const v of row.visits) {
        const t=Math.floor(v/this.radix);
        if(!reports.length || reports[reports.length-1].t!==t) reports.push({t,tags:[]});
        reports[reports.length-1].tags.push(v%this.radix);
      }
      return reports;
    }
    summary() {
      let open=0,ages=0,longest=0,closed=0,zeros=0,max=0,possible=0;
      const t=this.room.time;
      for(const row of this.rows) {
        const age=t-row.last;
        if(age) open++;
        ages+=age;longest=Math.max(longest,age);
        possible+=t-row.first+1;
      }
      for(const [k,n] of this.closed) {
        closed+=n;zeros+=k*n;max=Math.max(max,k);
      }
      if(possible!==this.ones+ages+zeros) throw Error("Missing tape time");
      return {t,sites:this.rows.length,ones:this.ones,closed,open,zeros,ages,
              max,longest,several:this.several};
    }
  }
  function pair(warm=80,keep=true) {
    const map=lab.release(4,4,warm);
    return ["local","held"].map(rule=>new Recorder(new lab.Room(map,rule),keep));
  }
  return {Recorder,pair};
})();
if(typeof module!=="undefined") module.exports=Tapes;
