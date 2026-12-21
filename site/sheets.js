// The circular order at a vertex of a convex polygon is the order around
// the rim with that vertex skipped. Only this order determines the walks.
const Sheets = (() => {
  'use strict';
  const {PI,sin,cos,floor}=Math;
  const tau=2*PI;
  const range=(n,f)=>Array.from({length:n},(_,i)=>f(i));
  const mod=(x,n)=>x-n*floor(x/n);
  const add=(a,b)=>[a[0]+b[0],a[1]+b[1],a[2]+b[2]];
  const mul=(a,k)=>[k*a[0],k*a[1],k*a[2]];
  const mix=(a,b,w)=>add(mul(a,1-w),mul(b,w));
  const mean=ps=>mul(ps.reduce(add,[0,0,0]),1/ps.length);
  const circle=a=>[cos(a),sin(a),0];
  const unit=v=>mul(v,1/Math.hypot(...v));
  const cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]];

  // A single seam down the middle of each road. Both faces refer to the
  // same vertices on that seam, even when they are the same face.
  const divisions=6, lanes=2, fill=3;
  function net(map) {
    const {n,faces}=map;
    const angle=i=>tau*i/n;
    const points=range(n,i=>circle(angle(i)));
    const vertex=p=>points.push(p)-1;
    const seams=new Map();
    const width=1.34/n;
    // Place the rays in the prescribed cyclic order at a station.
    const direction=(i,j)=>angle(i)+PI+tau*(mod(j-i,n)-n/2)/(n-1);
    const bearing=(i,j)=>circle(direction(i,j));
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++){
      const gap=Math.min(j-i,n-j+i);
      const a=points[i],d=points[j],arm=1.9/n+.18;
      const b=add(a,mul(bearing(i,j),arm)),c=add(d,mul(bearing(j,i),arm));
      // Spread diameters in depth. With a common height they would all
      // put their midpoint and both of its neighbours in the same place.
      const height=(gap===1?-.44:gap===2?.67:-.86)+
        (2*gap===n?.49*(i-(gap-1)/2):0);
      const path=t=>{
        const u=1-t;
        const p=add(mul(add(mul(a,u),mul(b,3*t)),u*u),mul(add(mul(d,t),mul(c,3*u)),t*t));
        p[2]=height*16*t*t*u*u;
        return p;
      };
      const line=range(divisions+1,k=>{
        const t=k/divisions;
        const D=unit(add(path(t+.0001),mul(path(t-.0001),-1)));
        const side=unit(cross([0,0,1],D));
        const above=cross(D,side);
        // The same normal at either end, the opposite side of the road.
        const offset=add(mul(side,cos(PI*t)),mul(above,sin(PI*t)));
        const id=k===0?i:k===divisions?j:vertex(path(t));
        return {id,offset};
      });
      seams.set(i*n+j,line);
      seams.set(j*n+i,line.slice().reverse());
    }
    const rings=faces.map(face=>range(lanes+1,row=>face.flatMap(([i,j,s])=>{
      const corner=mul(circle(direction(i,j)+s*PI/(n-1)),1/sin(PI/(n-1)));
      return range(divisions,k=>{
        const {id,offset}=seams.get(i*n+j)[k];
        if(!row)return id;
        return vertex(add(points[id],mul(k===0?corner:mul(offset,s),width*row/lanes)));
      });
    })));
    const polygons=[];
    for(const ring of rings){
      // Bring the rim of the face gently to its centre before closing the
      // last polygon. This keeps a many-sided cap from denting every edge.
      const lip=ring.at(-1).map(i=>points[i]);
      const centre=mean(lip);
      let arc=lip;
      for(let j=1;j<=fill;j++){
        for(let pass=0;pass<2*j;pass++)arc=arc.map((p,i)=>
          mix(p,mix(arc.at(i-1),arc[(i+1)%arc.length],.5),.5));
        ring.push(arc.map(p=>vertex(mix(p,centre,[0,.18,.55,.97][j]))));
      }
      for(let j=0;j<lanes+fill;j++)for(let i=0;i<ring[j].length;i++){
        const k=(i+1)%ring[j].length;
        polygons.push([ring[j][i],ring[j][k],ring[j+1][k],ring[j+1][i]]);
      }
    }
    for(const ring of rings)polygons.push(ring.at(-1));
    return {points,polygons};
  }

  // Catmull-Clark subdivision. Adjacent patches use a single edge point,
  // irrespective of how the patches read the shared side.
  function refine({points,polygons}) {
    const count=points.length,centres=polygons.map(f=>mean(f.map(i=>points[i])));
    const stars=range(count,()=>({faces:[],edges:[]}));
    const edges=new Map();
    const mid=polygons.map((f,j)=>f.map((a,k)=>{
      const b=f[(k+1)%f.length],key=Math.min(a,b)*count+Math.max(a,b);
      if(!edges.has(key)){
        const p=mix(points[a],points[b],.5);
        stars[a].edges.push(p);stars[b].edges.push(p);
        edges.set(key,{p,id:count+centres.length+edges.size,faces:[]});
      }
      stars[a].faces.push(centres[j]);
      const edge=edges.get(key);
      edge.faces.push(centres[j]);
      return edge.id;
    }));
    const out=stars.map(({faces,edges},i)=>{
      const k=edges.length;
      if(k!==faces.length)throw Error('Open station');
      return mul(add(add(mean(faces),mul(mean(edges),2)),mul(points[i],k-3)),1/k);
    });
    for(const p of centres)out.push(p);
    for(const {faces,p} of edges.values()){
      if(faces.length!==2)throw Error('Unpaired side');
      out.push(mix(p,mean(faces),.5));
    }
    const quads=[];
    for(let i=0;i<polygons.length;i++){
      const f=polygons[i],m=mid[i],centre=count+i;
      // Keep a common row/column orientation in each four-sided patch.
      if(f.length===4){
        quads.push([f[0],m[0],centre,m[3]],[m[0],f[1],m[1],centre],
          [m[3],centre,m[2],f[3]],[centre,m[1],f[2],m[2]]);
      }else{
        for(let k=0;k<f.length;k++)quads.push([f[k],m[k],centre,m.at(k-1)]);
      }
    }
    return {points:out,polygons:quads};
  }

  function walks(n) {
    const first=[];
    let a=0,b=1,s=1;
    do {
      first.push([a,b,s]);
      let next=mod(a+s,n);
      if(next===b)next=mod(next+s,n);
      a=b;b=next;s=-s;
    } while(a!==0||b!==1||s!==1);

    // Rotate this walk to distinct starting roads. The two sides of
    // each road occur once each across the walks (see tests/quartet.cjs).
    const count=n*(n-1)/first.length;
    return range(count,i=>{
      const shift=i*(count%2?2:1);
      return first.map(([a,b,s])=>[(a+shift)%n,(b+shift)%n,s]);
    });
  }

  function model(n,levels=3){
    const map={n,faces:walks(n)};
    let mesh=net(map);
    for(let k=0;k<levels;k++)mesh=refine(mesh);
    const {points,polygons}=mesh;
    const size=2**levels;
    // Read one refined quad, including all four edges, as a square grid.
    function square(index,side,put,x=0,y=0){
      if(side===1){
        const [a,b,c,d]=polygons[index];
        put(x,y,a);put(x+1,y,b);put(x+1,y+1,c);put(x,y+1,d);
        return;
      }
      const h=side/2;
      for(let i=0;i<4;i++)square(index+i*h*h,h,put,x+(i%2)*h,y+(i>>1)*h);
    }
    let index=0;
    const strips=map.faces.map(f=>{
      const columns=f.length*divisions;
      const grid=range((lanes+fill)*size+1,()=>[]);
      for(let r=0;r<lanes+fill;r++)for(let j=0;j<columns;j++){
        square(index,size,(x,y,id)=>{grid[r*size+y][j*size+x]=id});
        index+=size*size;
      }
      return grid;
    });
    const caps=map.faces.map(f=>range(f.length*divisions,()=>{
      const patch=range(size/2+1,()=>[]);
      square(index,size/2,(x,y,id)=>{patch[y][x]=id});
      index+=size*size/4;
      return patch;
    }));
    if(index!==polygons.length)throw Error('Unvisited face');
    // t counts roads along this face. r goes from the shared road to
    // the lip of its cap. Interpolate before looking through the camera.
    function place(face,t,r) {
      const grid=strips[face],u=mod(t,map.faces[face].length)*divisions*size;
      const v=r*lanes*size, x=Math.min(grid[0].length-2,floor(u));
      const y=Math.min(grid.length-2,floor(v));
      const row=j=>mix(points[grid[j][x]],points[grid[j][x+1]],u-x);
      return mix(row(y),row(y+1),v-y);
    }
    const edges=new Map(),edgeOf=new Uint32Array(polygons.length*4);
    for(const [i,f] of polygons.entries())for(const [k,a] of f.entries()){
      const b=f[(k+1)%4],key=Math.min(a,b)*points.length+Math.max(a,b);
      if(!edges.has(key))edges.set(key,edges.size);
      edgeOf[i*4+k]=edges.get(key);
    }
    return {map,points,polygons,strips,caps,place,size,lip:lanes*size,edgeOf,edgeCount:edges.size};
  }

  function state(length,time){
    const phase=mod(time,2*length);
    return {distance:mod(phase,length),rubbing:phase>=length};
  }
  return {model,state,divisions};
})();
if(typeof module!=='undefined')module.exports=Sheets;
