// Drawing coordinates and hit targets live here. A lane only puts ink
// across the paper. All meetings are decided by Paper.call.
class Ink {
  static mix(a,b,t) { return a+(b-a)*t; }
  static side([a,b]) { return a>b ? -1 : 1; }
  static short(n) {
    const digits=String(n);
    return digits.length<=5 ? digits : digits.slice(0,2)+'…'+digits.slice(-2);
  }
  constructor(canvas) {
    this.canvas=canvas;
    this.g=canvas.getContext('2d');
    this.hits=[];
    this.resize();
  }
  resize() {
    const {width,height}=this.canvas.getBoundingClientRect();
    this.w=Math.max(1,width);
    this.h=Math.max(1,height);
    this.margin=Scale.clamp(this.w*.1,38,84);
    this.r=Scale.clamp(Math.min(this.h/35,this.w/22),12,24);
    const d=Math.min(window.devicePixelRatio || 1,2.5);
    this.canvas.width=Math.round(this.w*d);
    this.canvas.height=Math.round(this.h*d);
    this.g.setTransform(d,0,0,d,0,0);
  }
  x(lane) { return this.margin*1.9+(this.w-3.8*this.margin)*lane/1000; }
  lane(x) {
    if (x<=this.margin*1.38) return 500;
    return Math.round(1000*Scale.clamp((x-this.x(0))/(this.x(1000)-this.x(0)),0,1));
  }
  y(n) { return Scale.y(this.view,this.h,Scale.rank(n)); }
  hit(x,y) {
    let found=null, best=Math.max(21,this.r*1.18);
    for (const point of this.hits) {
      const d=Math.hypot(x-point.x,y-point.y);
      if (d<best) { found=point; best=d; }
    }
    return found;
  }
  guide(marks,selected,hover) {
    const {g,w,margin}=this;
    g.font=Scale.clamp(w*.046,15,22)+'px Georgia,serif';
    g.textAlign='center';
    g.textBaseline='middle';
    const count=Math.max(6,Math.round((w-margin*2)/17));
    for (const m of marks) {
      const on=selected.has(m.n);
      g.globalAlpha=1;
      g.fillStyle=on ? '#fff' : m.n===hover ? '#e4e4df' : m.major ? '#a3a39e' : '#73736f';
      const text=m.n<100000n ? String(m.n) : m.major ? 'F'+m.index : Ink.short(m.n);
      g.fillText(text,margin*.85,m.y,margin*1.5);
      g.globalAlpha=on ? .47 : m.major ? .24 : .17;
      for (let j=0;j<=count;j++) {
        const x=margin*1.75+(w-margin*2.3)*j/count;
        const r=j===0 || j===count ? 2.8 : .85;
        g.fillRect(x-r,m.y-.75,2*r,1.5);
      }
    }
    g.globalAlpha=1;
  }
  light(x,y,r=this.r*.26) {
    const g=this.g;
    const halo=g.createRadialGradient(x,y,0,x,y,r*6);
    halo.addColorStop(0,'#fffffbb0');
    halo.addColorStop(.26,'#fffffb38');
    halo.addColorStop(1,'#fffffb00');
    g.fillStyle=halo;
    g.fillRect(x-r*6,y-r*6,r*12,r*12);
    g.fillStyle='#fff';
    g.beginPath();
    g.arc(x,y,r,0,2*Math.PI);
    g.fill();
  }
  // The dot takes the side of the larger entry. The free end stays on
  // the smaller entry's row, even between marks or while the table is held.
  guest(x,y,pair,r=this.r) {
    if (!pair) return null;
    const dx=Ink.side(pair)*r;
    const dot={x:x+dx*.36,y:y+r*.13};
    const lower=pair[0]<pair[1] ? pair[0] : pair[1];
    const foot={x:Scale.clamp(x+dx*2.65,3,this.w-3),y:this.y(lower)};
    this.thread(foot,dot,false,.82);
    return dot;
  }
  triangle(x,y,dot,r=this.r) {
    const g=this.g;
    g.beginPath();
    g.moveTo(x,y-r*1.18);
    g.lineTo(x-r,y+r*.56);
    g.lineTo(x+r,y+r*.56);
    g.closePath();
    g.fillStyle='#090909';
    g.fill();
    g.strokeStyle='#f7f7ef';
    g.lineWidth=1.5;
    g.stroke();
    if (dot) this.light(dot.x,dot.y,r*.193);
  }
  // A silk wing to a reachable table, a narrower thread in open space.
  thread(a,b,wing,strength=1) {
    const g=this.g;
    const dx=b.x-a.x, dy=b.y-a.y;
    const count=wing ? 24 : 9;
    if (Math.max(a.y,b.y)<-40 || Math.min(a.y,b.y)>this.h+40) return;
    g.strokeStyle='#f9f9f4';
    for (let j=0;j<=count;j++) {
      const t=j/count;
      g.globalAlpha=strength*(j===0 ? .8 : j===count ? .5 : .2);
      g.lineWidth=j===0 ? 1.05 : .73;
      g.beginPath();
      g.moveTo(a.x,a.y);
      if (wing) {
        g.bezierCurveTo(a.x+dx*(1.27-1.24*t),a.y+dy*(.16+.51*t),
                        a.x+dx*(1.02-.66*t),a.y+dy*(.27+.12*t),b.x,b.y);
      } else {
        g.bezierCurveTo(a.x+dx*(.06+.32*t),a.y+dy*.55,
                        a.x+dx*(.62+.32*t),a.y+dy*.45,b.x,b.y);
      }
      g.stroke();
    }
    g.globalAlpha=1;
  }
  free(p,seats) {
    const [a,b]=p.pair;
    const target=seats.get(a+b) || seats.get(a+b+Paper.high(p.pair));
    const hand=Ink.side(p.pair);
    const spread=Math.min(65,this.w*.088)+(target ? this.w*.165 : 0);
    return {x:Scale.clamp(this.x(p.lane)+hand*spread,this.margin*1.53,this.w-this.r),
            y:this.y(Paper.high(p.pair)),target};
  }
  // Allocate by projected position. Different integers and different
  // slips can hit the same pixel. Try both sides before stacking.
  place(rows,point) {
    const {w,h,r}=this;
    if (point.y<-r || point.y>h+r) return;
    const y=Math.round(point.y), left=this.margin*1.53, right=w-r;
    const spacing=Math.max(24,1.6*r);
    const taken=rows.get(y) || new Set();
    rows.set(y,taken);
    const key=x=>Math.round((x-left)/spacing);
    for (let i=0;i<=Math.ceil((right-left)/spacing);i++) {
      for (const x of [point.x+i*spacing,point.x-i*spacing]) {
        if (x>=left && x<=right && !taken.has(key(x))) {
          taken.add(key(x));
          point.x=x;
          return;
        }
      }
    }
  }
  draw({field,view,marks,hands,hover,step,progress,echoes,opening}) {
    const {g,w,h,r}=this;
    this.view=view;
    this.hits=[];
    g.clearRect(0,0,w,h);
    const selected=new Set(hands.flatMap(hand=>hand.path || []));
    for (const t of field.tables) selected.add(t.n);
    this.guide(marks,selected,hover);
    const seats=new Map(), desk=new Map();
    const rows=new Map();
    for (const t of field.tables) {
      const point={x:this.x(t.lane),y:this.y(t.n)};
      if (t===opening?.made) point.y=Ink.mix(this.y(opening.seat.n),point.y,opening.t);
      this.place(rows,point);
      desk.set(t,point);
      if (!seats.has(t.n)) seats.set(t.n,point);
    }
    for (const trail of echoes) {
      this.thread({x:trail.x,y:this.y(trail.from)}, {x:trail.end,y:this.y(trail.to)},false,trail.strength);
    }
    const lights=[];
    let route=null;
    for (const p of field.queue) {
      const [a,b]=p.pair;
      const pos=this.free(p,seats), target=pos.target;
      this.place(rows,pos);
      const start={...pos};
      if (opening?.out.includes(p)) {
        pos.y=Ink.mix(this.y(opening.seat.n),pos.y,opening.t);
        pos.x=Ink.mix(opening.x,pos.x,opening.t);
      }
      if (p===step?.source) {
        const end=step.seat ? desk.get(step.seat) : this.free(step.out[0],seats);
        route={x:start.x,from:Paper.high(p.pair),end:end.x,to:step.word};
        const t=progress;
        pos.y=Ink.mix(pos.y,end.y,t);
        pos.x=Ink.mix(pos.x,end.x,t*t*(3-2*t));
        this.thread(start,pos,false,.87);
      }
      if (target) this.thread(target,pos,true);
      else this.thread({x:this.x(p.lane),y:this.y(a<b?a:b)},pos,false,.53);
      if (pos.y>=-r && pos.y<=h+r) lights.push({...pos,piece:p});
    }
    // Lay down all threads before the outlines, including the ends of
    // threads whose tables have moved just outside the window.
    for (const [piece,point] of desk) {
      point.dot=this.guest(point.x,point.y,piece.guest);
    }
    for (const [piece,{x,y,dot}] of desk) {
      if (y<-r || y>h+r) continue;
      this.triangle(x,y,dot);
      this.hits.push({x,y,piece});
    }
    for (const light of lights) {
      this.light(light.x,light.y);
      this.hits.push(light);
    }
    for (const hand of hands) {
      if (hand.piece) {
        const {piece,x,y}=hand;
        if (piece.pair) this.light(x,y,r*.35);
        else this.triangle(x,y,this.guest(x,y,piece.guest,r*1.24),r*1.24);
      } else if (hand.path) {
        const {path,x,y}=hand;
        const end={x,y:this.y(path[path.length-1])};
        let prev={x:hand.startX,y:this.y(path[0])};
        for (let i=1;i<path.length;i++) {
          const pt={x:Ink.mix(hand.startX,x,i/(path.length-1)),y:this.y(path[i])};
          this.thread(prev,pt,false,.82);
          prev=pt;
        }
        if (path.length===1) this.triangle(end.x,end.y,null);
        else this.light(end.x,end.y);
        g.strokeStyle='#efefef66';
        g.lineWidth=.85;
        g.beginPath();
        for (const [px,py] of hand.points) g.lineTo(px,py);
        g.lineTo(x,y);
        g.stroke();
      }
    }
    return route;
  }
}
