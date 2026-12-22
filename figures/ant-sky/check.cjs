// Run with node figures/ant-sky/check.cjs. The instrument gets bearings.
// The experiment can also inspect which ant made each delivery.
'use strict';
const assert=require('node:assert/strict');
const road=require('./road.js'), plate=require('./plate.js');
const threads=require('./threads.js');
const {size:N,directions:B}=road, {W,H}=plate;
const lines=plate.receive(), book=threads.receive();
const grid=threads.geometry(1360,800);

// Build the road again with the odd increments, then inspect every path
// from its sending end, independently of the backwards search in look().
let a=0;
const wave=[];
for (let i=0;i<N;i++) {
  wave.push(a);
  a+=(i<N/2 ? 1 : -1)*(N/2-1-2*(i%(N/2)));
}
assert.equal(a,0);
const X=wave.map((_,k)=>wave[(3*k+N/4)%N]);
const Y=wave.map((_,k)=>wave[5*k%N]);
assert.deepEqual(X, Array.from(road.x));
assert.deepEqual(Y, Array.from(road.y));
assert.equal(new Set(X.map((x,i)=>x+','+Y[i])).size,N);

function clear(p,d) {
  let prev=p, now=(p+d)%N;
  for(let i=0;i<3;i++) {
    const next=(now+d)%N;
    const u=(X[prev]-X[now])*(X[next]-X[now]);
    const v=(Y[prev]-Y[now])*(Y[next]-Y[now]);
    if (u+v>=0) return false;
    prev=now; now=next;
  }
  return true;
}
function sector(x,y) {
  // Compare slopes with exact half-sector boundaries, starting at +x.
  for(let i=0;i<4;i++) {
    if (x>0 && y>=0) {
      let s=0;
      while (2*y*(B/4)>=(2*s+1)*(x+y)) s++;
      return (s+i*B/4)%B;
    }
    [x,y]=[y,-x];
  }
  throw Error('Coincident seats');
}
function gcd(x,y) { return y ? gcd(y,x%y) : x; }

let total=0, least=N, most=0, aligned=0;
const lights=[], senders=new Set(), peaks=[];
const strides=[];
for(let eye=0;eye<N;eye++) {
  const received=new Uint16Array(N), rays=new Map(), offsets=[];
  strides.push(received);
  const counts=road.look(eye,(slot,d)=>{
    const last=(eye+d)%N, dx=X[last]-X[eye], dy=Y[last]-Y[eye];
    assert.equal(slot,sector(dx,dy));
    const source=(eye+4*d)%N;
    assert.ok(source!==eye && !received[d]);
    received[d]=slot+1;
    senders.add(source);
    const g=gcd(Math.abs(dx),Math.abs(dy)), key=(dx/g)+','+(dy/g);
    const n=(rays.get(key)||0)+1;
    rays.set(key,n);
    aligned=Math.max(aligned,n);
    if (slot===42) offsets.push(d);
  });
  for (let d=1;d<N;d++) {
    const source=(eye+4*d)%N;
    assert.equal(Boolean(received[d]),clear(source,N-d));
    if (received[d]) assert.ok(clear(eye,d));
  }
  lights.push(offsets);
  const row=lines[eye%plate.lap];
  for(let j=0;j<B;j++) {
    assert.equal(counts[j],row.counts[(j+(eye>=plate.lap ? B/2 : 0))%B]);
    // Put this ant under a pointer at a different height on every trial.
    // Move the whole picture across both joins, then read the selected bin.
    const offset=(eye+3*j)%grid.h;
    const first=(grid.y[eye]-offset+grid.height)%grid.height;
    const pick=grid.pick(first,{x:(j+.5)/B,y:1-(offset+.5)/grid.h});
    assert.equal(pick.k,eye);
    assert.equal(pick.s,j);
    assert.equal(book.rows[pick.k][pick.s],counts[j]);
    if (counts[j]>=56) peaks.push([eye,j,counts[j]]);
  }
  const n=counts.reduce((s,x)=>s+x,0);
  assert.equal(row.rays.length,2*n);
  // Did conversion for the canvas round any ray across a detector edge?
  for (let i=0;i<row.rays.length;i+=2)
    assert.equal(Math.floor(row.rays[i]*B),row.rays[i+1]);
  total+=n;
  least=Math.min(least,n); most=Math.max(most,n);
}
assert.deepEqual([senders.size,total,least,most,aligned],[2048,421836,145,295,3]);
assert.deepEqual(peaks,[[243,42,56],[781,86,56],[1267,170,56],[1805,214,56]]);
console.log('All four-leg paths checked both ways. Reports per eye',least,'to',most,'total',total);
assert.equal(grid.pick(0,{x:0,y:0}).k,grid.owner[grid.h-1]);
assert.deepEqual(grid.pick(0,{x:1,y:1}),{k:0,s:B-1,j:grid.h-1});
console.log('All',N*B,'choices of eye and direction match the incoming reports.');

// Each stroke starts and ends at the messenger's own bearing unless the
// same stride succeeds in the same mark next door, even at the lap seam.
let joins=0;
for(let k=0;k<N;k++) {
  const used=new Uint16Array(B);
  road.look(k,(s,d,side,r)=>{
    const i=3*used[s]++, stroke=book.paths[k][s];
    const p=(B*side/(4*r)+.5)%1;
    assert.ok(Math.abs(stroke[i+1]-p)<1e-12);
    for(const sign of [-1,1]) {
      const neighbour=(k+sign+N)%N;
      const joined=strides[neighbour][d]===s+1;
      let end=p;
      if(joined) {
        if(sign>0)joins++;
        const a=(neighbour+d)%N;
        const dx=road.x[a]-road.x[neighbour],dy=road.y[a]-road.y[neighbour];
        const radius=Math.abs(dx)+Math.abs(dy);
        // Measure the fraction along the current edge in this quadrant.
        const along=dx*dy>=0 ? Math.abs(dy) : Math.abs(dx);
        end=(p+(B*along/(4*radius)+.5)%1)/2;
      }
      assert.ok(Math.abs(stroke[i+1+sign]-end)<1e-12);
    }
  });
}
assert.equal(joins,232808);
assert.equal(book.totals.links,joins);
console.log(joins,'joins between successive reports from the same messenger.');

// The same traveller keeps the same offset from the eye as everyone moves.
assert.equal(lights[198].length+lights[279].length,0);
for (let k=199;k<=278;k++) assert.ok(lights[k].length);
assert.deepEqual(lights[199],[N-2,N-1]);
assert.deepEqual(lights[278],[N-80]);
assert.deepEqual(lights[243],Array.from({length:56},(_,i)=>N-62+i));
const sources=new Set(), slopes=new Set();
for (const d of lights[243]) {
  const j=(243+d)%N, x=X[j]-X[243], y=Y[j]-Y[243], g=gcd(Math.abs(x),Math.abs(y));
  sources.add(4*d%N);
  slopes.add(x/g+','+y/g);
}
assert.equal(sources.size,56); assert.equal(slopes.size,56);
function company(k) {
  return new Set(lights[k].flatMap(d=>[1,2,3,4].map(m=>m*d%N)));
}
const first=company(199);
for(const ant of company(278)) assert.ok(!first.has(ant));
console.log('Slot 42 stays lit for 80 steps. No carrier in common at the ends.');

// Keep the arrivals, the integrated ink and the mean grey separate.
// Compare the same viewport at 1x and 2x and check a phone in portrait.
for (const [w,h,peak] of [[1360,800,243],[2720,1600,244],[1170,2532,243]]) {
  const g=threads.geometry(w,h);
  for(let k=0;k<N;k++) {
    const first=(g.y[k]+g.height-Math.floor(h/2))%g.height;
    const point={x:.5,y:(h-Math.floor(h/2)-.5)/h};
    for(const step of [1,10,-1,-10]) {
      const cursor={...point};
      g.shift(first,cursor,step,step);
      const next=g.pick(first,cursor);
      assert.equal(next.k,(k-step+N)%N);
      assert.equal(next.s,B/2+step);
    }
  }
  for (const local of [true,false]) {
    const ink=new Float64Array(N*B);
    const beforeRounding=new Float64Array(N);
    const film=threads.expose(book,g,local,(k,s,mass,area)=>{
      ink[k*B+s]+=mass;
      if(s===42)beforeRounding[k]+=area*255*Math.sqrt(mass/(mass+24*area));
    });
    let brightest=-1, step=-1;
    for(let k=0;k<N;k++) for(let s=0;s<B;s++) {
      const count=book.rows[k][s];
      assert.ok(Math.abs(ink[k*B+s]-count)<1e-10);
      let sum=0;
      for(let j=g.y[k];j<g.y[k+1];j++) for(let i=g.x[s];i<g.x[s+1];i++)
        sum+=film[j*w+i];
      assert.equal(sum>0,count>0);
      if(s===42 && k>=198 && k<=279) {
        const grey=sum/((g.x[s+1]-g.x[s])*(g.y[k+1]-g.y[k]));
        if(grey>brightest){ brightest=grey; step=k; }
      }
    }
    assert.equal(step,peak);
    const patch=beforeRounding.slice(198,280);
    assert.equal(198+patch.indexOf(Math.max(...patch)),peak);
    console.log(w,h,local?'local':'fine','peak mean grey in slot 42 at',step);
  }
}

// Compare the raw readings, the two low-resolution ink samples under each
// pair of rows, then all RGB channels of the corresponding 6 by 2 patch.
const {flux,warmth,dust}=plate.expose(lines);
assert.ok(Math.abs(flux.reduce((s,v)=>s+v,0)-total/2)<.001);
const ink=flux.slice(), rgb=new Uint8ClampedArray(4*W*H);
plate.develop({flux,warmth,dust},rgb);
const samples=[];
for(let k=198;k<=279;k++) {
  const y=H-1-2*k, x=42*W/B, p=Math.floor(y/4)*W/4+x/4;
  let sum=0;
  for(let j=y-1;j<=y;j++) for(let i=x;i<x+W/B;i++) {
    const u=(j*W+i)*4;
    sum+=rgb[u]+rgb[u+1]+rgb[u+2];
  }
  samples.push([k,lights[k].length,ink[p]+ink[p+1],sum]);
}
function maxima(col) {
  const m=Math.max(...samples.map(s=>s[col]));
  return samples.filter(s=>s[col]===m).map(s=>s[0]);
}
assert.deepEqual(maxima(1),[243]);
assert.deepEqual(maxima(2),[244,245]);
assert.deepEqual(maxima(3),[254]);
console.log('Peak steps in slot 42, in the ink and on the print',maxima(1),maxima(2),maxima(3));

// The original and Freehand now share an integer dot instrument. Compare
// every report against an independently computed bearing and pixel, then
// every deposited integer against the total in its mark and reading.
const dots=require('./freehand/print.js');
for(const [w,h] of [[256,600],[390,844],[1361,800],[1170,2532]]){
  const g=dots.geometry(w,h,'all');
  for(const grouped of [false,true]){
    const {ink,rows}=dots.expose(null,g,'all',grouped);
    let sum=0;
    for(let k=0;k<N;k++){
      const expected=new Uint16Array(w);
      const counts=road.look(k,(s,d)=>{
        const dx=X[(k+d)%N]-X[k],dy=Y[(k+d)%N]-Y[k];
        const r=Math.abs(dx)+Math.abs(dy);
        const along=dx*dy>=0?Math.abs(dy):Math.abs(dx);
        const numerator=(128*along+r)%(2*r);
        const a=g.x[s],b=g.x[s+1];
        expected[a+(grouped?Math.floor((b-a)/2):Math.floor(numerator*(b-a)/(2*r)))]++;
      });
      assert.deepEqual(ink.subarray(k*w,(k+1)*w),expected);
      assert.deepEqual(rows[k],counts);
      for(let j=0;j<B;j++){
        const n=ink.subarray(k*w+g.x[j],k*w+g.x[j+1]).reduce((a,b)=>a+b,0);
        assert.equal(n,counts[j]);sum+=n;
      }
      const first=g.y[k];
      for(const j of [0,Math.floor(w/2),w-1]){
        const pick=g.pick(first,{x:(j+.5)/w,y:1-.5/h});
        assert.equal(pick.k,k);
        assert.equal(pick.s,Math.floor((j+.5)*B/w));
      }
    }
    assert.equal(sum,421836);
    const run=rows.slice(256,313).map(row=>row[110]);
    assert.deepEqual(run,[0,...Array(55).fill(1),0]);
    assert.ok(ink.some(n=>n>1));
    console.log('Raw original:',w,h,grouped?'grouped':'ungrouped',sum,'arrivals; mark 110 verified');
  }
}
