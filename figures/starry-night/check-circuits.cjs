// Run with node check-circuits.cjs. No other checkout needed.
const assert=require('node:assert/strict');
const {flow,scope,routes,receiver,windingReceiver,opening,windowed}=require('./field.js');
const {disk,upper,displacement,excursion}=require('./envelope.cjs');
const {LAST,N,UNIT,COEF,sine,at,sub,dot,current,weights}=flow;
const ink=require('./ink.js'), keys=require('./joints.js');

const [a,b]=weights(LAST);
assert.deepEqual(weights(LAST+1),[2*a-weights(LAST-1)[0],b,0]);
assert.equal(weights(LAST-1)[1],b);
let peak=0;
for (let i=0;i<N;i++) peak=Math.max(peak,upper(sine[i],sine[(i+N/4)%N]));
// Cauchy's inequality bounds the sum of absolute products even when
// a and c attain their largest values at different places.
assert((upper(disk.a,disk.c)+disk.radius+Math.abs(disk.b))*peak < 2**53);
assert(2*peak*disk.radius < 2**53);

// Every road of the three circuits passes throughout the original
// passage and the entire disk, including both turns at the end relays.
const star=scope.eyes[1];
function legs(lane) {
  const {thread,start,end,from,to}=lane, mark=j=>({thread,j});
  const left=routes.relay(mark(start),star,from), right=routes.relay(mark(end),star,to);
  const path=[star,left];
  for (let j=start;j<=end;j++) path.push(mark(j));
  path.push(right,star);
  assert.equal((end-start)%2,0);
  assert.equal(path.length,lane.length+1);
  for (let j=start;j<end;j+=2) assert.deepEqual(routes.relay(mark(j),mark(j+2)),mark(j+1));
  return sample=>{
    const p=path.map(sample);
    p[0][2]+=from*UNIT;
    p.at(-1)[2]+=to*UNIT;
    return p.slice(1).map((v,i)=>sub(v,p[i]));
  };
}
const inner=(v,w)=>dot(v.slice(0,3).map(BigInt),w.slice(0,3).map(BigInt));
const norm=v=>upper(upper(v[0],v[1]),v[2]);
for (const lane of current.lanes) {
  const trip=legs(lane);
  for (let n=0;n<=LAST;n++) {
    const line=trip(p=>at(n,p));
    for (let j=0;j<line.length;j++) assert(inner(line[j],line[(j+1)%line.length])>0n);
  }
  const line=trip(p=>{
    const start=at(0,p);
    const move=displacement(flow.PHASE+routes.height(p));
    for (let k=0;k<3;k++) move[k]+=start[k];
    return move;
  });
  for (let j=0;j<line.length;j++) {
    const v=line[j], w=line[(j+1)%line.length], d=sub(v,w);
    assert(v[2]>0 && w[2]>0);
    // For nearly parallel legs, |v-w| < |v+w| suffices. Allow four
    // position stores in the difference instead of the usual two.
    if (norm(d)+excursion(d)+3 < v[2]+w[2]) continue;
    const u=BigInt(excursion(v)), t=BigInt(excursion(w));
    assert(inner(v,w)>u*BigInt(norm(w))+t*BigInt(norm(v))+u*t);
  }
}
console.log('Every bend stays open. Coefficient disk',disk);

// Check the coefficient motion itself before asking which paths pass
// or which of their deposits survive the horizon and the colour scale.
const gcd=(a,b)=>b?gcd(b,a%b):a;
const period=current.lanes.reduce((t,{length:l})=>t/gcd(t,l)*l,1);
assert.equal(period,91400112);
function difference({x,y,length}) {
  for(let i=0;i<length/2;i++) {
    assert.equal(x[i+1]-x[i],x[i+length/2]-x[i+1+length/2]);
    assert.equal(y[i+1]-y[i],y[i+length/2]-y[i+1+length/2]);
  }
  return {dx:x.slice(1).map((v,i)=>v-x[i]),dy:y.slice(1).map((v,i)=>v-y[i]),length};
}
function checkPeriod() {
  const [p,q,r]=current.lanes.map(difference);
  let i=0,j=0,k=0,x=a-weights(LAST-1)[0],y=0,low=Infinity,high=0,turn=-Infinity;
  for (let n=0;n<period;n++) {
    const u=p.dx[i]+q.dx[j]+r.dx[k], v=p.dy[i]+q.dy[j]+r.dy[k];
    if (x*u+y*v<=0) throw Error('The coefficient step doubled back at '+n);
    if (n) turn=Math.max(turn,x*v-y*u);
    low=Math.min(low,u*u+v*v);
    high=Math.max(high,u*u+v*v);
    x=u; y=v;
    if (++i===p.length)i=0;
    if (++j===q.length)j=0;
    if (++k===r.length)k=0;
  }
  assert.deepEqual([i,j,k],[0,0,0]);
  assert(x>0 && y>0 && turn<0); // including the turn across the joint return
  console.log({period,minimumSquaredStep:low,maximumSquaredStep:high});
}
checkPeriod();

const frame=opening(false), read=windowed(receiver(keys),57), wind=windowed(windingReceiver(),5);
const paper=()=>ink.paper(315,174);
const moving=paper(), film=ink.shutter(moving,frame,read,wind,Infinity);
const reference=paper(), check=ink.shutter(reference,frame,receiver(keys),windingReceiver(),Infinity);
function printed(s) {
  const rgba=new Uint8ClampedArray(s.data.length*4);
  ink.develop(s,rgba,false,undefined,1/16);
  return rgba;
}
function compare(next) {
  film.show(next);
  const first=Math.floor(next), part=next-first;
  check.show(first);
  const expected=reference.data.slice();
  let hits=reference.hits;
  if (part) {
    check.show(first+1);
    hits+=part*(reference.hits-hits);
    for(let i=0;i<expected.length;i++) expected[i]+=part*(reference.data[i]-expected[i]);
  }
  assert.equal(moving.count,456);
  assert.equal(moving.hits,hits);
  assert.deepEqual(moving.data,expected);
  assert.deepEqual(printed(moving),printed({...reference,data:expected}));
}
for (const start of [198,226,255,715,1027,1271,12000,LAST+period-2]) {
  for (let i=0;i<4;i++) for (const f of [0,85/256,171/256]) compare(start+i+f);
}
for (const n of [255,256,12000]) {
  assert.deepEqual(read(n),read(n+period));
  assert.deepEqual(wind(n),wind(n+period));
}
assert.notDeepEqual(read(256),read(254));
assert.notDeepEqual(wind(256),wind(254));
console.log('The moving shutter agrees with whole exposures, including the return.');
