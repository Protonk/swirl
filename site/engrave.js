// Two drawings on paper. The wirework and depth buffer change only when
// the viewer handles a surface. The pencil and its trace move on top.
const Engraving = (() => {
  'use strict';
  const {sin,cos,min,max,PI} = Math;
  const {torus,klein,period,pencil,mark} = Journeys;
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

  // Follow the apparent contour between wires. The sign of the projected
  // area only has to be consistent within one little patch.
  function outline(c,mesh,see,pen) {
    const nx=mesh.length-1, ny=mesh[0].length-1;
    const signs=mesh.map((line,i) => line.map((p,j)=>{
      const l=mesh[max(0,i-1)][j], r=mesh[min(nx,i+1)][j];
      const t=line[(j+1)%ny], b=line[(j+ny-1)%ny];
      return (r[0]-l[0])*(t[1]-b[1])-(r[1]-l[1])*(t[0]-b[0]);
    }));
    function cut(a,b,s,t) {
      const w = s/(s-t);
      return see([a[0]+(b[0]-a[0])*w,a[1]+(b[1]-a[1])*w,a[2]+(b[2]-a[2])*w]);
    }
    c.beginPath();
    for (let i=1;i<=nx;i++) for (let j=1;j<=ny;j++) {
      const a=signs[i-1][j-1], b=signs[i][j-1], d=signs[i-1][j], e=signs[i][j];
      if (min(a,b,d,e)>=0 || max(a,b,d,e)<0) continue;
      const p=mesh[i-1], q=mesh[i], ends=[];
      if ((a<0)!==(b<0)) ends.push(cut(p[j-1],q[j-1],a,b));
      if ((b<0)!==(e<0)) ends.push(cut(q[j-1],q[j],b,e));
      if ((e<0)!==(d<0)) ends.push(cut(q[j],p[j],e,d));
      if ((d<0)!==(a<0)) ends.push(cut(p[j],p[j-1],d,a));
      for (let k=0;k<ends.length;k+=2) {
        const u=ends[k], v=ends[k+1];
        if (u[3] || v[3]) { c.moveTo(u[0],u[1]); c.lineTo(v[0],v[1]); }
      }
    }
    c.lineWidth=1.05*pen;
    c.strokeStyle='#62655e';
    c.stroke();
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

  function settings(bottle) {
    return bottle ? {pitch:-.45,yaw:.56,roll:-.47} : {pitch:.82,yaw:0,roll:.36};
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
    constructor(base, active, bottle) {
      this.base = base;
      this.active = active;
      this.bottle = bottle;
      this.place = bottle ? klein : torus;
      this.period = period(bottle);
      this.reset();
    }

    reset() {
      this.angles = settings(this.bottle);
      this.zoom = 1;
      this.panX = this.panY = 0;
    }

    resize() {
      const {clientWidth:w, clientHeight:h} = this.base;
      if (!w || !h) return;
      this.w = w;
      this.h = h;
      this.unit = clamp(min(w,h)/470,.73,1.32);
      const dpr = min(2.5,devicePixelRatio||1);
      for (const canvas of [this.base,this.active]) {
        canvas.width = Math.round(w*dpr);
        canvas.height = Math.round(h*dpr);
        const c = canvas.getContext('2d');
        c.setTransform(dpr,0,0,dpr,0,0);
        c.lineCap = c.lineJoin = 'round';
      }
      this.depth = new Float32Array(w*h);
      this.etch();
    }

    etch() {
      const {base,w,h,place,depth} = this;
      const c=base.getContext('2d');
      c.clearRect(0,0,w,h);
      const turn=rotate(this.angles);
      let left=Infinity, right=-Infinity, top=Infinity, bottom=-Infinity;
      const across=216, rows=96;
      const mesh=[];
      for (let i=0; i<=across; i++) {
        const line=[];
        for (let j=0; j<=rows; j++) {
          const p=turn(place(.5+3*i/across,.5+2*j/rows));
          left=min(left,p[0]); right=max(right,p[0]);
          top=min(top,p[1]); bottom=max(bottom,p[1]);
          line.push(p);
        }
        mesh.push(line);
      }
      const scale = min(w/(right-left),h/(bottom-top)) * this.zoom * .92;
      const x0=(w-scale*(left+right))/2 + this.panX*w;
      const y0=(h-scale*(top+bottom))/2 + this.panY*h;
      const fit = p => [x0+scale*p[0], y0+scale*p[1], scale*p[2]];
      for (const line of mesh) for (let j=0;j<=rows;j++) line[j]=fit(line[j]);
      depth.fill(-Infinity);
      for (let i=1; i<=across; i++) for (let j=1; j<=rows; j++) {
        const a=mesh[i-1][j-1], b=mesh[i][j-1], d=mesh[i-1][j], e=mesh[i][j];
        triangle(depth,w,h,a,b,e);
        triangle(depth,w,h,a,d,e);
      }
      const see = p => {
        const x=Math.floor(p[0]), y=Math.floor(p[1]), i=y*w+x;
        p[3] = x<0 || x>=w-1 || y<0 || y>=h-1 ||
          p[2]+1.5>=min(depth[i],depth[i+1],depth[i+w],depth[i+w+1]);
        return p;
      };
      const view = this.view = (x,y) => see(fit(turn(place(x,y))));
      for (const line of mesh) for (const p of line) see(p);

      const pen = this.unit;
      for (let i=0; i<across; i+=6) {
        stroke(c,mesh[i],.86*pen,ink,.085,.48);
      }
      for (let j=0; j<rows; j+=6) {
        stroke(c,mesh.map(line => line[j]),.85*pen,ink,.085,.4);
      }
      outline(c,mesh,see,pen);

      // Both roads run along the same boundary circle.
      const road = Array.from({length:721},(_,i) => view(6*i/720,0));
      stroke(c,road,1.35*pen,ink,.24,.74);
      for (let i=0;i<3;i++) {
        const station = view(2*i,0);
        c.globalAlpha = station[3] ? .95 : .52;
        circle(c,station,3.3*pen,paper,ink,1.2*pen);
      }
      c.globalAlpha = 1;

      // Keep the complete route in surface coordinates. A visit lasts one
      // move per column, independent of its apparent length on the page.
      this.samples = 180;
      this.trail = Array.from({length:this.period*this.samples+1},
        (_,i) => view(.5+i/this.samples,.5));
      stroke(c,this.trail,2.6*pen,red,.07,.11);
      residue(c,this.trail,pen);
      stroke(c,this.trail,.78*pen,ink,.16,.49);
    }

    draw(move) {
      if (!this.view) return;
      const {active,w,h,bottle,unit:pen,view,trail} = this;
      const c=active.getContext('2d');
      c.clearRect(0,0,w,h);
      const {distance,rubbing}=mark(bottle,move);
      const link = Array.from({length:129}, (_,i)=>view(...pencil(move,i/128)));
      const nib = link[64];
      const i = Math.floor(distance*this.samples);
      const line = rubbing ? [nib,...trail.slice(i+1)] : [...trail.slice(0,i+1),nib];
      stroke(c,line,5*pen,paper,.24,.92);
      stroke(c,line,3.15*pen,red,.43,.98);
      if (rubbing) crumbs(c,trail,this.samples,distance,pen);

      const start = trail[0], pulse = max(0,1-distance/.38);
      circle(c,start,5.5*pen,paper,red,1.35*pen);
      if (pulse>0) {
        c.globalAlpha = pulse;
        circle(c,start,(6+19*(1-pulse))*pen,null,red,1.1*pen);
        c.globalAlpha = 1;
      }
      stroke(c,link,4.6*pen,paper,.42,.92);
      stroke(c,link,2.05*pen,ink,.6,1);
      circle(c,link[0],6.1*pen,ink,paper,1.65*pen);
      const [x,y]=link[128], r=5.3*pen;
      c.fillStyle=ink; c.strokeStyle=paper; c.lineWidth=1.65*pen;
      c.fillRect(x-r,y-r,2*r,2*r);
      c.strokeRect(x-r,y-r,2*r,2*r);
      circle(c,nib,7.8*pen,red,paper,1.9*pen);
      if (rubbing) circle(c,nib,3.4*pen,paper);
    }
  }
  return Plate;
})();
