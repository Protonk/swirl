// One step of travel turns the outline counterclockwise by one place.
// The order in the array is clockwise from the top window at entry.
const Returns = (() => {
  'use strict';
  const tau=2*Math.PI;
  const mod=(a,d)=>((a%d)+d)%d;

  function row(n,s,k=0,dial=12) {
    return Array.from({length:n},(_,i)=>mod((mod(i+k,n)%2 ? -s:s),dial));
  }
  function breaks(word,dial=12) {
    const edges=[];
    for(let i=0;i<word.length;i++)
      if((word[i]+word[(i+1)%word.length])%dial!==0) edges.push(i);
    return edges;
  }
  function period(n,s,dial=12) {
    const start=row(n,s,0,dial);
    for(let k=1;k<=n;k++)
      if(row(n,s,k,dial).every((x,i)=>x===start[i])) return k;
  }

  // A drawing instrument. Read only positions and dial values in the room.
  // Normalise by the reading of a unit alternating pattern in the opening
  // pose. Opposite dials cancel for doubled angles on the hexagon.
  function measure(dials, double=false) {
    const n=dials.length, harmonic=n===6&&!double?3:2;
    let a=0,b=0,x=0,y=0,z=0;
    for(let j=0;j<n;j++) {
      const v=(j%2 ? -1:1), q=-harmonic*tau*j/n;
      a+=v*Math.cos(q); b+=v*Math.sin(q);
      const {angle,value}=dials[j], s=tau*value/12;
      x+=Math.sin(s)*Math.cos(harmonic*angle);
      y+=Math.sin(s)*Math.sin(harmonic*angle);
      z+=Math.cos(s);
    }
    // The doubled-angle calibration is exactly zero on a hexagon.
    // Show the uncalibrated mean in that experiment, including at 3.
    if(n===6&&double)return {x:x/n,y:y/n,z:z/n};
    const r=a*a+b*b;
    return {x:(a*x+b*y)/r,y:(a*y-b*x)/r,z:z/n};
  }
  function pose(n,t,s) {
    return row(n,s).map((value,j)=>({angle:tau*(t-j)/n,value}));
  }
  // At a fixed outline, count the ways of leaving the all-zero reading.
  // Direction +1 follows the setting from 0 to 6. Direction -1 goes the
  // other way round the dial. Equal patterns belong to the same arc.
  function section(n) {
    const arcs=[], places=[];
    for(const sign of [1,-1]) for(let k=0;k<n;k++) {
      const pattern=row(n,sign,k).join(',');
      if(!arcs.includes(pattern)) arcs.push(pattern);
      places.push(arcs.indexOf(pattern));
    }
    return {arcs,place:(k,sign)=>places[mod(k,n)+(sign===1?0:n)]};
  }

  // A short interval of the all-zero circle. A page is the choice of
  // one of five placements and one of the two sides of the setting.
  function roads() {
    const pages=Array.from({length:10},()=>[]);
    for(let i=0;i<20;i++) for(let j=i+1;j<20;j++)
      pages[Math.floor(((i+j)%20)/2)].push([i,j]);
    return pages;
  }
  return {tau,mod,row,breaks,period,pose,measure,section,roads};
})();
if(typeof module!=='undefined') module.exports=Returns;
