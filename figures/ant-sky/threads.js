// The drawing keeps the bearings and the messengers. An eye gets counts only.
const Threads=(()=>{
  'use strict';
  const {size:N,directions:B,mask:M,look}=typeof module==='undefined' ? AntSky : require('./road.js');

  // Every stride d denotes the same four companions as the eye advances.
  // Keep the fraction within the detector, before the six-column print.
  function receive(source,print){
    const width=source?.width??N, observe=source?.look??look;
    function read(k){
      const bearings=new Float64Array(width),marks=new Uint16Array(width);
      const counts=observe(k,(s,d,side,r)=>{
        marks[d]=s+1;
        bearings[d]=(((B/2)*side+r)%(2*r))/(2*r);
      });
      return {bearings,marks,counts};
    }
    const rows=[],paths=[],totals={arrivals:0,links:0,alone:0};
    let prev=read(N-1),now=read(0);
    for(let k=0;k<N;k++){
      const next=read((k+1)&M);
      const {marks,bearings,counts}=now;
      const buckets=new Array(B);
      rows.push(counts);
      // A new call can replace both the emitters and the road pairing.
      const left=!source||source.connects((k-1)&M,k);
      const right=!source||source.connects(k,(k+1)&M);
      for(let d=1;d<width;d++) {
        if(!marks[d])continue;
        const s=marks[d]-1,p=bearings[d];
        const joinL=left&&prev.marks[d]===s+1,joinR=right&&next.marks[d]===s+1;
        totals.arrivals++;if(joinR)totals.links++;if(!joinL&&!joinR)totals.alone++;
        if(!buckets[s])buckets[s]=[];
        // Each stop owns one step of ink. Meet the next stop at the
        // midpoint. If the delivery breaks, end at our own bearing.
        buckets[s].push(joinL?(p+prev.bearings[d])*.5:p,p,joinR?(p+next.bearings[d])*.5:p);
      }
      if(print) print(k,buckets); else paths.push(buckets);
      prev=now;now=next;
    }
    return {paths,rows,totals};
  }

  // Amount of time in [l,r) on a line segment from a to b.
  function cover(a,b,l,r) {
    if(a===b)return +(a>=l&&a<r);
    const low=Math.min(a,b),high=Math.max(a,b);
    if(high<=l||low>=r)return 0;
    if(low>=l&&high<=r)return 1;
    return (Math.min(high,r)-Math.max(low,l))/(high-low);
  }
  function mass(a,m,b,l,r,d,u){
    const v=Math.min(u,.5),w=Math.max(d,.5);
    let t=0;
    if(d<v){
      const x0=d===0?a:a+2*d*(m-a), x1=v===.5?m:a+2*v*(m-a);
      t+=(v-d)*cover(x0,x1,l,r);
    }
    if(w<u){
      const x0=w===.5?m:m+(2*w-1)*(b-m), x1=u===1?b:m+(2*u-1)*(b-m);
      t+=(u-w)*cover(x0,x1,l,r);
    }
    return t;
  }
  // Cut at pixel centres. The full lap has an even number of scanlines,
  // so the second half begins exactly halfway down the stored picture.
  function geometry(w,h){
    const span0=Math.min(700,Math.round(245+245*h/w));
    const height=Math.max(N,2*Math.round(.5*h*N/span0));
    const pitch=height/N;
    const x=Int32Array.from({length:B+1},(_,s)=>Math.ceil(s*w/B-.5));
    const y=Int32Array.from({length:N+1},(_,k)=>Math.ceil(k*pitch-.5));
    const owner=new Uint16Array(height);
    for(let k=0;k<N;k++)owner.fill(k,y[k],y[k+1]);
    // The picture moves down the screen. k increases *up* the picture.
    function row(first,j){return (first+h-1-j)%height}
    function pick(first,point){
      const j=Math.min(h-1,Math.max(0,Math.floor(point.y*h)));
      const i=Math.min(w-1,Math.max(0,Math.floor(point.x*w)));
      return {k:owner[row(first,j)],s:Math.floor((i+.5)*B/w),j};
    }
    // Adjacent marks and eyes can differ by a pixel in width or height.
    // Step in the walk, then centre the pointer on the chosen mark or eye.
    function shift(first,point,dx,dy){
      const {k,s,j}=pick(first,point);
      if(dx)point.x=(Math.max(0,Math.min(B-1,s+dx))+.5)/B;
      if(dy){
        const next=(k-dy)&M;
        const mid=(y[next]+y[next+1])/2+Math.floor((k-dy)/N)*height;
        point.y=Math.max(0,Math.min(1,(j+row(first,j)+1-mid)/h));
      }
    }
    return {w,h,height,pitch,x,y,owner,row,pick,shift};
  }
  const shade=n=>Math.round(255*Math.sqrt(n/(24+n)));
  // With local pixels, stop splitting when one stroke remains.
  // A fine print splits even a single stroke down to screen pixels.
  function expose(book,g,local,inspect){
    const {w,height,x,y}=g,film=new Uint8Array(w*height);
    let l,b,W,H,ink,k,s;
    function tile(x0,x1,y0,y1) {
      const dx=x1-x0,dy=y1-y0;
      const a=x0/W,z=x1/W,d=y0/H,u=y1/H;
      let t=0,hits=0;
      for(let j=0;j<ink.length;j+=3) {
        const length=mass(ink[j],ink[j+1],ink[j+2],a,z,d,u);
        if(length>0){hits++;t+=length}
      }
      if(!hits)return;
      if((dx>1||dy>1)&&(!local||hits>1)){
        // Cut the longer edge. Blocks stay inside one eye and one mark.
        if(dx>=dy) {
          const m=(x0+x1)>>1;
          tile(x0,m,y0,y1);tile(m,x1,y0,y1);
        }else{
          const m=(y0+y1)>>1;
          tile(x0,x1,y0,m);tile(x0,x1,m,y1);
        }
        return;
      }
      const density=t*(W*H)/(dx*dy);
      const colour=shade(density);
      if(inspect)inspect(k,s,t,dx*dy/(W*H),colour);
      for(let row=y0;row<y1;row++){
        const start=(row+b)*w+l;
        if(dx===1)film[start+x0]=colour;
        else film.fill(colour,start+x0,start+x1);
      }
    }
    function print(row,slots){
      k=row;
      b=y[k];H=y[k+1]-b;
      for(s=0;s<B;s++){
        ink=slots[s];if(!ink)continue;
        l=x[s];W=x[s+1]-l;
        if(W===0)continue;
        tile(0,W,0,H);
      }
    }
    // Freehand can send thousands of slips. Keep only three rows of
    // tracks while printing, and retain the 256 counts per reading.
    if(book.source)book.rows=receive(book.source,print).rows;
    else book.paths.forEach((slots,i)=>print(i,slots));
    return film;
  }
  return {receive,geometry,expose,shade};
})();
if(typeof module!=='undefined')module.exports=Threads;
