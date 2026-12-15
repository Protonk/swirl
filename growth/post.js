/* Integer companion to post.py and native.rs. All directions use the same
   phase mixer. No canvas state or observer setting enters a step. */
"use strict";
const PostOffice = (() => {
  const ports = 24;
  function mix(x) {
    x = Math.imul(x ^ x >>> 16, 0x7feb352d);
    x = Math.imul(x ^ x >>> 15, 0x846ca68b);
    return (x ^ x >>> 16) >>> 0;
  }
  class World {
    constructor(n, seed, mode = "mixed", sigma = 1) {
      this.n = n;
      const size = this.size = n ** 3, count = ports * size;
      const exits = this.exits = new Uint32Array(36 * size);
      const letters = this.letters = new Uint32Array(36 * size);
      this.spare = new Uint32Array(36 * size);
      // xyz uses twice the lattice coordinates, including on the last edge.
      const xyz = this.xyz = new Uint16Array(3 * 36 * size);
      const cells = this.cells = new Uint32Array(36 * size);
      let total = count;
      const corners = [[0,0],[1,0],[1,1],[0,1]];
      const cell = p => ((p[2] % n * n + p[1] % n)*n + p[0] % n);
      const ring = new Uint32Array(6);
      for (let v=0; v<size; v++) {
        const base = [v%n, Math.floor(v/n)%n, Math.floor(v/(n*n))];
        for (let plane=0; plane<3; plane++) {
          const face = 3*v+plane, kind = mix(seed ^ (4*face));
          const pts = corners.map(([u,w]) => {
            const p = base.slice();
            p[plane] += u;
            p[(plane+1)%3] += w;
            if (mode.includes("weave") && plane===2) p[1] += w;
            return p;
          });
          for (let rev=0; rev<2; rev++) {
            let len=0;
            const d = rev ? 3 : 1;
            for (let j=0; j<4; j++) {
              const k = (j*d)%4, p=pts[k], q=pts[(k+d)%4];
              const vtx=cell(p), key=ports*vtx+8*plane+4*rev+k;
              ring[len++] = key;
              cells[key] = vtx;
              for (let h=0; h<3; h++) xyz[3*key+h]=2*(p[h]%n);
              if (!mode.includes("equal") && mode!=="chain" && (kind&1) && (k+rev)%2===((kind>>>1)&1)) {
                ring[len++] = total;
                let box = 0;
                for (let h=2; h>=0; h--) {
                  const r = (p[h]+q[h])%(2*n);
                  xyz[3*total+h] = r;
                  box = box*n + (r>>1);
                }
                cells[total++] = box;
              }
            }
            for (let i=0;i<len;i++) exits[ring[i]]=ring[(i+1)%len];
            let phase=mix(seed^(4*face+rev+1))%len;
            if (mode==="chain") {
              const [x,y,z]=base;
              if(!plane && !rev && !z && x===y && x<n-1) phase=2*(x%2);
              else if((x+y+z+phase)%2===0) phase=(phase+1)%4;
            }
            letters[ring[phase]] = 2*face+rev+1;
          }
        }
      }
      this.length = total;
      this.frozen = mode.includes("frozen");
      this.tick = 0;
      const first = mix(~seed)%size;
      for (let j=0;j<size;j++) {
        const start = ports*((first+j)%size);
        let a=-1,b=-1;
        for (let i=start; i<start+ports; i++) {
          if (letters[i] && a<0) a=i;
          if (!letters[i] && b<0) b=i;
        }
        if (a<0 || b<0) continue;
        this.home = mode==="chain"?0:a;
        if (sigma===-1) [exits[a],exits[b]]=[exits[b],exits[a]];
        break;
      }
      this.seen = new Uint32Array(total);
      this.order = new Uint32Array(total);
      this.groups = new Uint32Array(total);
      this.bins = new Int32Array(size);
      this.tmp = new Int32Array(size);
    }
    step(back=false) {
      const {letters: before, spare: after, exits, size, length} = this;
      if (!back) for(let i=0;i<length;i++) after[exits[i]]=before[i];
      let changes=0;
      if (!this.frozen) {
        for(let start=0; start<ports*size; start+=ports) {
          let a=-1, b=-1;
          for(let i=start; i<start+ports; i++) {
            if (!before[back ? exits[i] : i]) continue;
            if (a<0) a=i;
            else if (b<0) b=i;
            else { b=-1; break; }
          }
          if (b>=0) {
            const t=exits[a]; exits[a]=exits[b]; exits[b]=t;
            changes++;
          }
        }
      }
      if (back) for(let i=0;i<length;i++) after[i]=before[exits[i]];
      this.letters=after; this.spare=before;
      this.tick+=back ? -1 : 1;
      return changes;
    }
    // Cycle labels and ranges in a contiguous array. This is a frozen query.
    inspect() {
      const {seen,order,groups,exits,length}=this;
      seen.fill(0);
      let used=0, count=0, longest=0, start=0;
      for(let i=0;i<length;i++) {
        if (seen[i]) continue;
        count++;
        let j=i, offset=used;
        do {
          seen[j]=count;
          order[used++]=j;
          j=exits[j];
        } while(j!==i);
        groups[count-1]=used-offset;
        if (used-offset>longest) { longest=used-offset; start=offset; }
      }
      return {count,longest,start};
    }
    // The same letters counted at every origin. 'pick' selects the width
    // whose sliding box counts the renderer should retain.
    scales(pick=1) {
      let {bins, tmp, letters, cells, length, n, size}=this;
      bins.fill(0);
      for (let i=0;i<length;i++) if (letters[i]) bins[cells[i]]++;
      const levels=[];
      for(let w=1;w<=n;w*=2) {
        const avg=6*w*w*w;
        let peak=0,ssd=0;
        for(let i=0;i<size;i++) {
          const x=bins[i];
          if(x>peak) peak=x;
          ssd+=(x-avg)**2;
        }
        levels.push({w,avg,peak,ssd,f:ssd/(avg*size)});
        if(w===pick) this.display=bins.slice();
        if(2*w>n) break;
        for(let stride=1;stride<size;stride*=n) {
          for(let i=0; i<size; i++) {
            const j = i+(Math.floor(i/stride)%n + w < n ? w : w-n)*stride;
            tmp[i]=bins[i]+bins[j];
          }
          const t=tmp;tmp=bins;bins=t;
        }
      }
      return levels;
    }
    digest() {
      let h=2166136261;
      for(let i=0;i<this.length;i++){
        h=Math.imul(h^this.exits[i],16777619);
        h=Math.imul(h^this.letters[i],16777619);
      }
      return (h>>>0).toString(16).padStart(8,'0');
    }
  }
  return {World,ports};
})();
if (typeof module!=="undefined") module.exports=PostOffice;

// Investigator only. Keep four distinct junctions per letter until its
// first visit to a fifth. Waiting midway along an edge does not count.
class Visits {
  constructor(world) {
    const count=6*world.size;
    this.limit=PostOffice.ports*world.size;
    this.first=new Uint32Array(count+1);
    this.sites=new Uint32Array(4*(count+1));
    this.active=new Uint32Array(count);
    this.remaining=0;
    this.totals=[0];
    for(let i=0;i<world.length;i++) {
      const tag=world.letters[i];
      if(!tag) continue;
      this.active[this.remaining++]=i;
      if(i<this.limit) this.sites[4*tag]=1+Math.floor(i/PostOffice.ports);
    }
  }
  // Read the old instructions immediately before sending. After a rewind,
  // the deterministic prefix is still valid. Queries always take a knock.
  advance(world) {
    const t=world.tick+1;
    if(t<this.totals.length) return;
    const {active,sites}=this;
    let kept=0;
    for(let k=0;k<this.remaining;k++) {
      const slot=active[k], dest=world.exits[slot];
      if(dest<this.limit) {
        const tag=world.letters[slot], site=1+Math.floor(dest/PostOffice.ports);
        let i=4*tag;
        while(i<4*tag+4 && sites[i] && sites[i]!==site) i++;
        if(i===4*tag+4) {
          this.first[tag]=t;
          continue;
        }
        sites[i]=site;
      }
      active[kept++]=dest;
    }
    this.remaining=kept;
    this.totals.push(active.length-kept);
  }
  fifth(tag,t) {
    return this.first[tag]<=t?this.first[tag]:0;
  }
  // Cycle in label order within a group. No look ahead when choosing.
  example(t,passed,current) {
    const count=this.active.length;
    for(let i=1;i<=count;i++) {
      const tag=(current-1+i)%count+1;
      if(Boolean(this.fifth(tag,t))===passed) return tag;
    }
    return null;
  }
}

// Copy the two changing buffers. The original world and clock never advance.
function testLap(world, route, maxHops=512) {
  const live = Object.create(PostOffice.World.prototype);
  Object.assign(live,{size:world.size,length:world.length,frozen:world.frozen,
    exits:world.exits.slice(),letters:world.letters.slice(),tick:world.tick,
    spare:new Uint32Array(world.length)});
  const riders=route.filter(i=>world.letters[i]);
  const initial=riders.length;
  let remaining=initial, hops=0, lastTag=0;
  const loss=[];
  while(remaining && hops<route.length && hops<maxHops) {
    let kept=0;
    for(let j=0;j<remaining;j++) {
      const i=riders[j];
      if(world.exits[i]===live.exits[i]) riders[kept++]=world.exits[i];
      else lastTag=live.letters[i];
    }
    loss.push(remaining-kept);
    remaining=kept;
    live.step();
    hops++;
  }
  if(remaining) lastTag=live.letters[riders[0]];
  return {initial,hops,remaining,loss,lastTag};
}

// A second sensor. A sees the seal at any local port, B can mark that
// letter at its own entrance. Coordinates and slots stay with the referee.
function threePoints(sigma) {
  const post=new PostOffice.World(4,19,"mixed",sigma);
  const at=(i,x,y,z)=>post.xyz[3*i]===2*x && post.xyz[3*i+1]===2*y && post.xyz[3*i+2]===2*z;
  let i=post.home, stamp=null;
  const record=[];
  for(let t=0;t<=9;t++) {
    if(at(i,1,2,2)) stamp=Number(i===991);
    const home=at(i,1,1,2);
    record.push({t,home,bit:home?stamp:null,slot:i,point:Array.from(post.xyz.subarray(i*3,i*3+3),v=>v/2)});
    i=post.exits[i]; post.step();
  }
  return record;
}
// Net seam crossings. A nonzero result is a winding only for a closed walk.
// 'loop' stores a cycle exactly once, a track includes the repeated slot.
function seamCounts(world, slots, loop=false) {
  const {xyz,n}=world;
  const net=[0,0,0];
  let prev=loop?slots[slots.length-1]:slots[0];
  for(let i=0;i<slots.length;i++) {
    for(let j=0;j<3;j++) {
      const d=xyz[3*prev+j]-xyz[3*slots[i]+j];
      net[j]+=d>n?1:d< -n?-1:0;
    }
    prev=slots[i];
  }
  return net;
}
function windingTrial() {
  const p=new PostOffice.World(4,4);
  const rows=[],track=[];
  let i=p.letters.indexOf(252), circuits=0, wound=0, height=0, face=0;
  for(let t=0;t<=64;t++) {
    track.push(i);
    const {count}=p.inspect();
    circuits+=count;
    let offset=0;
    for(let j=0;j<count;j++) {
      const route=p.order.subarray(offset,offset+p.groups[j]);
      if(seamCounts(p,route,true).some(Boolean)) wound++;
      offset+=p.groups[j];
    }
    const home=i===track[0];
    rows.push({t,circuits,wound,height,i,report:home && t?face:null});
    if(home) face=0;
    const next=p.exits[i];
    const dz=p.xyz[3*next+2]-p.xyz[3*i+2];
    if(Math.abs(dz)>p.n) face^=1;
    height+=(dz>p.n?dz-2*p.n:dz< -p.n?dz+2*p.n:dz)/2;
    i=next;p.step();
  }
  return {rows,wind:seamCounts(p,track.slice(32))};
}
if (typeof module!=="undefined") Object.assign(module.exports,{Visits,testLap,threePoints,seamCounts,windingTrial});
