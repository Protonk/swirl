/* The post supplies occupancy. The receiver gets a sequence of cells and
   the public calendar. Only the sender can supply an index within a cell. */
"use strict";
const Reunion=(()=>{
  const lamp=typeof module==="undefined"?Exposures:require("./exposures.js");
  const {width,period,starts,length}=lamp;
  const modes=["apart","carry","restamp","together"];
  const gate=Array.from({length:12},(_,i)=>i<7 || i>10);
  const strip=({xyz:[x]})=>(x>=-234&&x< -230)||(x>=650&&x<658);

  function observe(post,choose=()=>true) {
    const rows=[];
    for(const row of post.rows) {
      const available=post.room.time-row.first+1;
      if(available<length || !choose(row)) continue;
      const hits=new Set();
      for(const v of row.visits) {
        const t=Math.floor(v/post.radix)-row.first;
        if(t>=length) break;
        hits.add(t);
      }
      const {good}=lamp.measure(hits,available);
      rows.push({xyz:row.xyz,good});
    }
    return rows.sort(({xyz:a},{xyz:b})=>a[0]-b[0] || a[1]-b[1] || a[2]-b[2]);
  }

  // Dido can hold a completed comparison until Alice speaks. With a
  // known delay she need only remember the bit and which wire carried it.
  function reports(row,phase,mode) {
    const {alice,dido}=lamp.watch(row,phase,mode==="together"?2:0);
    const wait=mode==="carry" || mode==="restamp"?2:0;
    const delivery=dido.map(t=>t+wait);
    return {alice,dido:mode==="restamp"?delivery:dido,delivery};
  }

  function penny(rows,mode,rule) {
    const errors=[0,0,0,0], turns=new Map();
    let wrong=0,missed=0;
    for(const row of rows) for(let f=0;f<period;f++) {
      const {alice,dido}=reports(row,f,mode);
      const n=alice.length+dido.length;
      const count=alice.concat(dido).filter(t=>rule[t%rule.length]).length;
      turns.set(count,(turns.get(count)||0)+1);
      if(Boolean(n)!==Boolean(row.good.length)) missed++;
      if(Boolean(count%2)!==Boolean(row.good.length)) {errors[f]++;wrong++;}
    }
    return {errors,turns,wrong,missed,total:period*rows.length};
  }

  function join(rows,mode,exchange=false) {
    const tapes=rows.map(row=>reports(row,0,mode));
    if(exchange) {
      const groups=new Map();
      for(const {dido} of tapes) {
        if(!groups.has(dido.length)) groups.set(dido.length,[]);
        groups.get(dido.length).push(dido);
      }
      const next=new Map();
      for(const r of tapes) {
        const n=r.dido.length,group=groups.get(n),i=next.get(n)||0;
        r.dido=group[(i+Math.floor(group.length/2))%group.length];
        next.set(n,i+1);
      }
    }
    let spare=0;
    const pairs=[];
    tapes.forEach(({alice,dido},i)=>{
      const n=Math.min(alice.length,dido.length);
      spare+=Math.abs(alice.length-dido.length);
      for(let k=0;k<n;k++) {
        const a=alice[k]-width,d=dido[k]-width;
        pairs.push({a,d,xyz:rows[i].xyz,rank:k+1,wait:gap(a,d,mode)});
      }
    });
    return {pairs,spare};
  }

  // The deadline runs between deliveries. Only the carried bit has a
  // delivery date different from the date offered to the gate.
  const gap=(a,d,mode)=>Math.abs(a-d-(mode==="carry"?2:0));

  // These are all possible messages on this calendar, even from places
  // with mail we have never seen. Each cell gets a public ordered list.
  function calendar(mode,dial,bits,patience=starts,timed=false) {
    const scale=2**(bits-1)-1, cells=new Map(), send=new Map();
    const angle=2*Math.PI/dial;
    const rim=Array.from({length:starts},(_,i)=>{
      // Preserve exact half-cell ties at ±1/6 turn for Math.round.
      const y=6*i===dial || 6*i===5*dial ? -.5 : -Math.cos(i*angle);
      return [Math.sin(i*angle),y];
    });
    for(let a=2;a<starts;a+=period) {
      const first=mode==="together"?a:mode==="restamp"?2:0;
      const end=mode==="together"?a+1:starts;
      for(let t=first;t<end;t+=period) {
        if(gap(a,t,mode)>patience) continue;
        const x=Math.round(scale*(rim[a][0]+rim[t][0])/2)||0;
        const y=Math.round(scale*(rim[a][1]+rim[t][1])/2)||0;
        const sent=timed?width+Math.max(a,t+(mode==="carry"?2:0)):0;
        const point=65536*x+y, id=point*1024+sent;
        if(!cells.has(id)) cells.set(id,{x,y,point,sent,choices:[]});
        const cell=cells.get(id), index=cell.choices.length;
        cell.choices.push([a,t]);
        send.set(a*starts+t,{cell,index});
      }
    }
    let unique=0;
    for(const cell of cells.values()) {
      if(cell.choices.length===1) unique++;
      cell.cost=Math.ceil(Math.log2(cell.choices.length));
    }
    return {scale,send,bits,unique};
  }

  function receive(cell,index) {
    if(cell.cost===0) return cell.choices[0];
    return index===undefined?null:cell.choices[index];
  }

  function plate(pairs,book) {
    let clear=0,repair=0,central=0;
    const marks=new Map(),diameters=[];
    for(const r of pairs) {
      const message=book.send.get(r.a*starts+r.d);
      const {cell}=message;
      if(!marks.has(cell.point)) marks.set(cell.point,[cell.x,cell.y,0]);
      marks.get(cell.point)[2]++;
      if(receive(cell)) clear++;
      repair+=cell.cost;
      if(!cell.x && !cell.y) central++;
      // A separate audit follows the original diameters onto the extra tick.
      if(Math.abs(r.a-r.d)===starts/2) diameters.push(message);
    }
    const points=Array.from(marks.values());
    return {points,clear,repair,central,diameters};
  }
  return {modes,gate,strip,observe,reports,penny,join,calendar,receive,plate};
})();
if(typeof module!=="undefined") module.exports=Reunion;
