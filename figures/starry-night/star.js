// The telescope knows which four reports to compare. It gets its pole
// from their bearings, without consulting the position of the other eye.
const Star = (function instrument(flow,roads) {
  'use strict';
  const {at, sub, unit, dot, cross, add} = flow;
  const pair = j => [{thread:198,j}, {thread:319,j}];
  const eyes = [{thread:319,j:288}, flow.seats[0]];
  const sources = (flow.THREADS===4096 ? [998,2046] : [1312,-1550]).map(pair);
  const stops = eyes.map(eye=>sources.map(group=>group.map(s=>roads.relay(eye,s))));
  const index=eye=>eyes.findIndex(e=>e.thread===eye.thread && e.j===eye.j);
  const other=eye=>eyes[1-index(eye)];

  let joined;
  function light(eye,n,report) {
    if (!other(eye)) throw Error('Unknown receiving seat');
    if (!joined) joined=roads.joins(...eyes);
    return joined(n,index(eye)===0,report);
  }

  // The investigator can reconstruct a whole path for a picked deposit.
  // Only the last bearing is used to place it on the plate.
  function path(eye,joint) {
    const source=other(eye);
    return [source,roads.relay(source,joint),joint,roads.relay(eye,joint),eye];
  }
  function trace(n,path) {
    const points=path.map(p=>at(n,p));
    const legs=points.slice(1).map((p,i)=>sub(p,points[i]));
    const turns=legs.slice(1).map((v,i)=>roads.passes(...legs[i],...v));
    return {n,points,turns};
  }

  // The opening seat receives both pairs on every plate. Use the last leg
  // of the selected instrument. A missed report cannot supply a guide.
  function sights(eye,road,n) {
    if (road==='source') return [];
    const station=index(eye);
    const origin=at(n,eye);
    return sources.map((group,i)=>group.map((sender,j)=>{
      const via=road==='relay' ? stops[station][i][j] : null;
      if (road==='relay' && (!via || !roads.open(n,eye,via,sender))) return null;
      return sub(at(n,via||sender),origin);
    }));
  }

  // Intersect the two planes through the eye. Choose the end on the
  // same side as the first guide. On plate zero there is only one plane.
  function bearing(pairs) {
    if (pairs.flat().includes(null)) return null;
    const [a,b]=pairs.map(([x,y])=>cross(x.map(BigInt),y.map(BigInt)));
    const pole=cross(a,b);
    if (pole.every(x=>x===0n)) return null;
    const sign=dot(pole,pairs[0][0].map(BigInt))<0n ? -1:1;
    return unit(pole.map(x=>sign*Number(x)));
  }

  function roll([r,u,f],angle) {
    const c=Math.cos(angle), s=Math.sin(angle);
    return [add(r.map(x=>c*x),u,s),add(u.map(x=>c*x),r,-s),f];
  }

  // Use one well-separated observation to set the instrument, then
  // leave it alone. The current guides can miss the centre if we err.
  const calibration=sights(eyes[0],'relay',96);
  const forward=bearing(calibration);
  const right=unit(cross(calibration[0][0],forward));
  const frame=[right,unit(cross(forward,right)),forward];

  function opening(portrait=false) {
    return {eye:eyes[0],axes:roll(frame,portrait?-.1:1.31),
      track:null,zoom:1,road:'relay',wide:true,star:true};
  }
  return {eyes, other, light, path, trace, sources, sights, bearing, roll, opening, instrument};
})(typeof module !== 'undefined' ? require('./flow.js') : Night,
   typeof module !== 'undefined' ? require('./roads.js') : Roads);
if (typeof module !== 'undefined') module.exports = Star;
