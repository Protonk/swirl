// The wirework and depth buffer change only when
// the viewer handles a surface. The pencil and its trace move on top.
// Drawing and camera helpers adapted locally from site/engrave.js.
const Impression = (() => {
  'use strict';
  const {sin,cos,min,max,PI} = Math;
  const paper = '#faf8f1', ink = '#262b2a', red = '#d83920';
  const clamp = (x,a,b) => max(a,min(x,b));

  // An orthographic depth buffer distinguishes two visits to the same
  // pixel on different sheets. Even the far side shows through the paper.
  function triangle(depth,width,height,a,b,c) {
    const bx = b[0]-a[0], by = b[1]-a[1], cx = c[0]-a[0], cy = c[1]-a[1];
    const det = bx*cy-cx*by;
    if (!det) return;
    const x0 = max(0,Math.floor(min(a[0],b[0],c[0])));
    const x1 = min(width-1,Math.ceil(max(a[0],b[0],c[0])));
    const y0 = max(0,Math.floor(min(a[1],b[1],c[1])));
    const y1 = min(height-1,Math.ceil(max(a[1],b[1],c[1])));
    for (let y=y0; y<=y1; y++) {
      const v = y-a[1];
      for (let x=x0; x<=x1; x++) {
        const u = x-a[0], p = (u*cy-v*cx)/det, q = (v*bx-u*by)/det;
        if (p>=0 && q>=0 && p+q<=1) {
          const i=y*width+x;
          depth[i] = max(depth[i], a[2]+p*(b[2]-a[2])+q*(c[2]-a[2]));
        }
      }
    }
  }

  function stroke(c,points,width,color,back,front=1) {
    c.lineWidth = width;
    c.strokeStyle = color;
    for (const visible of [false,true]) {
      c.globalAlpha = visible ? front : back;
      if (c.globalAlpha===0) continue;
      c.beginPath();
      let drawing = false;
      for (let i=1; i<points.length; i++) {
        const p = points[i];
        if (p[3]!==visible) { drawing = false; continue; }
        if (!drawing) c.moveTo(points[i-1][0], points[i-1][1]);
        c.lineTo(p[0],p[1]);
        drawing = true;
      }
      c.stroke();
    }
    c.globalAlpha = 1;
  }

  function circle(c,[x,y],r,fill,edge,width) {
    c.beginPath();
    c.arc(x,y,r,0,2*PI);
    if (fill) { c.fillStyle=fill; c.fill(); }
    if (edge) { c.strokeStyle=edge; c.lineWidth=width; c.stroke(); }
  }

  // A rubbed line keeps a little of its pigment. Fix the flecks to the
  // route, so they don't dance as the nib goes over them on the next lap.
  function residue(c,points,pen) {
    let seed = 4510;
    function grain() {
      seed = Math.imul(seed,1664525)+1013904223|0;
      return (seed>>>0)/4294967296;
    }
    c.fillStyle=red;
    for (const [x,y,,front] of points) {
      for (let k=0;k<3;k++) {
        const r=(.34+grain()*.94)*pen, d=(grain()+grain()-1)*4.5*pen;
        c.globalAlpha=(front ? .36 : .15)*grain();
        c.fillRect(x+d,y+(grain()+grain()-1)*4*pen,r,r);
      }
    }
    c.globalAlpha=1;
  }

  // While rubbing, dislodge crumbs at the points the pencil has just
  // passed. Their positions depend on the stroke, never on the frame rate.
  function crumbs(c,trail,samples,distance,pen) {
    const now = distance*samples;
    c.fillStyle = '#b13d24';
    for (let i=Math.max(1,Math.ceil(now-44)); i<=now; i++) {
      const [x,y,,front] = trail[i];
      const age=(now-i)/44, a=2.4*i;
      const drift = pen*(2+age*12)*(1+.5*sin(5.6*i));
      const size = (.85+.6*cos(i*1.36))*pen;
      c.globalAlpha=(front ? .78 : .45)*(1-age);
      c.fillRect(x+cos(a)*drift,y+sin(a)*drift+5*age*age,size,size);
    }
    c.globalAlpha=1;
  }

  function rotate({pitch,yaw,roll}) {
    const ca=cos(yaw), sa=sin(yaw), cb=cos(pitch), sb=sin(pitch);
    const cc=cos(roll), sc=sin(roll);
    return ([x,y,z]) => {
      const u = ca*x+sa*z, v = ca*z-sa*x;
      const w = cb*y-sb*v;
      return [cc*u-sc*w,-sc*u-cc*w,sb*y+cb*v];
    };
  }

  class Plate {
    constructor(figure) {
      [this.base,this.active,this.ruler]=figure.querySelectorAll('canvas');
      this.figure=figure;
      this.n=Number(figure.dataset.points);
      this.solo=-1;
      this.model=Sheets.model(this.n);
      this.reset();
    }

    reset() {
      this.angles=this.n===4?{pitch:.82,yaw:.12,roll:.42}:
        this.n===5?{pitch:.46,yaw:1.32,roll:.38}:
        {pitch:.23,yaw:.18,roll:.18};
      this.zoom=1;
      this.panX=this.panY=0;
    }

    resize(side) {
      const w=Math.round(side),h=w;
      const dpr=min(2.5,devicePixelRatio||1);
      if(this.w===w && this.dpr===dpr)return;
      this.w=w;
      this.h=h;
      this.dpr=dpr;
      // Keep the nib visible even on the smallest of the three companions.
      this.unit=clamp(w/470,clamp(w/205,.39,.73),1.32);
      for (const canvas of [this.base,this.active]) {
        canvas.width = Math.round(w*dpr);
        canvas.height = Math.round(h*dpr);
        const c = canvas.getContext('2d');
        c.setTransform(dpr,0,0,dpr,0,0);
        c.lineCap = c.lineJoin = 'round';
      }
      this.depth = new Float32Array(w*h);
      this.dirty=true;
    }

    etch() {
      const {base,w,h,model,depth} = this;
      const c=base.getContext('2d');
      c.clearRect(0,0,w,h);
      const turn=rotate(this.angles);
      let left=Infinity, right=-Infinity, top=Infinity, bottom=-Infinity;
      const mesh=model.points.map(point=>{
        const p=turn(point);
        left=min(left,p[0]);right=max(right,p[0]);
        top=min(top,p[1]);bottom=max(bottom,p[1]);
        return p;
      });
      const scale=min(w/(right-left),h/(bottom-top))*this.zoom*.90;
      const cx=(w-scale*(left+right))/2+this.panX*w;
      const cy=(h-scale*(top+bottom))/2+this.panY*h;
      const fit=p=>[cx+scale*p[0],cy+scale*p[1],scale*p[2]];
      const ps=mesh.map(fit);
      depth.fill(-Infinity);
      const contour=[];
      // Around each shared side, a fold appears where the two adjacent
      // polygons project to the same side of its line.
      const sides=new Int8Array(model.edgeCount);
      for(let i=0;i<model.polygons.length;i++){
        const f=model.polygons[i],a=ps[f[0]],b=ps[f[1]],d=ps[f[2]],e=ps[f[3]];
        triangle(depth,w,h,a,b,d);
        triangle(depth,w,h,a,d,e);
        const area=(a[0]-d[0])*(b[1]-e[1])-(a[1]-d[1])*(b[0]-e[0]);
        for(let k=0;k<4;k++){
          const edge=model.edgeOf[i*4+k],u=f[k],v=f[(k+1)%4];
          const sign=(area>=0)===(u<v)?1:-1;
          if(sides[edge]===sign)contour.push([ps[u],ps[v]]);
          sides[edge]=sign;
        }
      }
      const see=p=>{
        const x=Math.floor(p[0]),y=Math.floor(p[1]),i=y*w+x;
        p[3]=x<0||x>=w-1||y<0||y>=h-1||
          p[2]+1.55>=min(depth[i],depth[i+1],depth[i+w],depth[i+w+1]);
        return p;
      };
      const view=this.view=(f,t,r)=>see(fit(turn(model.place(f,t,r))));
      for(const p of ps)see(p);
      const pen=this.unit,pt=i=>ps[i];
      for(const cap of model.caps){
        for(const [j,square] of cap.entries()){
          if(j%6===0)stroke(c,square.map(row=>pt(row.at(-1))),.7*pen,ink,.02,.12);
        }
      }
      for(const grid of model.strips){
        const stride=model.size;
        for(let j=0;j<grid[0].length-1;j+=stride){
          stroke(c,grid.slice(0,model.lip+1).map(row=>pt(row[j])),.82*pen,ink,.08,.51);
          if(j%(2*stride)===0)stroke(c,grid.slice(model.lip).map(row=>pt(row[j])),.73*pen,ink,.035,.28);
        }
        for(let j=stride/2;j<=model.lip;j+=stride/2){
          stroke(c,grid[j].map(pt),.8*pen,ink,.075,.43);
        }
        for(let j=model.lip+stride;j<grid.length;j+=stride){
          stroke(c,grid[j].map(pt),.72*pen,ink,.03,.26);
        }
        stroke(c,grid[0].map(pt),1.15*pen,ink,.1,.45);
      }
      c.beginPath();
      for(const [u,v] of contour)if(u[3]||v[3]){
        c.moveTo(u[0],u[1]);c.lineTo(v[0],v[1]);
      }
      c.lineWidth=1.23*pen;c.strokeStyle='#53564f';c.stroke();
      const stations=new Set();
      for(const grid of model.strips){
        for(let i=0;i<grid[0].length-1;i+=Sheets.divisions*model.size)stations.add(grid[0][i]);
      }
      for(const i of stations){
        const p=ps[i];c.globalAlpha=p[3]?.95:.58;
        circle(c,p,3.3*pen,paper,ink,1.2*pen);
      }
      c.globalAlpha=1;
      this.samples=Sheets.divisions*model.size*2;
      this.trails=model.map.faces.map((walk,f)=>{
        const line=Array.from({length:walk.length*this.samples+1},(_,i)=>view(f,.5+i/this.samples,.5));
        stroke(c,line,2.5*pen,red,.06,.11);
        residue(c,line,pen);
        return line;
      });
      this.dirty=false;
    }

    draw(time) {
      if(!this.view)return;
      const {active,w,h,unit:pen,view,trails,samples,model}=this;
      const c=active.getContext('2d');
      c.clearRect(0,0,w,h);
      const pencils=[];
      for(const [f,trail] of trails.entries()){
        if(this.solo>=0&&f!==this.solo)continue;
        const {distance,rubbing}=Sheets.state(model.map.faces[f].length,time);
        const link=Array.from({length:49},(_,i)=>view(f,...Journeys.pencil(distance,i/48)));
        const nib=link[24],index=Math.floor(distance*samples);
        const line=rubbing?[nib,...trail.slice(index+1)]:[...trail.slice(0,index+1),nib];
        pencils.push({trail,distance,rubbing,link,nib,line});
      }
      // Show every back stroke before the front strokes, even at a
      // screen crossing of two different walks.
      for(const front of [false,true])for(const {line} of pencils){
        stroke(c,line,5*pen,paper,front?0:.2,front?.92:0);
        stroke(c,line,3.15*pen,red,front?0:.38,front?.99:0);
      }
      pencils.sort((a,b)=>a.nib[2]-b.nib[2]);
      for(const {trail,distance,rubbing,link,nib} of pencils){
        if(rubbing)crumbs(c,trail,samples,distance,pen);
        const start=trail[0],pulse=max(0,1-distance/.4);
        circle(c,start,4.5*pen,paper,red,1.25*pen);
        if(pulse>0){
          c.globalAlpha=pulse;
          circle(c,start,(5+15*(1-pulse))*pen,null,red,1.1*pen);
          c.globalAlpha=1;
        }
        stroke(c,link,4.8*pen,paper,.6,.95);
        stroke(c,link,1.85*pen,ink,.75,1);
        circle(c,link[0],5.55*pen,ink,paper,1.65*pen);
        const [x,y]=link.at(-1),r=4.7*pen;
        c.fillStyle=ink;c.strokeStyle=paper;c.lineWidth=1.6*pen;
        c.fillRect(x-r,y-r,2*r,2*r);c.strokeRect(x-r,y-r,2*r,2*r);
        circle(c,nib,7.25*pen,red,paper,1.85*pen);
        if(rubbing)circle(c,nib,3.25*pen,paper);
      }
    }
  }
  return Plate;
})();
