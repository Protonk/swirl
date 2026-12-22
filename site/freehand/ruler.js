// F2=1, F3=2. The ruler is linear inside each Fibonacci interval.
// Only a mark's exact integer is ever passed back to the paper.
const Scale = (() => {
  'use strict';
  const clamp = (x,lo,hi) => Math.max(lo,Math.min(x,hi));
  const memo = new Map(), positions = new Map();
  function cache(map,key,value) {
    if (map.size>=256) map.delete(map.keys().next().value);
    map.set(key,value);
    return value;
  }
  function fib(i) {
    if (!i) return [0n,1n];
    if (memo.has(i)) return memo.get(i);
    const [a,b] = fib(Math.floor(i/2));
    const c = a*(2n*b-a), d = a*a+b*b;
    return cache(memo,i,i%2 ? [d,c+d] : [c,d]);
  }
  function interval(n) {
    let lo=2, hi=4;
    while (fib(hi)[0]<=n) {lo=hi; hi*=2;}
    while (hi-lo>1) {
      const mid=Math.floor((lo+hi)/2);
      if (fib(mid)[0]<=n) lo=mid;
      else hi=mid;
    }
    return lo;
  }
  function rank(n) {
    if (positions.has(n)) return positions.get(n);
    const lo=interval(n),[a,b]=fib(lo);
    return cache(positions,n,lo+Number((n-a)*1000000000n/(b-a))/1e9);
  }
  const pitch = (h,z) => Math.max(36,h/8.7)*z;
  const y = (v,h,index) => h/2+(v.centre-index)*pitch(h,v.zoom);
  // At the closest scale, keep at least one whole integer interval
  // on the paper. A gap at the small end of the road is much wider.
  function fit(v,h) {
    if (h<46) return {centre:Math.round(v.centre),zoom:1};
    const [a,b]=fib(Math.floor(v.centre));
    const unit=pitch(h,1);
    const zoom=clamp(v.zoom,Math.min(1,24/unit),Math.max(1,.4*h*Number(b-a)/unit));
    return v.zoom===zoom ? v : {...v,zoom};
  }
  function marks(v,h) {
    const dy=pitch(h,v.zoom);
    const low=v.centre-h/(2*dy), high=v.centre+h/(2*dy);
    const list=[];
    // At high magnification only divide the part inside the window.
    const sections = v.zoom<=1 ? 1 : Math.max(1,Math.floor(dy/Math.min(46,h/3)));
    for (let i=Math.max(2,Math.floor(low));i<=high;i++) {
      const [a,b]=fib(i), gap=b-a;
      const count = Math.min(sections,Number(gap));
      const start=Math.max(0,Math.floor((low-i)*count)-1);
      const end=Math.min(count,Math.ceil((high-i)*count)+1);
      for (let k=start;k<end;k++) {
        const n=a+(BigInt(k)*gap+BigInt(Math.floor(count/2)))/BigInt(count);
        const index=k ? rank(n) : i;
        const top=y(v,h,index);
        if (top>=0 && top<=h) list.push({n,index,y:top,major:k===0});
      }
    }
    return list;
  }
  function nearest(list,py) {
    return list.reduce((best,t)=>!best || Math.abs(t.y-py)<Math.abs(best.y-py) ? t : best,null);
  }
  // Preserve the address under the hand while zooming or dragging.
  function move(v,h,from,to,factor=1) {
    const zoom=clamp(v.zoom*factor,.25,1024);
    const anchor=v.centre+(h/2-from)/pitch(h,v.zoom);
    const centre=clamp(anchor-(h/2-to)/pitch(h,zoom),2,320000);
    return fit({centre,zoom},h);
  }
  return {fib,interval,rank,marks,nearest,move,pitch,y,fit,clamp};
})();
if (typeof module!=='undefined') module.exports = Scale;
