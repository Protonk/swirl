// A flag [i, j, s] means arrival from i at j with turning sense s.
// Each road has one sign, used in both directions. All decisions are discrete.
const Roads=(()=>{
  'use strict';
  const range=n=>Array.from({length:n},(_,i)=>i);
  function complete(order,sign){
    const n=order.length;
    const transport=range(n).map(i=>range(n).map(j=>i===j?0:sign(i,j)));
    const next=([i,j,s])=>{
      const ring=order[j], at=ring.indexOf(i);
      const k=ring[(at+s+ring.length)%ring.length];
      return [j,k,s*transport[j][k]];
    };
    const reverse=([i,j,s])=>[j,i,-s*transport[i][j]];
    // Each boundary is read twice, once in each direction.
    const faces=[], used=new Set();
    for(let i=0;i<n;i++)for(let j=0;j<n;j++)if(i!==j)for(const s of [1,-1]){
      const start=[i,j,s];
      if(used.has(start.join()))continue;
      const face=[];
      let flag=start;
      do{
        if(used.has(flag.join()))throw Error('A boundary closed on the wrong flag');
        face.push(flag);
        used.add(flag.join());used.add(reverse(flag).join());
        flag=next(flag);
      }while(flag.join()!==start.join());
      faces.push(face);
    }
    // A consistent frame at 0 forces a frame at every other vertex.
    const frame=range(n).map(i=>i===0?1:transport[0][i]);
    const orientable=frame.every((a,i)=>frame.every((b,j)=>i===j||a*b===transport[i][j]));
    const e=n*(n-1)/2, chi=n-e+faces.length;
    return {n,e,chi,orientable,faces,order,transport,next,reverse};
  }

  function convex(n,sign=-1){
    // On the boundary of a convex polygon the radial order at j is
    // the order around the polygon with j itself omitted.
    return complete(range(n).map(j=>range(n).filter(i=>i!==j)),()=>sign);
  }
  function plane(points){
    // Sort integer vectors by half-plane and determinant. A ray crossing
    // in the picture does not give the traveller another station.
    const order=points.map(([x,y],j)=>{
      const rays=points.map(([a,b],i)=>({i,x:a-x,y:b-y})).filter(v=>v.i!==j);
      const half=v=>Number(v.y<0 || v.y===0&&v.x<0);
      const det=(a,b)=>a.x*b.y-a.y*b.x;
      for(const a of rays)for(const b of rays)
        if(a!==b&&det(a,b)===0)throw Error('Three points on a line');
      return rays.sort((a,b)=>half(a)-half(b)||det(b,a)).map(v=>v.i);
    });
    const map=complete(order,()=>-1);
    // A directed support line has every other point strictly to its left.
    map.hull=0;
    for(const [x,y] of points)for(const [a,b] of points) {
      if(a===x&&b===y)continue;
      if(points.every(([u,v])=>(a-x)*(v-y) >= (b-y)*(u-x)))map.hull++;
    }
    return map;
  }

  // Two copies of the nine-point affine plane, with the second relabelled.
  // For each pair, the third point on the line is -u-v in each coordinate.
  function nineRings(){
    const V=range(9), p=[0,1,3,2,4,8,7,6,5];
    const A=(i,j)=>3*((6-Math.floor(i/3)-Math.floor(j/3))%3)+(6-i%3-j%3)%3;
    const B=(i,j)=>p[A(p.indexOf(i),p.indexOf(j))];
    return V.map(i=>{
      const ring=[i===0?1:0];
      for(let k=0;k<7;k++)ring.push((k%2?B:A)(i,ring[k]));
      if(new Set(ring).size!==8||B(i,ring[7])!==ring[0])throw Error('Broken link');
      return ring;
    });
  }
  function nine(change){
    const order=nineRings();
    const sense=(i,j)=>order[i].indexOf(j)%2?-1:1;
    return complete(order,(i,j)=>(change && i+j===1 ? 1:-1)*sense(i,j)*sense(j,i));
  }
  // Two crossings. Each comparison moves just one station.
  const pentagon=[[0,10],[-10,0],[-6,-9],[6,-9],[10,0]];
  const sameWalk=y=>[[-13,-9],[-7,-2],[3,y],[0,2],[13,-9],[0,11]];
  const quad=[[-11,10],[-12,-10],[12,-10],[11,10]];
  const triangle=[[0,11],[-13,-10],[13,-10]];
  const six=[
    [...pentagon,[5,8]], [...pentagon,[5,2]], [...pentagon,[5,-2]],
    sameWalk(-7), sameWalk(-11),
    [...quad,[-1,-6],[0,6]], [...quad,[0,-3],[-8,-3]], [...quad,[0,-7],[8,0]],
    [...triangle,[5,-6],[0,3],[-4,-6]],
    [...triangle,[-4,-1],[0,-7],[4,0]]
  ];

  // Recover signed turns from a list of polygons. At j each corner i,j,k
  // joins i to k in the link of j. Walk that link to read the local order.
  function fromPolygons(n,words,changes){
    const polygons=words.split(/\s+/).map(w=>Array.from(w,c=>parseInt(c,11)));
    const links=range(n).map(()=>range(n).map(()=>[]));
    for(const f of polygons)for(const [p,j] of f.entries()){
      const i=f.at(p-1), k=f[(p+1)%f.length];
      links[j][i].push(k);links[j][k].push(i);
    }
    const order=links.map((adj,j)=>{
      const start=j===0?1:0, ring=[];
      let i=start;
      do{
        if(i===j||ring.includes(i)||adj[i].length!==2)throw Error('Broken link');
        const next=adj[i].find(k=>k!==ring.at(-1));
        ring.push(i);i=next;
      }while(i!==start);
      if(ring.length!==n-1)throw Error('Separate links at one station');
      return ring;
    });
    const signs=range(n).map(()=>[]);
    for(const f of polygons){
      const turns=f.map((j,p)=>{
        const r=order[j], a=r.indexOf(f.at(p-1));
        return r[(a+1)%r.length]===f[(p+1)%f.length]?1:-1;
      });
      for(const [p,j] of f.entries()){
        const i=f.at(p-1), sign=turns.at(p-1)*turns[p];
        if(signs[i][j]&&signs[i][j]!==sign)throw Error('Inconsistent road');
        signs[i][j]=signs[j][i]=sign;
      }
    }
    for(const [i,j] of changes)signs[i][j]=signs[j][i]=-signs[i][j];
    return complete(order,(i,j)=>signs[i][j]);
  }
  // Examples for the colour question, constructed independently of the
  // six-point drawings. A denotes the eleventh station, numbered 10.
  const ten='012 023 034 045 056 067 078 089 091 124 139 135 146 157 168 '+
    '178 356 579 458 258 259 489 238 247 267 269 368 347 379 469';
  const eleven='012 023 034 045 056 067 078 089 09A 0A1 13579 134 129 '+
    '146 156 157 178 18A 358 237 247 479 37A 67A 39A 368 369 26A 268 '+
    '469 248 259 25A 45A 48A 589';
  function witness(chi){
    if(chi===-8)return fromPolygons(11,eleven,[]);
    if(chi===-6||chi===-7)return fromPolygons(10,ten,chi===-6?[[0,1]]:[[0,1],[0,2]]);
    throw Error('Expected a six-point surface');
  }
  const walk=face=>face.map(([i])=>i).concat(face[0][0]);
  const inside=[[0,0],[8,0],[1,9],[2,2],[4,2]];
  return {complete,convex,plane,nineRings,nine,walk,inside,six,witness};
})();
if(typeof module!=='undefined')module.exports=Roads;
