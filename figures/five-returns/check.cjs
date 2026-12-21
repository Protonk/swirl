'use strict';
const assert=require('node:assert/strict');
const R=require('./returns.js');

for(const n of [4,5]) {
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
  assert.equal(swept.size,n===4?12:52);
  assert.equal(strict.length,n===4?12:2);
  if(n===5) assert.deepEqual(strict,[Array(n).fill(0),Array(n).fill(6)]);

  const section=R.section(n);
  assert.equal(section.arcs.length,n===4?2:10);
  for(let k=0;k<n;k++) for(const sign of [1,-1]) {
    const w=R.row(n,sign,k).join(',');
    assert.equal(section.arcs[section.place(k,sign)],w);
  }
  console.log(n,'strict',strict.length,'at most one exception',swept.size,'arcs',section.arcs.length);
  for(const dial of [12,60,120]) {
    const classes=new Map();
    for(let s=0;s<dial;s++) {
      const fixed=(2*s)%dial===0;
      const lap=fixed?1:n===4?2:5;
      assert.equal(R.period(n,s,dial),lap);
      for(let k=0;k<n;k++) {
        const w=R.row(n,s,k,dial);
        const key=n===4 ? w[0] : fixed ? s : k+':'+s;
        if(classes.has(key))assert.deepEqual(w,classes.get(key));
        classes.set(key,w);
        assert.equal(R.breaks(w,dial).length,n===4||fixed?0:1);
        if(n===4)assert.deepEqual(w,R.row(4,k%2?-s:s,0,dial));
      }
    }
    assert.equal(new Set([...classes.values()].map(w=>w.join(','))).size,classes.size);
    assert.equal(classes.size,n===4?dial:2+n*(dial-2));
  }

  // These are numerical checks of display coordinates only.
  let error=0;
  for(let q=0;q<120;q++) for(let j=0;j<40*n;j++) {
    const t=j/40,s=q/10,dials=R.pose(n,t,s);
    const z=R.measure(dials.slice().reverse());
    const u=R.tau*s/12, b=2*R.tau*t/n;
    error=Math.max(error,Math.abs(z.x-Math.sin(u)*Math.cos(b)),
      Math.abs(z.y-Math.sin(u)*Math.sin(b)),Math.abs(z.z-Math.cos(u)));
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

// Exhaust all possible signs of the areas of triples. Necessary identities
// suffice for an upper bound. The sample point sets realise every outcome.
for(const n of [4,5]){
  const points=Array.from({length:n},(_,i)=>i), triples=[];
  for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)for(let k=j+1;k<n;k++)triples.push([i,j,k].join(''));
  const results=new Map();
  const mixed=xs=>Math.min(...xs)<0 && Math.max(...xs)>0;
  for(let mask=0;mask<2**triples.length;mask++){
    function sign(i,j,k){
      const abc=[i,j,k].sort((a,b)=>a-b).join('');
      const s=mask&(1<<triples.indexOf(abc))?1:-1;
      return ((i>j)+(i>k)+(j>k))%2?-s:s;
    }
    const four=[];
    for(const a of points)for(const b of points)for(const c of points)for(const d of points)
      if(a<b&&b<c&&c<d)four.push([a,b,c,d]);
    // Expansion of a determinant with two equal columns of ones.
    if(!four.every(([a,b,c,d])=>mixed([sign(b,c,d),-sign(a,c,d),sign(a,b,d),-sign(a,b,c)])))continue;
    const order=[];
    for(const i of points){
      const neighbours=points.filter(x=>x!==i), [a,b,c,d]=neighbours;
      if(n===5 && !mixed([sign(i,a,b)*sign(i,c,d),-sign(i,a,c)*sign(i,b,d),sign(i,a,d)*sign(i,b,c)]))break;
      // Use ray ia as angular zero. On each open half turn the determinant
      // orders the rays. Check every ordered pair after sorting.
      const halves=[1,-1].map(s=>neighbours.slice(1).filter(x=>sign(i,a,x)===s)
        .sort((x,y)=>sign(i,y,x)));
      if(halves.some(h=>h.some((x,r)=>h.slice(r+1).some(y=>sign(i,x,y)!==1))))break;
      order.push([a,...halves[0],...halves[1]]);
    }
    if(order.length<n)continue;
    let hull=0;
    for(const i of points)for(const j of points)if(i<j&&
      !mixed(points.filter(k=>k!==i&&k!==j).map(k=>sign(i,j,k))))hull++;
    const map=Roads.complete(order,()=>-1);
    assert.ok(hull>=3&&hull<=n);
    const expected=n===4?(hull===3?[4,4,4]:[6,6]):(hull===3?[10,10]:[20]);
    assert.deepEqual(map.faces.map(f=>f.length),expected);
    assert.equal(map.orientable,false);
    const key=hull+' on hull, faces '+map.faces.map(f=>f.length).sort((a,b)=>a-b).join('+');
    results.set(key,(results.get(key)||0)+1);
  }
  assert.equal(results.size,n===4?2:3);
  console.log(n,'points',results);
}
