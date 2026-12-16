/* Read the same junction tape as "Which way?". Bell dates are boundaries.
   A receipt at b has seen the mail through b-1. The clock never moves it
   back to the boundary at which the exposure was ordered. */
"use strict";
const Exposures=(()=>{
  const width=6, period=4, starts=516, length=starts+width-1;

  function measure(hits,available) {
    if(available<length) throw Error("An unfinished exposure needs more mail");
    const bits=Array.from({length},(_,i)=>Number(hits.has(i)));
    const good=[];
    for(let s=0;s<starts;s++) {
      let count=0;
      for(let t=s;t<s+width;t++) count+=bits[t];
      if(2*count>=width) good.push(s);
    }
    return {bits,good};
  }

  // Store dates of positive receipts. The schedule specifies the zeros.
  function watch({good},phase,delay) {
    const alice=[],dido=[];
    for(const s of good) {
      if((s+width)%period===phase) alice.push(s+width);
      if(s%period===(phase+delay)%period) dido.push(s+width);
    }
    return {alice,dido};
  }

  function census(tapes,delay) {
    const bins=[0,0,0,0];
    let flashes=0,missed=0,wrong=0;
    for(const tape of tapes) for(let f=0;f<period;f++) {
      const {alice,dido}=watch(tape,f,delay);
      const n=alice.length+dido.length;
      bins[(alice.length?2:0)+(dido.length?1:0)]++;
      flashes+=n;
      if(tape.good.length&&!n) missed++;
      if(2*n!==tape.good.length) wrong++;
    }
    return {bins,flashes,missed,wrong};
  }
  return {width,period,starts,length,measure,watch,census};
})();
if(typeof module!=="undefined") module.exports=Exposures;
