// Run with node check.cjs, no packages or browser required.
const assert = require('node:assert/strict');
const sky = require('./flow.js');
const roads = require('./roads.js');
const star = require('./star.js');
const ink = require('./ink.js');
const {at, seats, sub, unit, dot, camera, triad} = sky;
const stops = Array.from({length:256}, (_,n)=>n);

const sight=(n,s)=>sub(at(n,sky.hands[s]),at(n,seats[s]));
const clock=stops.map(n=>sky.tick(sight(n,0)));

function clocks(seat,relay) {
  const a=seats[seat], b=sky.hands[seat], m=roads.relay(a,b);
  assert.deepEqual(m,roads.relay(b,a));
  return [false,true].map(back=>stops.map(n=>{
    assert(roads.open(n,a,m,b) && roads.open(n,b,m,a));
    const target=relay?m:back?a:b;
    return sky.face(sub(at(n,target),at(n,back?b:a)),back);
  }));
}
const direct=clocks(0,false), relay=clocks(0,true);
assert.deepEqual(direct,clocks(2,false));
assert.deepEqual(relay,clocks(2,true));
if (process.argv.includes('--factors')) {
  console.log(JSON.stringify({
    clock,direct,relay, sines:Array.from(sky.sine),
    fineThreads:require('./field.js').flow.threads.map(({stride,sx,sy})=>[stride,sx,sy]),
    fineWeights:stops.map(require('./field.js').flow.weights),
    threads:sky.threads.map(({stride,sx,sy})=>[stride,sx,sy]),
    weights:stops.map(sky.weights),
    seats:stops.map(n=>seats.map(s=>at(n,s)))
  }));
  return;
}

const axes=triad(0);
assert.deepEqual(relay[0].slice(57,59),[[27,-78],[27,-78]]);
assert.deepEqual(relay[1].slice(57,59),[[155,-59],[158,-59]]);
assert.equal(new Set(relay[0].map(String)).size,255);
assert.equal(new Set(relay[0].map((p,n)=>p+','+(relay[1][n][0]&1))).size,256);
for (const s of [0,2]) {
  const hand=sky.hands[s], mid=roads.relay(seats[s],hand);
  const senders=roads.senders(seats[s],mid,hand);
  assert.equal(senders.length,s===0?2:4);
  for (const source of senders) {
    assert.deepEqual(roads.relay(source,seats[s]),mid);
    assert(stops.every(n=>roads.open(n,seats[s],mid,source)));
  }
}
// One unit above and below zero after cancellation outside the safe
// integer range for products. A right angle itself closes the road.
const big=2**32;
assert(roads.passes(big,1,big,-big,1));
assert(!roads.passes(big,1,big,-big,0));
assert(!roads.passes(big,1,big,-big,-1));
assert.equal(new Set(clock).size,256);
for (const n of stops) {
  assert.deepEqual(triad(n),axes);
  assert.deepEqual(sight(n,0),sight(n,2));
  const {dx,dy}=sky.plate(n);
  const [a,b]=sky.weights(n);
  for(let i=0;i<sky.N;i++) {
    for (const offset of [0,sky.N/4]) {
      const d = offset?dy[i]:dx[i];
      const previous=(offset?dy:dx)[(i+sky.N-1)%sky.N];
      assert(Math.abs(d-previous)<=3*sky.PITCH);
      const exact = a*sky.sine[(i+offset)%sky.N]+b*sky.sine[(2*i+offset)%sky.N];
      assert(Number.isSafeInteger(exact));
      const residual=exact-d*2**24;
      assert(residual>=-(2**23) && residual<2**23);
    }
  }
  for (const address of seats) {
    const {sx,sy,stride}=sky.threads[address.thread], h=address.j*stride;
    const l=(sky.PHASE+h)&65535;
    assert.deepEqual(at(n,address),[sx*h+dx[l],sy*h+dy[l],(sky.PHASE+h)*sky.PITCH]);
  }
}
assert.throws(()=>at(256,seats[0]));
assert.throws(()=>at(0,{thread:12,j:0}));

// The crossing is obtained from the guides. Use the other eye only to
// check the result. One plate doesn't give a unique intersection.
const pole=star.opening().axes[2];
const [left,right]=star.eyes;
assert.equal(roads.relay(left,right),null);
assert.equal(roads.relay(right,left),null);
for(const eye of star.eyes) {
  for(const n of stops) {
    const delta=sub(at(n,right),at(n,left));
    assert.deepEqual(delta,[-2603*9*2048,486*9*2048,0]);
    assert(dot(unit(delta),pole)>1-1e-14);
    for(const road of ['relay','direct']) {
      const pairs=star.sights(eye,road,n);
      assert(pairs.flat().every(Boolean));
      const cross=star.bearing(pairs);
      if (!n) assert.equal(cross,null);
      else assert(dot(cross,pole)>1-1e-14);
      for(const pair of pairs) {
        const frame=star.opening().axes;
        const [[x,y],[u,v]]=pair.map(ray=>{
          const point=ink.project(frame,ray,true);
          assert(dot(ink.direction(frame,...point,true),unit(ray))>1-1e-13);
          return point;
        });
        assert(Math.abs(x*v-y*u)<1e-12);
      }
    }
  }
}

// In the narrow plate the centre pixel can receive a share only within
// sqrt(2)/(1536 * zoom) of the pole, less than 1/240 even at zoom 0.23.
// The sine of the angle is no larger. Every last leg ends at a real
// mark, so it suffices to check the full set of direct bearings.
for (const eye of star.eyes) {
  const positions=stops.map(n=>at(n,eye)), [ex,ey]=positions[0];
  const aim=sub(at(0,right),at(0,left)).map(BigInt);
  for(const [thread,t] of sky.threads.entries()) {
    for(let j=-sky.END;j<=sky.END;j++) {
      if (!j || (eye.thread===thread && eye.j===j)) continue;
      const h=j*t.stride, dz=Math.abs(h-roads.height(eye))*sky.PITCH;
      // Each horizontal component can shift by at most 3*dz relative
      // to the eye, by the adjacent-height check above. dz is transverse.
      const upper=Math.abs(h*t.sx-ex)+Math.abs(h*t.sy-ey)+7*dz;
      if (240*dz>=upper) continue;
      if (eye===left && thread===right.thread && j===right.j) continue;
      for(const n of stops) {
        const v=sub(at(n,{thread,j}),positions[n]).map(BigInt);
        if (dot(aim,v)<=0n) continue;
        const perp=sky.cross(aim,v);
        assert(240n**2n*dot(perp,perp)>dot(aim,aim)*dot(v,v));
      }
    }
  }
}
console.log('Two guide pairs, both seats, both instruments. Only the other eye can reach the central pixel.');

// The same input can be read from the first or last leg of a real path.
// Recover each row without a date, checking both the route and rounding.
const passage=require('./passage.js').rows;
assert.equal(passage.length,stops.length);
assert.throws(()=>sky.recover([0,1]),/Unrecognised/);
const path=star.path(left,sky.joint);
assert.deepEqual(path.slice().reverse(),star.path(right,sky.joint));
const counts=[], lives=new Map();
for (const n of stops) {
  const {points,turns}=star.trace(n,path);
  assert(turns.every(Boolean));
  for(const [i,j] of [[1,0],[3,4]]) {
    const change=sub(sub(points[i],points[j]),sub(at(0,path[i]),at(0,path[j])));
    assert.deepEqual(change,[...passage[n],0]);
    assert.deepEqual(sky.recover(change.slice(0,2)),sky.weights(n));
  }
  const here=new Set();
  const key=(thread,j)=>thread*(2*sky.END+1)+j;
  const hits=star.light(left,n,(x,y,z,i,j)=>{
    const k=key(i,j);
    assert(!here.has(k));
    here.add(k);
    lives.set(k,(lives.get(k)||0)+1);
    if(i===sky.joint.thread && j===sky.joint.j)
      assert.deepEqual([x,y,z],sub(points[3],points[4]));
  });
  assert(here.has(key(sky.joint.thread,sky.joint.j)));
  assert.equal(hits,here.size);
  counts.push(hits);
  const back=star.light(right,n,(x,y,z,i,j)=>{
    assert(here.delete(key(i,j)));
    if(i===sky.joint.thread && j===sky.joint.j)
      assert.deepEqual([x,y,z],sub(points[1],points[0]));
  });
  assert.equal(back,hits);
  assert.equal(here.size,0);
}
assert.equal(Math.min(...counts),2386);
assert.equal(Math.max(...counts),3386);
assert.equal(counts[52],3370);
assert.equal(counts.reduce((s,x)=>s+x,0),783931);
assert.equal([...lives.values()].filter(k=>k===stops.length).length,919);
const hinge=star.path(left,{thread:10,j:1790});
assert.deepEqual(star.trace(51,hinge).turns,[true,false,true]);
assert.deepEqual(star.trace(52,hinge).turns,[true,true,true]);
console.log('One star, 783,931 paths counted over 256 readings. 919 stay open throughout, both ways.');

const view = {eye:seats[0],axes,zoom:1,track:null};
const mark = {thread:504,j:448};
const bearing=unit(sub(at(126,mark),at(126,view.eye)));
const tracked={...view,track:{address:mark,bearing,n:126}};
for (const n of stops) {
  const cam=camera(tracked,n);
  const ray=unit(sub(at(n,mark),cam.eye));
  for (let i=0;i<3;i++) assert(Math.abs(dot(axes[i],bearing)-dot(cam.axes[i],ray))<1e-12);
}

function expose(view, readings) {
  const sheet=ink.paper(537,359);
  for (const n of readings) ink.visit(sheet,view,n);
  const total=sheet.data.reduce((a,b)=>a+b,0);
  assert.equal(total, sheet.hits*65536);
  const copy=sheet.data.slice();
  const pixels=new Uint8ClampedArray(sheet.data.length*4);
  ink.develop(sheet,pixels);
  assert.deepEqual(copy, sheet.data);
  return {data:sheet.data,pixels,hits:sheet.hits};
}

// The micrometer sees a finer field before the wide plate rounds the
// deposit. Changing the roll or adding the inset must not create a star.
function checkGlass(eye,road,angle,zoom) {
  const v={...star.opening(),eye,road,zoom};
  v.axes=star.roll(v.axes,angle);
  const shot=ink.paper(672,398);
  shot.glass=ink.paper(103,103);
  const series=[0,42,52,96,255];
  for(const n of series) ink.visit(shot,v,n);
  const glass=shot.glass;
  assert.equal(glass.count,series.length);
  assert.equal(glass.data.reduce((s,t)=>s+t,0),glass.hits*65536);
  assert.equal(glass.data[glass.data.length>>1],
    eye===left && road==='direct' ? 65536*series.length : 0);
  const control=ink.paper(shot.width,shot.height);
  for(const n of series) ink.visit(control,{...v,star:false},n);
  assert.deepEqual(control.data,shot.data);
}
for (const eye of star.eyes) for(const road of ['relay','direct','source']) {
  checkGlass(eye,road,0,1);
  checkGlass(eye,road,-1.41,.23);
  checkGlass(eye,road,2.76,48);
}

const one={...star.opening(),road:'source'};
const oneStops=stops.slice(42,53);
const lit=expose(one,oneStops);
assert(lit.hits>0);
assert.deepEqual(lit,expose(one,oneStops.slice().reverse()));
assert.notDeepEqual(lit.data,expose({...one,eye:right},oneStops).data);
const available=expose({...one,road:'relay'},oneStops);
assert(lit.data.every((ink,i)=>ink<=available.data[i]));

const sequence=stops.slice(105,127);
let first;
for(const eye of [view,tracked]) {
  const a=expose(eye,sequence),b=expose(eye,sequence.slice().reverse());
  assert(a.hits>0);
  assert.deepEqual(a,b);
  if(!first) first=a;
  else assert.notDeepEqual(first.pixels,a.pixels);
}
const other=expose({...view,eye:seats[2]},sequence);
assert.notDeepEqual(first.pixels,other.pixels);

// Nothing has been supplied at the common crossing. The register must
// not manufacture a relay there, even for a collinear triple.
assert.equal(roads.relay(seats[0],{thread:198,j:-288}),null);
assert.equal(roads.relay(seats[0],seats[1]),null);
const source={thread:198,j:395}, mid={thread:461,j:1366};
assert.deepEqual(roads.relay(view.eye,source),mid);
assert(!roads.open(57,view.eye,mid,source));
assert(roads.open(58,view.eye,mid,source));
const through={...view,road:'relay'};
const routed=expose(through,sequence);
assert.deepEqual(routed,expose(through,sequence.slice().reverse()));
assert.notDeepEqual(first.data,routed.data);
assert(routed.hits>0);

// Aim at the opening relay. Test picking even when several reports arrive
// along one line. The selected contribution must have that same last leg.
const ray=unit(sub(at(58,mid),at(58,view.eye)));
const follow={...through,axes:sky.turn(axes,axes[2],ray),
  track:{address:source,relay:mid,bearing:ray,n:58}};
const sheet=ink.paper(537,359);
const hit={x:268,y:179,limit:1,count:0,nearest:Infinity};
ink.visit(sheet,follow,58,hit);
assert.equal(sheet.count,0);
assert.deepEqual(hit.relay,mid);
assert.deepEqual(roads.relay(view.eye,hit.address),mid);
assert(roads.open(58,view.eye,mid,hit.address));
for (const n of [57,58,131,255]) {
  const cam=camera(follow,n);
  assert(Math.abs(dot(cam.axes[2],unit(sub(at(n,mid),cam.eye)))-1)<1e-12);
}
assert.deepEqual(expose(follow,[57,58]),expose(follow,[58,57]));
console.log('Reciprocal roads, the clock collision, picking and the relay plates pass.');
console.log('All 256 displacement tables, fixed bearings, equal deposits and forward/reverse plates pass.');
console.log('537 × 359, readings 105–126. Visits in the first and rear seats:',first.hits,other.hits);

// Compare the two instruments before developing the same fixed field.
const opening=sky.opening(), original={...opening,road:'direct'};
const a=ink.paper(1440,900), b=ink.paper(1440,900);
for (let n=174;n<=228;n++) {
  ink.visit(a,original,n);
  ink.visit(b,opening,n);
}
let brighter=0, doubled=0, lost=0;
for (let i=0;i<a.data.length;i++) {
  const x=a.data[i], y=b.data[i];
  if (!x) assert.equal(y,0); // Every relay is itself a direct source.
  if (y>x) brighter++;
  if (x && y>=2*x) doubled++;
  if (x && !y) lost++;
}
assert(b.hits<a.hits && doubled>0 && lost>0);
console.log('1440 × 900, readings 174–228. Direct and by relay:',
            {direct:a.hits,relay:b.hits,brighter,doubled,lost});

// Re-aim from the denser fan's own four reports. Check the ordinary
// and winding roads separately before printing them on the same plate.
{
  const field=require('./field.js'), keys=require('./joints.js');
  const {flow,scope,routes}=field;
  const [eye,source]=scope.eyes;
  assert.equal(routes.relay(eye,source),null);
  const frame=field.opening(false), pole=frame[2];
  const path=scope.path(eye,flow.joint);
  const receive=field.receiver(keys);
  const sheet=ink.paper(1280,696), reverse=ink.paper(1280,696);
  const all=[];
  let legs=0,reports=0,low=0,high=0;
  assert.equal(keys.length,58642);
  assert(keys.every((k,i)=>!i || k>keys[i-1]));
  for (const n of stops) {
    assert.deepEqual(flow.weights(n),sky.weights(n));
    assert(scope.trace(n,path).turns.every(Boolean));
    const pairs=scope.sights(eye,'relay',n);
    assert(pairs.flat().every(Boolean));
    const aim=scope.bearing(pairs);
    if (n===0) assert.equal(aim,null);
    else assert(dot(aim,pole)>1-1e-14);
    assert(dot(unit(sub(flow.at(n,source),flow.at(n,eye))),pole)>1-1e-14);
    const rays=receive(n);
    all.push(rays);
    legs+=rays.length/4;
    for (let k=3;k<rays.length;k+=4) {
      assert(rays[k]>0 && rays[k-1]!==0);
      low=Math.min(low,rays[k-1]);
      high=Math.max(high,rays[k-1]);
      reports+=rays[k];
    }
    ink.expose(sheet,frame,rays);
  }
  assert.equal(legs,1185360);
  assert.equal(reports,4444183);
  assert.deepEqual([low,high],[-52805632,164872192]);
  assert.equal(sheet.hits,3579962);
  assert.equal(sheet.data.reduce((a,b)=>a+b,0),65536*sheet.hits);

  // Unfold each admitted path on one reading. Re-elect both relays
  // from their marks and check all three bends in integer arithmetic.
  const winding=routes.windings(eye,source), wind=field.windingReceiver(winding);
  assert.equal(winding.size,73370);
  const n=192, spool=new Map(), back=new Map();
  const outward=winding.visit(n,true,(x,y,z,thread,j)=>{
    const p={thread,j}, k=8*Math.sign(routes.height(p)-routes.height(eye));
    const l=routes.relay(eye,p), r=routes.relay(source,p,-k);
    const points=[eye,l,p,r,source].map((addr,i)=>{
      const v=flow.at(n,addr);
      if (i>=3) v[2]+=k*flow.UNIT;
      return v;
    });
    const legs=points.slice(1).map((v,i)=>sub(v,points[i]));
    assert.deepEqual(legs[0],[x,y,z]);
    for (let i=1;i<4;i++) assert(dot(legs[i-1].map(BigInt),legs[i].map(BigInt))>0n);
    back.set(thread+','+j,sub(points[3],points[4]));
    assert([64,128].includes(flow.threads[l.thread].stride));
    if (l.thread===2259 && l.j<0) spool.set(l.j,[x,y,z]);
  });
  assert.equal(back.size,outward);
  assert.equal(winding.visit(n,false,(x,y,z,i,j)=>{
    const key=i+','+j;
    assert.deepEqual(back.get(key),[x,y,z]);
    back.delete(key);
  }),outward);
  assert.equal(back.size,0);

  // A coil before projection. Order actual arrivals by mark on ONE
  // strand. Subtract the preparation slope from each bearing, clearing
  // the denominator. Check three turns around it on ONE reading.
  const {sx,sy}=flow.threads[2259], marks=[...spool.keys()].sort((a,b)=>a-b);
  assert.equal(marks.length,422);
  let previous, angle=0;
  const coil=ink.paper(1280,696), rays=[];
  for (const j of marks) {
    const [x,y,z]=spool.get(j), u=flow.PITCH*x-sx*z, v=flow.PITCH*y-sy*z;
    assert(Number.isSafeInteger(u) && Number.isSafeInteger(v) && (u || v));
    if (previous) {
      const [a,b]=previous, step=Math.atan2(a*v-b*u,a*u+b*v);
      assert(Math.abs(step)<.5);
      angle+=step;
    }
    previous=[u,v];
    rays.push(x,y,z,1);
  }
  const turns=angle/(2*Math.PI);
  assert(turns < -3.07 && turns > -3.09);
  ink.expose(coil,frame,rays);
  assert.equal(coil.hits,422);
  assert.equal(coil.data.reduce((a,b)=>a+b,0),65536*coil.hits);
  console.log('Reading 192, strand 2259. 422 distinct arriving bearings, turns',turns);

  // Take the whole trip without moving the telescope. Compare the running
  // sum with the long and short exposures made afresh at the same aim.
  const moving=ink.paper(257,141);
  const film=ink.shutter(moving,frame,n=>all[n],wind);
  assert.equal(film.last,200);
  assert.throws(()=>film.show(-1));
  assert.throws(()=>film.show(201));
  const samples=new Map();
  for (let i=0;i<=film.last;i++) {
    film.show(i);
    assert.equal(moving.count,8*49+4*16);
    if (i%50) continue;
    const fresh=ink.paper(257,141);
    for (let j=i;j<i+8;j++)
      for (let k=j;k<j+49;k++) ink.expose(fresh,frame,all[k]);
    for (let k=i+26;k<=i+29;k++) ink.expose(fresh,frame,wind(k),16);
    assert.equal(moving.hits,fresh.hits);
    assert.deepEqual(moving.data,fresh.data);
    const pixels=print(fresh);
    assert.deepEqual(print(moving),pixels);
    samples.set(i,{data:fresh.data,pixels});
  }
  assert.notDeepEqual(samples.get(0).pixels,samples.get(200).pixels);
  for (let i=film.last-1;i>=0;i--) {
    film.show(i);
    if (!samples.has(i)) continue;
    assert.deepEqual(moving.data,samples.get(i).data);
    assert.deepEqual(print(moving),samples.get(i).pixels);
  }
  console.log('Fixed aim, 201 exposures. Ink and pixels agree at five stops in both directions.');

  for (const rays of all.reverse()) {
    const singles=[];
    for (let i=0;i<rays.length;i+=4) {
      for (let j=0;j<rays[i+3];j++) singles.push(rays[i],rays[i+1],rays[i+2],1);
    }
    ink.expose(reverse,frame,singles);
  }
  assert.deepEqual(sheet.data,reverse.data);
  function print(s) {
    const pixels=new Uint8ClampedArray(s.data.length*4);
    ink.develop(s,pixels,false,undefined,1/16);
    return pixels;
  }
  assert.deepEqual(print(sheet),print(reverse));
  console.log('4,096 strands, 256 readings. Grouped and individual deposits and prints agree.',
              {reports,legs,visible:sheet.hits});
}
