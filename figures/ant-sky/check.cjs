// Run with node figures/ant-sky/check.cjs. The instrument gets bearings.
// The experiment can also inspect which ant made each delivery.
'use strict';
const assert=require('node:assert/strict');
const road=require('./road.js'), plate=require('./plate.js');
const {size:N,directions:B}=road, {W,H}=plate;
const lines=plate.receive();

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
for(let eye=0;eye<N;eye++) {
  const received=new Uint8Array(N), rays=new Map(), offsets=[];
  const counts=road.look(eye,(slot,d)=>{
    const last=(eye+d)%N, dx=X[last]-X[eye], dy=Y[last]-Y[eye];
    assert.equal(slot,sector(dx,dy));
    const source=(eye+4*d)%N;
    assert.ok(source!==eye && !received[d]);
    received[d]=1;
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
    const offset=(eye+3*j)%512;
    const time=(eye+offset+.5)%N;
    const pick=plate.sample(lines,time,512,(j+.5)/B,1-offset/512);
    assert.equal(pick.k,eye);
    assert.equal(pick.slot,j);
    assert.equal(pick.n,counts[j]);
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
assert.equal(plate.sample(lines,0,512,0,0).k,N-512);
assert.equal(plate.sample(lines,0,512,1,1).slot,B-1);
console.log('All',N*B,'choices of eye and direction match the incoming reports.');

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
