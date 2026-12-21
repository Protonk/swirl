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
  function nine(change){
    const V=range(9), p=[0,1,3,2,4,8,7,6,5];
    const A=(i,j)=>3*((6-Math.floor(i/3)-Math.floor(j/3))%3)+(6-i%3-j%3)%3;
    const B=(i,j)=>p[A(p.indexOf(i),p.indexOf(j))];
    const order=V.map(i=>{
      const ring=[i===0?1:0];
      for(let k=0;k<7;k++)ring.push((k%2?B:A)(i,ring[k]));
      if(new Set(ring).size!==8||B(i,ring[7])!==ring[0])throw Error('Broken link');
      return ring;
    });
    const sense=(i,j)=>order[i].indexOf(j)%2?-1:1;
    return complete(order,(i,j)=>(change && i+j===1 ? 1:-1)*sense(i,j)*sense(j,i));
  }
  const walk=face=>face.map(([i])=>i).concat(face[0][0]);
  const inside=[[0,0],[8,0],[1,9],[2,2],[4,2]];
  return {complete,convex,plane,nine,walk,inside};
})();
if(typeof module!=='undefined')module.exports=Roads;
