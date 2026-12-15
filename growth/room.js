"use strict";
// A sparse cover of the existing post. A sheet stores no gate until that
// gate changes. Every copy begins with identical exits and only one copy
// gets mail. All coordinates below are exact integers in the tested range.
const RoomLab=(()=>{
  const Office=typeof module==="undefined"?PostOffice:require("./post.js");
  const stride=131072;
  const pack=([x,y,z])=>{
    if(Math.max(Math.abs(x),Math.abs(y),Math.abs(z))>=stride/2) throw RangeError("Coordinate exceeds key range");
    return x+stride*(y+stride*z);
  };
  function unpack(code) {
    const z=Math.round(code/(stride*stride));
    const y=Math.round((code-z*stride*stride)/stride);
    return [code-stride*(y+stride*z),y,z];
  }

  // Establish the release map just once. Re-cutting changes the placement
  // of the one physical copy of the mail, without rotating any exits.
  function release(n,seed,warm,sigma=1,cut=[0,0,0]) {
    if(![4,8,16].includes(n) || !Number.isInteger(warm) || warm<0 ||
       cut.length!==3 || !cut.every(x=>Number.isInteger(x) && x>=0 && x<n)) throw RangeError("Invalid release");
    const p=new Office.World(n,seed,"mixed",sigma);
    for(let t=0;t<warm;t++) p.step();
    const x=new Int16Array(p.length), y=x.slice(), z=x.slice();
    const start=new Uint32Array(6*p.size+1);
    for(let i=0;i<p.length;i++) {
      const cell=p.cells[i];
      x[i]=(cell%n+n-cut[0])%n;
      y[i]=(Math.floor(cell/n)%n+n-cut[1])%n;
      z[i]=(Math.floor(cell/(n*n))+n-cut[2])%n;
      if(p.letters[i]) start[p.letters[i]]=i;
    }
    // An exchanged exit still leaves the same point. Index its sheet
    // increment by destination. A change of owner cannot change that hop.
    const shift=new Float64Array(p.length);
    for(let i=0;i<p.length;i++) {
      const j=p.exits[i];
      shift[j]=pack([x,y,z].map(axis=>Math.round((axis[i]-axis[j])/n)));
    }
    return {n,seed,warm,sigma,cut,start,x,y,z,shift,base:p.exits.slice(0,p.length),
            digest:p.digest(),volume:p.size,ports:Office.ports};
  }

  // Classify the occupied lifts of each release circuit. The offset at
  // the first slot of a circuit is defined modulo its WHOLE winding vector.
  function classify(map) {
    const {base,start,shift}=map, tags=new Uint32Array(base.length);
    for(let tag=1;tag<start.length;tag++) tags[start[tag]]=tag;
    const seen=new Uint8Array(base.length), leaders=[];
    let open=0, bounded=0, passengers=0;
    for(let s=0;s<base.length;s++) {
      if(seen[s]) continue;
      const letters=[];
      let i=s, length=0, delta=0;
      do {
        seen[i]=1;
        if(tags[i]) letters.push({offset:unpack(-delta),tag:tags[i],index:length});
        i=base[i]; delta+=shift[i]; length++;
      } while(i!==s);
      if(!letters.length) continue;
      const wind=unpack(delta), axis=wind.findIndex(v=>v!==0), lifts=new Map();
      for(const {tag,offset,index} of letters) {
        const k=axis<0?0:Math.floor(offset[axis]/wind[axis]);
        const key=offset.map((v,j)=>v-k*wind[j]).join(",");
        const rank=k*length+index;
        if(!lifts.has(key)||lifts.get(key).rank<rank) lifts.set(key,{tag,rank,length,wind});
      }
      if(axis<0) bounded+=lifts.size*length;
      else {
        open++; passengers+=letters.length;
        for(const leader of lifts.values()) leaders.push(leader);
      }
    }
    return {open,bounded,passengers,leaders};
  }

  class Room {
    constructor(map,rule="local") {
      if(!["local","held","shared"].includes(rule)) throw Error("Unknown post");
      this.map=map; this.rule=rule; this.time=0;
      this.slot=map.start.slice();
      this.count=this.slot.length-1;
      this.sheet=new Uint32Array(this.count+1);
      this.codes=[0]; this.offsets=[[0,0,0]]; this.ids=new Map([[0,0]]);
      this.edits=new Map();
      this.hits=new Map();
      this.pairs=new Float64Array(this.count+1);
      this.touched=new Set(this.slot.subarray(1));
      this.fresh=this.count;
    }
    tile(code) {
      let id=this.ids.get(code);
      if(id===undefined) {
        id=this.codes.length;
        this.ids.set(code,id);this.codes.push(code);
        this.offsets.push(unpack(code).map(v=>v*this.map.n));
      }
      return id;
    }
    step() {
      if(this.time>=65536) throw RangeError("End of measured interval");
      const {edits,hits,pairs,sheet,slot,map,rule,touched}=this;
      const {base,shift,volume,ports}=map;
      const limit=volume*ports, length=base.length;
      let used=0;
      hits.clear();
      const before=touched.size;
      for(let tag=1;tag<slot.length;tag++) {
        const i=slot[tag], here=sheet[tag], owner=rule==="shared"?0:here;
        const key=owner*length+i;
        if(rule!=="held" && i<limit) {
          const gate=owner*volume+Math.floor(i/ports);
          const prev=hits.get(gate);
          if(prev===undefined) hits.set(gate,key);
          else if(prev>=0) {
            hits.set(gate,-1-used);
            pairs[used++]=prev;pairs[used++]=key;
          } else pairs[-1-prev]=-1;
        }
        const j=edits.get(key)??base[i];
        slot[tag]=j;
        if(shift[j]) sheet[tag]=this.tile(this.codes[here]+shift[j]);
        touched.add(sheet[tag]*length+j);
      }
      for(let k=0;k<used;k+=2) {
        const a=pairs[k],b=pairs[k+1];
        if(a<0) continue;
        const x=edits.get(a)??base[a%length],y=edits.get(b)??base[b%length];
        edits.set(a,y);edits.set(b,x);
      }
      this.time++;this.fresh=touched.size-before;
    }
    point(tag) {
      const {x,y,z}=this.map, a=this.offsets[this.sheet[tag]], i=this.slot[tag];
      return [a[0]+x[i],a[1]+y[i],a[2]+z[i]];
    }
    measure() {
      const {n,volume}=this.map;
      const cells=new Map(), folded=new Uint32Array(volume), shells=[];
      let squares=0,foldSquares=0,peak=0,home=0,radius=0;
      for(let tag=1;tag<=this.count;tag++) {
        const [x,y,z]=this.point(tag);
        const d=Math.max(x,y,z,n-1-x,n-1-y,n-1-z)-n/2+1;
        shells[d-1]=(shells[d-1]||0)+1;
        if(d<=n/2) home++;
        radius=Math.max(radius,d);
        const key=pack([x,y,z]), c=cells.get(key)||0;
        cells.set(key,c+1);
        peak=Math.max(peak,c+1);
        squares+=2*c+1;
        const i=this.slot[tag],m=this.map;
        const v=m.x[i]+n*(m.y[i]+n*m.z[i]);
        foldSquares+=2*folded[v]+1;
        folded[v]++;
      }
      const quantile=p=>{
        let k=0;
        for(let j=0;j<shells.length;j++){
          k+=shells[j]||0;
          if(100*k>=this.count*p) return j+1;
        }
      };
      return {cells,shells,peak,squares,foldSquares,home,radius,r90:quantile(90),r99:quantile(99)};
    }
  }
  return {release,classify,Room,pack,unpack};
})();
if(typeof module!=="undefined") module.exports=RoomLab;
