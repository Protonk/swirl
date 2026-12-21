// One unit along the drawing for each Fibonacci address. Intermediate
// words get a position only after the integer calculation has finished.
const Drawing = (() => {
  'use strict';
  const {addresses, edge} = Thirteen;
  const clamp = x => Math.min(1, Math.max(0, x));
  function ease(x) {
    const t = clamp(x);
    return t*t*(3-2*t);
  }
  const {PI, sin, cos} = Math;
  const paper = '#090909', white = '#fafaf7';

  function index(n) {
    if (n > edge) return 15 + Math.log(n / edge) / Math.log((1+Math.sqrt(5))/2);
    const i = addresses.findIndex(a => a >= n);
    return addresses[i] === n ? i : i-1 + (n-addresses[i-1]) / (addresses[i]-addresses[i-1]);
  }

  function layout(w, h, offset, spread, focus) {
    const wide = w >= h;
    const length = wide ? w : h, breadth = wide ? h : w;
    const step = length / 16.65;
    const size = Math.min(29, step * .38, breadth * .057) * (1 - .09 * spread);
    const middle = breadth * (.5 + offset*.215);
    const swing = Math.min(.25*breadth, .19*length) * (1 - .58*spread);
    const bow = Math.min(step*.68, breadth*(.115-.045*spread));
    // Stretch the first three intervals during the exchange. The addresses
    // stay in order and the ends stay put, even with the roads superposed.
    function point(i, across = 0, along = 0) {
      const place = i + focus * 1.13 * Math.min(i,(15-i)/4);
      const t = place / 15;
      const u = length*.5 + step*(place-7.5) + along;
      const v = middle + swing * sin(2.54*PI*t-.79) + across;
      return wide ? [u, v] : [v, length-u];
    }
    return {point, wide, step, size, bow, offset, spread, focus, breadth};
  }

  function circle(c, x, y, r) {
    c.beginPath();
    c.arc(x,y,r,0,2*PI);
    c.fill();
  }

  function glow(c, x, y, r, strength) {
    const halo = c.createRadialGradient(x,y,0,x,y,r);
    halo.addColorStop(0,'rgba(255,255,250,' + strength + ')');
    halo.addColorStop(.24,'rgba(255,255,250,' + strength*.34 + ')');
    halo.addColorStop(.68,'rgba(255,255,250,' + strength*.06 + ')');
    halo.addColorStop(1,'rgba(255,255,250,0)');
    c.fillStyle = halo;
    circle(c,x,y,r);
  }

  // Fine rulings between the tables. The ink of a traveller follows one
  // of these bows. A return to the same table takes a loop beside it.
  function lines(c, view) {
    const {point,bow} = view;
    c.lineWidth = .75;
    c.strokeStyle = white;
    for (let j = -8; j<=8; j++) {
      const lane = j / 8;
      c.globalAlpha = j === 0 ? .26 : .052 + .11*Math.pow(Math.abs(lane),5);
      c.beginPath();
      c.moveTo(...point(0));
      for (let k=1; k<=15*22; k++) {
        const i = k/22;
        c.lineTo(...point(i, bow*lane*sin(i*PI)));
      }
      c.stroke();
    }
    c.globalAlpha = 1;
  }

  function travel(c, view, event, progress, opacity) {
    const {point,bow,step,size,focus} = view;
    const start = index(event.from), end = index(event.word);
    const side = event.slip[0] < event.slip[1] ? 1 : -1;
    const lane = side * (end < start ? 1 : .7);
    const loop = start === end;
    function pos(t) {
      if (loop) {
        // Keep each loop on the side away from its address label.
        const curl = view.offset<0 ? 1 : -1;
        return point(start, curl*bow*.59*(1-cos(2*PI*t)), step*.32*sin(2*PI*t));
      }
      const i = start + (end-start)*t;
      return point(i, lane*bow*sin(i*PI));
    }
    const t = clamp(progress);
    const r = Math.max(2.6,size*.18) * (end < start ? 1.32 : 1) * (1+focus*(end<=3 ? .52 : -.28));
    c.strokeStyle = white;
    const length = Math.min(.67, .85/(Math.abs(end-start) || 1));
    // Three overlapping tapered strokes avoid seams at the sample points.
    for (let k=0; k<3; k++) {
      c.globalAlpha = opacity * (.26+.08*k);
      c.lineWidth = r*(.24+.22*k);
      c.beginPath();
      for (let j=0; j<=22; j++) {
        const p = pos(clamp(t-length*(1-.33*k)*j/22));
        if (j===0) c.moveTo(...p);
        else c.lineTo(...p);
      }
      c.stroke();
    }
    const [x,y] = pos(t);
    c.globalAlpha = opacity;
    glow(c,x,y,6*r,.53);
    c.fillStyle = '#fff';
    circle(c,x,y,r);
    c.globalAlpha = 1;
  }

  function triangle(c, r) {
    c.beginPath();
    c.moveTo(0,-r);
    c.lineTo(.866*r,.5*r);
    c.lineTo(-.866*r,.5*r);
    c.closePath();
  }

  function table(c, view, i, guest, age, collapse, highlight) {
    const {size,wide,point,offset,spread,focus} = view;
    const r = size*(1+focus*(i<=3 ? .42 : -.22));
    const [x,y] = point(i);
    const exists = guest !== undefined;
    const hit = 1 - ease(age/.85);
    const spent = collapse && age < .68;
    c.save();
    c.translate(x,y);
    if (hit>0) {
      glow(c,0,0,r*3.1,hit*.34);
      c.strokeStyle = white;
      c.globalAlpha = hit*.54;
      c.lineWidth = 1;
      triangle(c,r*(1+1.56*(1-hit)));
      c.stroke();
      c.globalAlpha = 1;
    }
    if (exists || spent) {
      c.globalAlpha = exists ? 1 : hit;
      triangle(c,r * (exists ? 1 : hit));
      c.fillStyle = paper;
      c.fill();
      c.strokeStyle = white;
      c.lineWidth = 1.3 + hit*1.5;
      c.stroke();
      if (guest) {
        const left = guest[0] > guest[1];
        c.fillStyle = white;
        circle(c,(left ? -.24 : .24)*r,.09*r,r*.19);
      }
    }
    c.globalAlpha = 1;
    const direction = offset < 0 ? -1 : 1;
    const font = Math.max(12,Math.min(22,r));
    c.font = (highlight ? 'italic ' : '') + font*(highlight?1.3:1)+'px Georgia, serif';
    c.fillStyle = white;
    c.globalAlpha = Math.max(hit, highlight ? 1 : exists ? .84 : .38);
    c.textAlign = wide ? 'center' : direction===1 ? 'left' : 'right';
    c.textBaseline = 'middle';
    const space = Math.max(r+font*.84,view.bow*1.18+font*.45);
    if (offset<0 && spread<.3) c.globalAlpha *= ease(spread/.3);
    const label = String(addresses[i]);
    const room = direction<0 ? (wide ? y : x) : view.breadth-(wide ? y : x);
    const padding = wide ? font*.72 : c.measureText(label).width + 7;
    const shift = direction * Math.min(space-(wide ? 0 : 3),room-padding);
    const tx = wide ? 0 : shift, ty = wide ? shift : 0;
    c.strokeStyle = paper;
    c.lineWidth = 4;
    c.strokeText(label,tx,ty);
    c.fillText(label,tx,ty);
    c.restore();
  }

  function sheet(c, view, road, phase) {
    const {frame:sweep, last:previous, next} = road;
    const elapsed = phase*sweep.duration;
    const tables = new Map(sweep.before);
    const impacts = new Map();
    function inspect(frame, time) {
      if (!frame) return;
      frame.events.forEach(ev => {
        if (ev.word>edge) return;
        const age = time - ev.end;
        if (age < 0) return;
        const gone = ev.seat===undefined;
        if (frame===sweep) {
          if (gone) tables.delete(ev.word);
          else tables.set(ev.word,ev.seat);
        }
        if (!gone || ev.spent || ev.word===5) impacts.set(ev.word,{age,collapse:ev.spent});
      });
    }
    if (previous) inspect(previous,previous.duration+elapsed);
    inspect(sweep,elapsed);
    c.save();
    lines(c,view);
    for (let i=0; i<addresses.length; i++) {
      const e = addresses[i], impact = impacts.get(e);
      table(c,view,i,tables.get(e),impact?.age ?? Infinity,impact?.collapse,
            e===13 && sweep.number===15);
    }
    function flights(frame,time) {
      for (const ev of frame.events) {
        if (ev.from>edge || time<ev.start || time>=ev.end) continue;
        const t = (time-ev.start)/(ev.end-ev.start);
        const opacity = ev.word>edge ? 1-ease(t) : 1;
        travel(c,view,ev,t,opacity);
      }
    }
    flights(sweep,elapsed);
    flights(next,elapsed-sweep.duration);
    c.restore();
  }

  class Plate {
    constructor(canvas) {
      this.canvas = canvas;
      this.ctx = canvas.getContext('2d', {alpha:false});
      this.resize();
    }

    resize() {
      const ratio = Math.min(devicePixelRatio || 1, 2.5);
      this.w = this.canvas.clientWidth;
      this.h = this.canvas.clientHeight;
      this.wide = this.w>=this.h;
      this.canvas.width = Math.round(this.w*ratio);
      this.canvas.height = Math.round(this.h*ratio);
      this.ctx.setTransform(ratio,0,0,ratio,0,0);
      this.ctx.lineJoin = this.ctx.lineCap = 'round';
    }

    draw(roads, phase, spread) {
      const {ctx:c,w,h} = this;
      if (!w || !h) return;
      c.fillStyle = paper;
      c.fillRect(0,0,w,h);
      const now = roads[0].frame.number + phase;
      const focus = ease((now-13)/1.95) * (1-ease((now-18)/4));
      for (const [i, road] of roads.entries()) {
        if (i===0 && spread===0 && road.frame.number<=14) continue;
        const view = layout(w,h,i ? spread : -spread,spread,focus);
        sheet(c,view,road,phase);
      }
    }
  }
  return Plate;
})();
