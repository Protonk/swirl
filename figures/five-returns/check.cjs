'use strict';
const assert=require('node:assert/strict');
const R=require('./returns.js');

for(const n of [4,5,6]) {
  const even=n%2===0;
  // Independently enumerate every word of n whole dial readings.
  const permitted=new Set(), strict=[];
  for(let code=0;code<12**n;code++){
    let m=code;
    const w=Array.from({length:n},()=>{const x=m%12; m=Math.floor(m/12); return x});
    const misses=R.breaks(w).length;
    if(misses===0) strict.push(w);
    if(misses<=1) permitted.add(w.join(','));
  }
  const swept=new Set();
  for(let s=0;s<12;s++) for(let k=0;k<n;k++)swept.add(R.row(n,s,k).join(','));
  assert.deepEqual(swept,permitted);
  assert.equal(swept.size,even?12:52);
  assert.equal(strict.length,even?12:2);
  if(n===5) assert.deepEqual(strict,[Array(n).fill(0),Array(n).fill(6)]);

  const section=R.section(n);
  assert.equal(section.arcs.length,even?2:10);
  for(let k=0;k<n;k++) for(const sign of [1,-1]) {
    const w=R.row(n,sign,k).join(',');
    assert.equal(section.arcs[section.place(k,sign)],w);
  }
  console.log(n,'strict',strict.length,'at most one exception',swept.size,'arcs',section.arcs.length);
  for(const dial of [12,60,120]) {
    const classes=new Map();
    for(let s=0;s<dial;s++) {
      const fixed=(2*s)%dial===0;
      const lap=fixed?1:even?2:5;
      assert.equal(R.period(n,s,dial),lap);
      for(let k=0;k<n;k++) {
        const w=R.row(n,s,k,dial);
        const key=even ? w[0] : fixed ? s : k+':'+s;
        if(classes.has(key))assert.deepEqual(w,classes.get(key));
        classes.set(key,w);
        assert.equal(R.breaks(w,dial).length,even||fixed?0:1);
        if(even)assert.deepEqual(w,R.row(n,k%2?-s:s,0,dial));
      }
    }
    assert.equal(new Set([...classes.values()].map(w=>w.join(','))).size,classes.size);
    assert.equal(classes.size,even?dial:2+n*(dial-2));
  }

  // These are numerical checks of display coordinates only.
  let error=0;
  for(let q=0;q<120;q++) for(let j=0;j<40*n;j++) {
    const t=j/40,s=q/10,dials=R.pose(n,t,s);
    const z=R.measure(dials.slice().reverse());
    const u=R.tau*s/12, b=(n===6?3:2)*R.tau*t/n;
    error=Math.max(error,Math.abs(z.x-Math.sin(u)*Math.cos(b)),
      Math.abs(z.y-Math.sin(u)*Math.sin(b)),Math.abs(z.z-Math.cos(u)));
    if(n===6){
      const old=R.measure(dials,true);
      assert.ok(Math.hypot(old.x,old.y)<1e-12);
    }
  }
  assert.ok(error<1e-12);
  console.log(n,'window at 2',Array.from({length:n+1},(_,k)=>R.row(n,2,k)[0]),'drawing error',error);
}

// Every pair of vertices has one assigned arc. In one page, two arcs
// cross internally precisely when their endpoints strictly interleave.
const pairs=new Set(), pages=R.roads();
assert.equal(pages.length,10);
for(const page of pages) {
  assert.equal(page.length,19);
  for(const [i,j] of page) {
    assert.ok(0<=i&&i<j&&j<20);
    pairs.add(i+','+j);
    for(const [a,b] of page) assert.ok(!(i<a&&a<j&&j<b));
  }
}
assert.equal(pairs.size,190);
console.log('20 vertices, 190 distinct pairs. No interleaving within any of the ten pages.');

// Independent checks of the second experiment. Walk all flags, inspect
// the corners at every station, and test all choices of a local frame.
const Roads=require('./roads.js');
function checkMap(m,lengths,chi,orientable=false) {
  const {n,e,transport,faces,order}=m;
  assert.deepEqual(faces.map(f=>f.length).sort((a,b)=>a-b),lengths);
  assert.equal(m.chi,chi);
  const flags=new Set(), sides=new Map(), corners=new Set();
  const pair=(i,j)=>[Math.min(i,j),Math.max(i,j)].join(':');
  for(let i=0;i<n;i++){
    assert.equal(order[i].length,n-1);
    assert.equal(new Set(order[i]).size,n-1);
    assert.ok(!order[i].includes(i));
    for(let j=0;j<n;j++)if(i!==j) {
      assert.ok(order[i].includes(j));
      assert.equal(transport[i][j],transport[j][i]);
      assert.equal(Math.abs(transport[i][j]),1);
    }
  }
  for(const f of faces)for(let k=0;k<f.length;k++){
    const [a,b,s]=f[k], [x,c,t]=f[(k+1)%f.length];
    assert.equal(b,x);assert.equal(t,s*transport[b][c]);
    const word=order[b],i=word.indexOf(a),j=word.indexOf(c);
    assert.equal((j-i+n-1)%(n-1),s===1?1:n-2);
    flags.add([a,b,s].join());
    flags.add([b,a,-s*transport[a][b]].join());
    sides.set(pair(a,b),1+(sides.get(pair(a,b))||0));
    corners.add(b+'/'+pair(a,c));
  }
  assert.equal(flags.size,4*e);
  assert.equal(sides.size,e);
  assert.ok([...sides.values()].every(x=>x===2));
  assert.equal(corners.size,2*e);
  let frames=0;
  for(let mask=0;mask<2**n;mask++){
    if(transport.every((r,i)=>r.every((v,j)=>i===j||v===1-2*(((mask>>i)^(mask>>j))&1))))frames++;
  }
  assert.equal(frames,orientable?2:0);
  assert.equal(m.orientable,orientable);
  console.log(n,'stations',e,'roads',faces.length,'faces, chi',m.chi,orientable?'orientable':'nonorientable');
}
const four=Roads.convex(4),five=Roads.convex(5);
checkMap(four,[6,6],0);
checkMap(Roads.convex(4,1),[4,8],0,true);
const triangle=Roads.plane(Roads.inside.slice(0,4));
assert.equal(triangle.hull,3);
checkMap(triangle,[4,4,4],1);
checkMap(Roads.complete(triangle.order,()=>1),[3,3,3,3],2,true);
checkMap(five,[20],-4);
checkMap(Roads.plane([[0,0],[5,0],[7,4],[4,8],[0,5]]),[20],-4);
checkMap(Roads.plane([[0,0],[6,0],[6,5],[0,5],[2,1]]),[20],-4);
checkMap(Roads.plane(Roads.inside),[10,10],-3);
assert.deepEqual(four.faces.map(f=>Roads.walk(f).join('')),['0120320','0132130']);
const journey=Roads.walk(five.faces[0]);
for(let i=0;i<20;i++)assert.equal((journey[i+1]-journey[i]+5)%5,[1,1,3,3][i%4]);
const nineA=Roads.nine(false),nineB=Roads.nine(true);
checkMap(nineA,Array(24).fill(3),-3);
checkMap(nineB,[...Array(22).fill(3),6],-4);
assert.deepEqual(nineA.order,nineB.order);
for(let i=0;i<9;i++)for(let j=i+1;j<9;j++)
  assert.equal(nineA.transport[i][j]!==nineB.transport[i][j],i===0&&j===1);
for(const m of [four,five,Roads.plane(Roads.inside),nineA,nineB])
  console.log(m.faces.map(f=>Roads.walk(f).join('')).join('  '));

// One placement per attainable pair of hull size and walk lengths.
const six=[
  [6,[10,10,10]], [5,[8,22]], [5,[30]],
  [3,[6,12,12]], [4,[6,24]],
  [4,[6,12,12]], [4,[14,16]], [4,[30]], [3,[6,6,18]], [3,[30]]
];
const drawings=Roads.six.map(Roads.plane);
assert.equal(drawings.length,six.length);
for(const [i,[hull,lengths]] of six.entries()){
  assert.equal(drawings[i].hull,hull);
  checkMap(drawings[i],lengths,lengths.length-9);
}
const [hex,above,below,inside,outside]=drawings;
assert.deepEqual(hex.faces.map(f=>Roads.walk(f).join('')),['01203543520','01524324150','03123140540']);
assert.deepEqual(above.faces.map(f=>Roads.walk(f).join('')),['01203540152432415043520','031231450']);
assert.equal(Roads.walk(below.faces[0]).join(''),'0120354104152432450312315043520');
assert.throws(()=>Roads.plane([...Roads.six[0].slice(0,5),[5,0]]),/Three points/);
assert.deepEqual(inside.faces[0],outside.faces[0]);
assert.equal(Roads.walk(inside.faces[0]).join(''),'0123450');
assert.deepEqual(inside.faces[1].slice(0,7),outside.faces[1].slice(0,7));
assert.deepEqual(inside.next([2,0,-1]),[0,4,1]);
assert.deepEqual(outside.next([2,0,-1]),[0,5,1]);
function changedOrders(a,b){
  const rotate=r=>{
    const i=r.indexOf(Math.min(...r));
    return r.slice(i).concat(r.slice(0,i)).join();
  };
  const changed=[];
  for(const [i,r] of a.order.entries())if(rotate(r)!==rotate(b.order[i]))changed.push(i);
  return changed;
}
assert.deepEqual(changedOrders(above,below),[1,4]);
assert.deepEqual(changedOrders(inside,outside),[0,4]);
function crossedTriples(p,q){
  const changed=[];
  for(let i=0;i<6;i++)for(let j=i+1;j<6;j++)for(let k=j+1;k<6;k++){
    const side=ps=>{
      const [x,y]=ps[i],[u,v]=ps[j],[a,b]=ps[k];
      return Math.sign((u-x)*(b-y)-(v-y)*(a-x));
    };
    if(side(p)!==side(q))changed.push([i,j,k]);
  }
  return changed;
}
assert.deepEqual(crossedTriples(Roads.six[1],Roads.six[2]),[[1,4,5]]);
assert.deepEqual(crossedTriples(Roads.six[3],Roads.six[4]),[[0,2,4]]);

const tenA=Roads.witness(-6),tenB=Roads.witness(-7),eleven=Roads.witness(-8);
checkMap(tenA,[...Array(28).fill(3),6],-6);
checkMap(tenB,[...Array(27).fill(3),9],-7);
checkMap(eleven,[...Array(35).fill(3),5],-8);
assert.deepEqual(tenA.order,tenB.order);
for(let i=0;i<10;i++)for(let j=i+1;j<10;j++)
  assert.equal(tenA.transport[i][j]!==tenB.transport[i][j],i===0&&j===2);
assert.deepEqual(Roads.walk(eleven.faces.find(f=>f.length===5)),[1,3,5,7,9,1]);

for(let n=4;n<=60;n++){
  const m=Roads.convex(n);
  assert.equal(m.faces.length,n%2?1:n/2);
  assert.equal(2-m.chi,(n-2)*Math.floor((n-1)/2));
  for(const face of m.faces){
    assert.equal(face.length,n%2?n*(n-1):2*(n-1));
    for(let t=face[0][2]===1?0:1;t<face.length;t+=2){
      const [i,j]=face[t], [u,v]=face[(t+2)%face.length];
      const d=(j-i+n)%n;
      assert.equal((u-i+n)%n,d===1?2:1);
      assert.equal((v-u+n)%n,1+(d-3+n-1)%(n-1));
    }
  }
}
console.log('Convex placements from 4 to 60 stations agree with the two-step rule.');

// Exhaust all possible signs of the areas of triples. Necessary identities
// suffice for an upper bound. The sample point sets realise every outcome.
const cases={4:[[4,[6,6]],[3,[4,4,4]]],5:[[5,[20]],[4,[20]],[3,[10,10]]],6:six};
for(const n of [4,5,6]){
  const points=Array.from({length:n},(_,i)=>i);
  const index=points.map(()=>points.map(()=>[]));
  let triples=0;
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++){
    const bit=1<<triples++;
    index[i][j][k]=index[j][k][i]=index[k][i][j]=bit;
    index[j][i][k]=index[i][k][j]=index[k][j][i]=-bit;
  }
  let mask;
  const sign=(i,j,k)=>{
    const bit=index[i][j][k];
    return (mask&Math.abs(bit))?Math.sign(bit):-Math.sign(bit);
  };
  const tests=[];
  for(let a=0;a<n;a++)for(let b=a+1;b<n;b++)for(let c=b+1;c<n;c++)for(let d=c+1;d<n;d++){
    // Expansion of a determinant with two equal columns of ones.
    tests.push(()=>{
      const s=sign(b,c,d);
      return s!==-sign(a,c,d)||s!==sign(a,b,d)||s!==-sign(a,b,c);
    });
    // Products of determinants for every four rays from every other pivot.
    for(const i of points)if(![a,b,c,d].includes(i))tests.push(()=>{
      const s=sign(i,a,b)*sign(i,c,d);
      return s!==-sign(i,a,c)*sign(i,b,d)||s!==sign(i,a,d)*sign(i,b,c);
    });
  }
  const results=new Map();
  const key=(hull,lengths)=>hull+' on hull, faces '+lengths.join('+');
  for(mask=0;mask<2**triples;mask++){
    if(!tests.every(test=>test()))continue;
    const order=[];
    for(const i of points){
      const neighbours=points.filter(x=>x!==i), a=neighbours[0];
      // Use ray ia as angular zero. On each open half turn the determinant
      // orders the rays. Check every ordered pair after sorting.
      const halves=[1,-1].map(s=>neighbours.slice(1).filter(x=>sign(i,a,x)===s)
        .sort((x,y)=>sign(i,y,x)));
      if(halves.some(h=>h.some((x,r)=>h.slice(r+1).some(y=>sign(i,x,y)!==1))))break;
      order.push([a,...halves[0],...halves[1]]);
    }
    if(order.length<n)continue;
    let hull=0;
    for(const i of points)for(const j of points)if(i<j){
      const sides=points.filter(k=>k!==i&&k!==j).map(k=>sign(i,j,k));
      if(sides.every(x=>x===sides[0]))hull++;
    }
    const map=Roads.complete(order,()=>-1);
    assert.equal(map.orientable,false);
    const id=key(hull,map.faces.map(f=>f.length).sort((a,b)=>a-b));
    results.set(id,(results.get(id)||0)+1);
  }
  assert.deepEqual(new Set(results.keys()),new Set(cases[n].map(([h,l])=>key(h,l))));
  console.log(n,'points',results);
}
