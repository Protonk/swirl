"use strict";
// Positions are from integer slots. Only the display rounds the turns between
// successive positions. No depth, colour, spline or zoom enters the world.
class Lens {
  constructor(canvas) {
    this.canvas=canvas;this.ctx=canvas.getContext("2d");
    this.reset();
    this.sea=Lens.light("69,238,222");
    this.gold=Lens.light("255,165,79");
    this.blue=Lens.light("127,170,237");
    const size=()=>{
      this.w=canvas.clientWidth; this.h=canvas.clientHeight;
      const dpi=Math.min(2,window.devicePixelRatio||1);
      canvas.width=Math.round(this.w*dpi);
      canvas.height=Math.round(this.h*dpi);
      this.ctx.setTransform(dpi,0,0,dpi,0,0);
      this.dirty=true;
    };
    new ResizeObserver(size).observe(canvas);
    size();
    let drag=null;
    canvas.onpointerdown=e=>{
      canvas.setPointerCapture(e.pointerId);
      drag={x:e.clientX,y:e.clientY,pan:e.shiftKey||e.button===1};
    };
    canvas.onpointermove=e=>{
      if(!drag || !canvas.hasPointerCapture(e.pointerId)) return;
      const dx=e.clientX-drag.x,dy=e.clientY-drag.y;
      if(drag.pan){this.panX+=dx;this.panY+=dy;}
      else{this.yaw+=dx*.007;this.pitch-=dy*.007;}
      drag.x=e.clientX;drag.y=e.clientY;this.dirty=true;
    };
    canvas.onlostpointercapture=()=>{drag=null;};
    canvas.onwheel=e=>{
      e.preventDefault();
      this.zoomBy(Math.exp(-Math.max(-100,Math.min(100,e.deltaY))*.0025));
    };
    canvas.ondblclick=()=>this.reset();
  }
  static light(rgb) {
    const sprite=document.createElement("canvas");
    sprite.width=sprite.height=80;
    const ctx=sprite.getContext("2d"),g=ctx.createRadialGradient(40,40,0,40,40,40);
    for(const [r,a] of [[0,1],[.05,1],[.12,.52],[.3,.13],[.65,.032],[1,0]])
      g.addColorStop(r,"rgba("+rgb+","+a+")");
    ctx.fillStyle=g;ctx.fillRect(0,0,80,80);return sprite;
  }
  reset(){this.yaw=-.67;this.pitch=.4;this.panX=this.panY=0;this.zoom=1;this.dirty=true;}
  zoomBy(f){this.zoom=Math.max(.35,Math.min(10,this.zoom*f));this.dirty=true;}
  set(world,view,route,path,width,chain,centred,fullTrail) {
    Object.assign(this,{world,view,route,path,width,chain,centred,fullTrail,dirty:true});
  }
  draw() {
    if(!this.dirty||!this.world) return;
    this.dirty=false;
    const {ctx:g,w,h,world,view,width,route,path,zoom}=this;
    const {n,size,xyz,letters}=world;
    const cy=Math.cos(this.yaw),sy=Math.sin(this.yaw),cp=Math.cos(this.pitch),sp=Math.sin(this.pitch);
    const middleX=w*.5+this.panX,middleY=h*.49+this.panY;
    const mag=Math.min(w*.59,h*.558)*zoom/n;
    const point=(x,y,z)=>{
      const u=cy*x-sy*y, v=sy*x+cy*y, depth=(v*cp+z*sp)/n;
      const scale=1/(1-.34*depth);
      return [middleX+mag*u*scale,middleY+mag*(v*sp-z*cp)*scale,depth];
    };
    const dot=(q,sprite,r,alpha)=>{
      if(q[0]<-r||q[0]>w+r||q[1]<-r||q[1]>h+r) return;
      g.globalAlpha=Math.max(0,Math.min(1,alpha));
      g.drawImage(sprite,q[0]-r,q[1]-r,r*2,r*2);
    };
    const half=(n-1)/2;
    // Place seams away from the launch for a single rider. For the chain
    // translate only z, so the row along the diagonal stays together.
    const shift=[0,1,2].map(j=>view==="rider" && !this.centred?0:this.chain?(j===2?n/2:0):view==="rider"?
      n+n/2-Math.floor(xyz[3*path[0]+j]/2):0);
    const coords=slot=>[(xyz[3*slot]/2+shift[0])%n-half,
      (xyz[3*slot+1]/2+shift[1])%n-half,(xyz[3*slot+2]/2+shift[2])%n-half];
    g.clearRect(0,0,w,h);g.save();
    g.lineJoin="round";g.lineCap="round";
    // The faint edges are a single fundamental domain of the torus.
    const edge=n/2;
    for(let i=0;i<8;i++){
      const p=[0,1,2].map(j=>i&(1<<j)?edge:-edge);
      const a=point(...p);
      for(let j=0;j<3;j++) {
        if(i & (1<<j))continue;
        const r=p.slice();r[j]=edge;
        const b=point(...r);
        g.strokeStyle="rgba(141,175,202,"+(.15+.075*(a[2]+b[2]))+")";
        g.lineWidth=.8;g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();
      }
      g.fillStyle="#7592a7";g.fillRect(a[0]-1,a[1]-1,2,2);
    }
    g.globalCompositeOperation="lighter";
    const unit=Math.min(1.55,Math.sqrt(zoom))*Math.min(1.25,Math.max(.52,16/n));
    // Render all origins. Above/below mean is a signed count, never a potential.
    const centre=v=>((v+(width-1)*.5+.5)%n)-n/2;
    if(view==="traffic") {
      const avg=6*width**3;
      for(let i=0;i<size;i++) {
        const a=point(centre(i%n),centre(Math.floor(i/n)%n),centre(Math.floor(i/n/n)));
        const d=(world.display[i]-avg)/Math.sqrt(avg);
        const r=Math.abs(d);
        if(d) dot(a,d>0?this.gold:this.sea,unit*(3+r*8)*(.93+a[2]*.6),(.17+.35*r)*(.9+a[2]));
      }
    } else {
      for(let i=0;i<size;i++) {
        const a=point(i%n-half,Math.floor(i/n)%n-half,Math.floor(i/n/n)-half);
        dot(a,this.blue,unit*(4.3+a[2]*3),.32+.3*a[2]);
      }
      if(view==="circuits"){
        // Project the actual route. Gaps larger than one unit are seam cuts.
        const len=route.length, thin=Math.min(1,Math.sqrt(2400/len));
        const lines=new Path2D();
        const dots=[];
        const close=(a,b)=>Math.abs(a[0]-b[0])<=1 && Math.abs(a[1]-b[1])<=1 && Math.abs(a[2]-b[2])<=1;
        let p0=coords(route[len-1]), p1=coords(route[0]);
        let a=point(...p0),b=point(...p1);
        for(let i=0;i<len;i++) {
          const p2=coords(route[(i+1)%len]), c=point(...p2);
          const start=close(p0,p1)?a:b,end=close(p1,p2)?c:b;
          lines.moveTo((start[0]+b[0])*.5,(start[1]+b[1])*.5);
          lines.quadraticCurveTo(b[0],b[1],(b[0]+end[0])*.5,(b[1]+end[1])*.5);
          if(letters[route[i]]) dots.push(b);
          p0=p1;p1=p2;a=b;b=c;
        }
        for (const [weight,alpha] of [[14,.024],[5,.08],[1.1,.53]]) {
          g.strokeStyle="#50e6d9";g.globalAlpha=alpha*thin;
          g.lineWidth=weight*Math.max(.45,unit*thin);g.stroke(lines);
        }
        for(const p of dots) dot(p,this.gold,unit*(15+p[2]*9)*Math.sqrt(thin),thin*(1.1+p[2]));
      } else {
        const trail=this.fullTrail?path:path.slice(-257);
        // Draw a repeated location or edge only at its most recent age.
        // Hundreds of laps of the same square would swamp the first new hop.
        const sites=new Set(), legs=new Set(), span=2*n;
        const key=i=>(xyz[3*i]*span+xyz[3*i+1])*span+xyz[3*i+2];
        const line=(a,b)=>{
          const p=point(...a), q=point(...b);
          g.beginPath();g.moveTo(p[0],p[1]);g.lineTo(q[0],q[1]);g.stroke();
        };
        for(let i=trail.length-1;i>=0;i--) {
          const to=key(trail[i]), from=i?key(trail[i-1]):to;
          const leg=Math.min(from,to)*span**3+Math.max(from,to);
          if(sites.has(to) && (!i || legs.has(leg))) continue;
          const p=coords(trail[i]),q=point(...p),age=(i+1)/trail.length;
          if(i>0 && !legs.has(leg)) {
            legs.add(leg);
            const prev=coords(trail[i-1]);
            const wrap=p.map((x,j)=>Math.round((x-prev[j])/n)*n);
            g.strokeStyle="#56dace";g.lineWidth=2;g.globalAlpha=.26+.64*age;
            const cut=wrap.findIndex(x=>x!==0);
            if(cut<0) line(prev,p);
            else {
              // Continue across the opposite face in the fixed camera too.
              const d=p.map((x,j)=>x-prev[j]-wrap[j]);
              const f=(Math.sign(d[cut])*edge-prev[cut])/d[cut];
              const hit=prev.map((x,j)=>x+f*d[j]);
              line(prev,hit);
              line(hit.map((x,j)=>x+wrap[j]),p);
            }
          }
          if(!sites.has(to)) dot(q,this.sea,12,.2+.45*age);
          sites.add(to);
        }
        const now=coords(trail[trail.length-1]), current=point(...now);
        dot(current,this.gold,40,1);
        g.globalAlpha=.95;g.lineWidth=1;g.strokeStyle="#fdc184";
        g.beginPath();g.arc(current[0],current[1],12,0,Math.PI*2);g.stroke();
        if(trail.length>1) {
          // Bring the preceding point onto the same sheet before projection.
          const prev=coords(trail[trail.length-2]);
          const from=point(...prev.map((x,j)=>x+Math.round((now[j]-x)/n)*n));
          const dx=current[0]-from[0],dy=current[1]-from[1];
          if(Math.hypot(dx,dy)>.01) {
            g.translate(current[0],current[1]);g.rotate(Math.atan2(dy,dx));
            g.fillStyle="#ffbc79";
            g.beginPath();g.moveTo(19,0);g.lineTo(10,-5);g.lineTo(10,5);g.fill();
          }
        }
      }
    }
    g.restore();
  }
}
