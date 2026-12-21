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
    this.feet=[];
    this.positions=new Map();
    this.travels=new Map();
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
  hit(x,y,tables=false) {
    let found=null, best=Math.max(21,this.r*1.18);
    for (const point of this.hits) {
      if (tables && point.piece.pair) continue;
      const d=Math.hypot(x-point.x,y-point.y);
      if (d<best) { found=point; best=d; }
    }
    return found;
  }
  // Use the actual outline for the sum shortcut, not the generous
  // grab radius or the guest's loose thread on a different row.
  aim(x,y) {
    let found=null, best=Infinity;
    for (const point of this.hits) {
      if (point.piece.pair) continue;
      const dy=y-point.y, dx=Math.abs(x-point.x), r=this.r;
      const width=r*Scale.clamp((dy/r+1.18)/1.74,0,1);
      const distance=Math.hypot(dx,dy);
      if (dy>=-1.18*r-3 && dy<=.56*r+3 && dx<=width+3 && distance<best) {
        found=point;
        best=distance;
      }
    }
    return found;
  }
  origin(x,y,marks) {
    let found=null, best=Math.max(8,this.r*.7);
    for (const foot of this.feet) {
      const d=Math.hypot(x-foot.x,y-foot.y);
      if (d<best) { found=foot; best=d; }
    }
    return found || Scale.nearest(marks,y);
  }
  pin(point) {
    return {x:point.x/this.w,index:this.view.centre+(this.h/2-point.y)/Scale.pitch(this.h,this.view.zoom)};
  }
  project(point) {
    return {x:point.x*this.w,y:Scale.y(this.view,this.h,point.index)};
  }
  snapshot() {
    return {positions:new Map(this.positions),travels:new Map(this.travels)};
  }
  restore(state) {
    this.positions=new Map(state?.positions);
    this.travels=new Map(state?.travels);
  }
  // Retarget the remaining part of a flight from the position it has
  // already reached. With no clock progress it cannot change position,
  // even if a different table becomes the destination.
  travel(previous,piece,phase,start,end,t,tx=t) {
    const before=previous.get(piece);
    let from=start, origin=this.pin(start), dy=t, dx=tx;
    if (before?.phase===phase && t>=before.t) {
      from=this.project(before.position);
      origin=before.origin;
      dy=before.t<1 ? (t-before.t)/(1-before.t) : 0;
      dx=before.tx<1 ? (tx-before.tx)/(1-before.tx) : 0;
    }
    const pos={x:Ink.mix(from.x,end.x,dx),y:Ink.mix(from.y,end.y,dy)};
    this.travels.set(piece,{phase,t,tx,origin,position:this.pin(pos)});
    return pos;
  }
  guide(marks,selected,hover,extra) {
    const {g,w,margin}=this;
    const font=Scale.clamp(w*.046,15,22);
    g.font=font+'px Georgia,serif';
    g.textAlign='center';
    g.textBaseline='middle';
    const count=Math.max(6,Math.round((w-margin*2)/17));
    const numbers=new Set(marks.map(m=>m.n));
    const added=[...extra].filter(n=>!numbers.has(n)).map(n=>({n,y:this.y(n)}))
      .filter(m=>m.y>=0 && m.y<=this.h);
    for (const m of marks.concat(added)) {
      const on=selected.has(m.n);
      g.globalAlpha=1;
      g.fillStyle=on ? '#fff' : m.n===hover ? '#e4e4df' : m.major ? '#a3a39e' : '#73736f';
      const text=m.n<100000n ? String(m.n) : m.major ? 'F'+m.index : Ink.short(m.n);
      if (!numbers.has(m.n) || !added.some(a=>Math.abs(a.y-m.y)<font)) {
        g.fillText(text,margin*.85,Scale.clamp(m.y,font*.56,this.h-font*.56),margin*1.5);
      }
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
  foot(x,pair,r=this.r) {
    const dx=Ink.side(pair)*r;
    const n=pair[0]<pair[1] ? pair[0] : pair[1];
    return {x:Scale.clamp(x+dx*2.65,3,this.w-3),y:this.y(n),n};
  }
  guest(x,y,pair,r=this.r) {
    if (!pair) return null;
    const dx=Ink.side(pair)*r;
    const dot={x:x+dx*.36,y:y+r*.13};
    this.thread(this.foot(x,pair,r),dot,false,.82);
    return dot;
  }
  triangle(x,y,dot,r=this.r,outline=null) {
    const g=this.g;
    g.beginPath();
    g.moveTo(x,y-r*1.18);
    g.lineTo(x-r,y+r*.56);
    g.lineTo(x+r,y+r*.56);
    g.closePath();
    if (outline===null) {
      g.fillStyle='#090909';
      g.fill();
    } else g.globalAlpha=outline;
    g.strokeStyle='#f7f7ef';
    g.lineWidth=1.5;
    g.stroke();
    g.globalAlpha=1;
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
  pencilTable(piece,rows,strength) {
    const point={x:this.x(piece.lane),y:this.y(piece.n)};
    this.place(rows,point);
    this.triangle(point.x,point.y,this.guest(point.x,point.y,piece.guest),this.r,strength);
  }
  draw({field,view,marks,hands,selection,frozen,step,progress,echoes,opening}) {
    const {g,w,h,r}=this;
    this.view=view;
    this.hits=[];
    this.feet=[];
    const previous=this.travels;
    this.travels=new Map();
    this.positions=new Map();
    g.clearRect(0,0,w,h);
    const seats=new Map(), desk=new Map();
    const rows=new Map();
    for (const t of field.tables) {
      const point={x:this.x(t.lane),y:this.y(t.n)};
      if (t===opening?.made) point.y=Ink.mix(this.y(opening.seat.n),point.y,opening.t);
      this.place(rows,point);
      desk.set(t,point);
      if (t.guest) this.feet.push(this.foot(point.x,t.guest));
      if (!seats.has(t.n)) seats.set(t.n,point);
    }
    const extra=new Set();
    for (const hand of hands) {
      if (hand.table) extra.add(hand.table.n);
      for (const n of hand.path || []) extra.add(n);
      for (const p of hand.draft?.pieces || []) for (const n of p.pair) extra.add(n);
    }
    const selected=new Set(extra);
    for (const t of field.tables) selected.add(t.n);
    this.guide(marks,selected,selection,extra);
    const tableRows=new Map([...rows].map(([y,slots])=>[y,new Set(slots)]));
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
      const emerging=opening?.out.includes(p);
      if (emerging) {
        Object.assign(pos,this.travel(previous,p,opening.seat,
          {x:opening.x,y:this.y(opening.seat.n)},start,opening.t));
      }
      if (p===step?.source) {
        const end=step.seat ? desk.get(step.seat) : this.free(step.out[0],seats);
        route={x:start.x,from:Paper.high(p.pair),end:end.x,to:step.word};
        if (!emerging) {
          const t=progress;
          Object.assign(pos,this.travel(previous,p,p,start,end,t,t*t*(3-2*t)));
          route.x=this.project(this.travels.get(p).origin).x;
        }
      }
      if (frozen?.has(p)) {
        Object.assign(pos,this.project(frozen.get(p)));
        if (this.travels.has(p)) this.travels.get(p).position=frozen.get(p);
      }
      this.positions.set(p,this.pin(pos));
      if (p===step?.source && !emerging) {
        this.thread(this.project(this.travels.get(p).origin),pos,false,.87);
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
    // Preview the pieces themselves using the same spacing and side
    // as the real queue. Retracing a lane makes another light rather
    // than painting over the first. Nothing here enters the hit map.
    for (const hand of hands) {
      if (hand.table) this.pencilTable(hand.table,tableRows,.76);
      else if (hand.piece) {
        const {piece,x,y}=hand;
        if (piece.pair) this.light(x,y,r*.35);
        else this.triangle(x,y,this.guest(x,y,piece.guest,r*1.24),r*1.24);
      } else if (hand.draft) {
        const {pieces,aimed}=hand.draft;
        for (const [i,piece] of pieces.entries()) {
          const pos=this.free(piece,seats);
          this.place(rows,pos);
          const low=piece.pair[0]+piece.pair[1]-Paper.high(piece.pair);
          this.thread({x:this.x(piece.lane),y:this.y(low)},pos,false,.68);
          const target=aimed && i===pieces.length-1 ?
            desk.get(hand.target.piece) || {x:hand.target.x,y:this.y(hand.target.piece.n)} : pos.target;
          if (target) this.thread(target,pos,true,.78);
          this.light(pos.x,pos.y);
        }
      }
    }
    return route;
  }
}
