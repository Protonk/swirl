// Coordinates are (distance across the road, Fibonacci index).
// The ruler follows the company. Its numbers never enter Flight.move.
class Ruler {
  constructor() {
    this.first = 2;
    this.marks = [1n, 2n];
  }
  follow(high) {
    const m = this.marks;
    while (m[m.length-1] <= high) m.push(m[m.length-1] + m[m.length-2]);
    while (m.length>9 && m[9] <= high) {
      m.shift();
      this.first++;
    }
    while (m.length < 19) m.push(m[m.length-1] + m[m.length-2]);
  }
  locate(n) {
    const i = this.marks.findIndex(x => x >= n);
    if (this.marks[i] === n) return this.first + i;
    // The lone survivor can fall between marks.
    const a = this.marks[i-1], b = this.marks[i];
    return this.first + i - 1 + Number(10000n*(n-a)/(b-a))/10000;
  }
}

const clamp = n => Math.min(1,Math.max(0,n));
const ease = n => (n=clamp(n), n*n*(3-2*n));
const lerp = (a,b,t) => a+(b-a)*t;
const hand = ([a,b]) => a>b ? -1 : 1;
const high = ([a,b]) => a>b ? a : b;

function plan(field, action, ruler) {
  const {word,guest,after} = action;
  const meeting = field.table !== after.table;
  const landing = field.table === word;
  const front = field.table ?? high(field.queue[0]);
  ruler.follow(front);
  const address = ruler.locate(front);
  const seat = slip => [hand(slip)*.074, address-.038];
  const free = (slip,i,queue) => {
    const twin = queue.length===2 && queue[0].every((x,j) => queue[1][j]===x);
    return [hand(slip)*(twin ? .92+.16*i : 1), ruler.locate(high(slip))];
  };
  const start = field.queue.map(free), end = after.queue.map(free);
  const dest = landing ? seat(guest) : end[end.length-1];
  if (meeting && !after.table) dest[0] *= .25;
  return {
    address, table:field.table, start, end, dest, meeting, landing,
    seated:field.seated && seat(field.seated),
    next:after.table && ruler.locate(after.table)
  };
}

// The previous paths stay in the ink briefly. Each one ends at a real arrival.
function along(a,b,t,bend=0) {
  const arch = 4*t*(1-t);
  return [lerp(a[0],b[0],t), lerp(a[1],b[1],t)+arch*bend];
}

class Drawing {
  constructor(canvas) {
    this.canvas = canvas;
    this.ink = canvas.getContext('2d');
  }
  resize() {
    const {canvas:c,ink:g} = this;
    const {width:w,height:h} = c.getBoundingClientRect();
    const d = Math.min(devicePixelRatio || 1, 2.5);
    c.width = Math.round(w*d);
    c.height = Math.round(h*d);
    this.w = w;
    this.h = h;
    this.wide = w > h;
    this.short = Math.min(w,h);
    this.long = Math.max(w,h);
    this.pitch = Math.min(this.long*.185,this.short*.43);
    this.span = this.short*.31;
    this.radius = Math.min(41,Math.max(15,this.short*.053));
    g.setTransform(d,0,0,d,0,0);
  }
  // Work nose up, then rotate the paper a quarter turn for a wide screen.
  x(side) { return this.short*.545 + side*this.span; }
  y(v) { return this.long*.5 + (this.camera-v)*this.pitch; }
  rule(ruler,front) {
    const g = this.ink;
    const size = Math.min(22,Math.max(14,this.short*.043));
    g.textAlign = 'center';
    g.textBaseline = 'middle';
    g.font = size + 'px Georgia, serif';
    for (let i=0;i<ruler.marks.length;i++) {
      const v = ruler.first+i, y = this.y(v);
      if (y < 0 || y > this.long) continue;
      const fade = ease(Math.min(y,this.long-y)/(.64*this.pitch));
      g.fillStyle = '#fbfbf6';
      g.globalAlpha = .16*fade;
      const count = Math.max(7,Math.round(this.span/15));
      for (let j=-count;j<=count;j++) {
        const x = this.x(j/count);
        if (j===0) g.fillRect(x-3,y-.5,6,1);
        else g.fillRect(x-.65,y-.65,1.3,1.3);
      }
      g.save();
      g.translate(this.short*.097,y);
      if (this.wide) g.rotate(-Math.PI/2);
      g.globalAlpha = (v===front ? .97 : .46)*fade;
      const n = ruler.marks[i];
      g.fillText(n<100000n ? String(n) : 'F'+v,0,0,this.short*.164);
      g.restore();
    }
    g.globalAlpha = 1;
  }
  glow(x,y,r,alpha) {
    const g = this.ink, light = g.createRadialGradient(x,y,0,x,y,r);
    light.addColorStop(0,'rgba(255,255,250,'+alpha+')');
    light.addColorStop(.28,'rgba(255,255,250,'+alpha*.33+')');
    light.addColorStop(1,'rgba(255,255,250,0)');
    g.fillStyle = light;
    g.fillRect(x-r,y-r,2*r,2*r);
  }
  dot([u,v],size=1) {
    const x = this.x(u), y = this.y(v), r = this.radius*.214*size, g = this.ink;
    this.glow(x,y,r*6,.5);
    g.fillStyle = '#fff';
    g.beginPath();
    g.arc(x,y,r,0,Math.PI*2);
    g.fill();
  }
  table(v,s=1) {
    const x = this.x(0), y = this.y(v), g = this.ink, r = this.radius*s;
    this.glow(x,y,r*2.4,.18);
    g.beginPath();
    g.moveTo(x,y-1.18*r);
    g.lineTo(x+r,y+.56*r);
    g.lineTo(x-r,y+.56*r);
    g.closePath();
    g.fillStyle='#090909';
    g.fill();
    g.lineWidth = Math.max(1.3,this.radius*.061);
    g.strokeStyle='#fff';
    g.stroke();
  }
  // The two lights meet ahead. Each half of the old outline falls away
  // with one of the new travellers.
  release({address,next,end,seated,dest},open) {
    const g=this.ink, r=this.radius;
    const tip=lerp(address,next,ease(open*1.45));
    const pieces=end.map(p=>along([0,address],p,open,.22));
    for (const p of pieces) this.wing(tip,p);
    for (const p of pieces) {
      const k=1-ease(open*1.7), side=Math.sign(p[0]);
      g.save();
      g.translate(this.x(p[0]),this.y(p[1]));
      g.rotate(side*open*1.8);
      g.globalAlpha=k;
      g.strokeStyle='#fff';
      g.lineWidth = Math.max(1.3,r*.061);
      g.beginPath();
      g.moveTo(0,-1.18*r*k);
      g.lineTo(side*r*k,.56*r*k);
      g.lineTo(0,.56*r*k);
      g.stroke();
      g.restore();
      this.dot(p,ease(open*3));
    }
    const form=ease((open-.46)/.36);
    if (form>0) this.table(tip,form);
    if (form<1) {
      for (const [u,v] of [seated,dest]) {
        this.dot([u*(1-form+Math.sin(open*4)),tip+(v-address)*(1-open)],.7*(1-form));
      }
    }
  }
  wing(tip,[u,v],weight=1) {
    const g = this.ink, x = this.x(0), y = this.y(tip);
    const dx = u*this.span, dy = this.y(v)-y;
    const span = Math.hypot(dx,dy);
    const opacity = weight*ease(span/(this.radius*3));
    if (opacity <= .001) return;
    const ribs = Math.round(Math.min(56,Math.max(26,this.span*.22)));
    g.strokeStyle = '#f6f6ef';
    for (let i=0;i<=ribs;i++) {
      const t = i/ribs;
      g.globalAlpha = opacity*(i===0 || i===ribs ? .79 : .16 + .22*(1-t)**3);
      g.lineWidth = i===0 ? 1.15 : .7;
      g.beginPath();
      g.moveTo(x,y);
      g.bezierCurveTo(x+dx*lerp(1.29,.03,t),y+dy*lerp(.16,.67,t),
                      x+dx*lerp(1.02,.36,t),y+dy*lerp(.27,.39,t),x+dx,y+dy);
      g.stroke();
    }
    g.globalAlpha=1;
  }
  trace(a,b,t,intensity) {
    const g=this.ink;
    if (!t || intensity<.005) return;
    g.strokeStyle = '#fff';
    g.lineWidth=.83;
    // A short fan behind the light, all ending at its current location.
    for (let rib=0;rib<9;rib++) {
      g.beginPath();
      g.globalAlpha=intensity*(rib===0 ? .75 : .18);
      for (let j=0;j<=32;j++) {
        const [u,v]=along(a,b,t*j/32,.18);
        g.lineTo(this.x(u),this.y(v+.017*rib*Math.sin(Math.PI*j/32)*t));
      }
      g.stroke();
    }
    g.globalAlpha=1;
  }
  draw(frame,ruler,camera,paths,t,open) {
    const g = this.ink;
    const {address,table,meeting,next,start,seated,dest,end,landing} = frame;
    g.clearRect(0,0,this.w,this.h);
    if (!this.pitch) return;
    g.save();
    this.camera=camera;
    if (this.wide) {
      g.translate(this.w,0);
      g.rotate(Math.PI/2);
    }
    this.rule(ruler,table && (open<.5 ? address : next));
    for (const path of paths) this.trace(path.a,path.b,1,.28*clamp(1-path.age/4));
    this.trace(start[0],dest,t,.95-.62*t);
    const traveller=along(start[0],dest,t,.18);
    if (!table) {
      this.dot(traveller,1.18);
    } else if (meeting && open>0) {
      if (next) {
        this.release(frame,open);
      } else {
        const centre = [0,address];
        this.trace(centre,end[0],open,.86);
        this.dot(along(centre,end[0],open,.18),1.18);
      }
    } else {
      const other=start[1] && along(start[1],end[0],t);
      if (other) this.wing(address,other);
      this.wing(address,traveller);
      this.table(address);
      if (seated) this.dot(seated,.7);
      if (other) this.dot(other);
      this.dot(traveller,landing ? 1-.3*t : 1);
    }
    g.restore();
  }
}

if (typeof module !== 'undefined') module.exports = {Ruler,plan};
