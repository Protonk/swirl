// A continuation for the viewer, after the measured passage. The three
// circuits go out from the hidden star, follow consecutive marks of an
// arm, and come back to the star. Each end uses one elected midpoint.
// check-circuits.cjs checks their elections and turns for the whole run.
function Circuits(N,sine,previous,last) {
  'use strict';
  const change=last[0]-previous[0];
  if (change<=0 || previous[1]!==last[1]) throw Error('Unexpected last step');
  const first=Math.round(change*5/8), second=Math.round(change/4);
  const lanes=[
    {thread:46,   start:1186,  end:1956, from:-8, to:8, share:first},
    {thread:1171, start:-1200, end:-186, from:-6, to:8, share:second},
    {thread:3347, start:610,   end:1070, from:-8, to:6, share:change-first-second}
  ];

  // One share of the last increment turns once per lap in the two
  // quadratures of the first wave. Opposite places cancel exactly.
  // Prefix sums let a shutter read any part of the trip directly.
  for (const lane of lanes) {
    const length=lane.end-lane.start+4, unit=sine[N/4];
    const x=new Int32Array(length+1), y=new Int32Array(length+1);
    const part=i=>Math.round(lane.share*sine[i & (N-1)]/unit);
    for (let j=0;j<length;j++) {
      const phase=Math.round(j*N/length);
      x[j+1]=x[j]+part(phase+N/4);
      y[j+1]=y[j]-part(phase);
    }
    if (x[length] || y[length]) throw Error('Circuit failed to close');
    Object.assign(lane,{length,x,y});
  }
  function weights(hops) {
    let a=last[0], c=0;
    for (const {length,x,y} of lanes) {
      const slot=hops%length;
      a+=x[slot];
      c+=y[slot];
    }
    return [a,last[1],c];
  }
  return {lanes,weights};
}
if (typeof module!=='undefined') module.exports=Circuits;
