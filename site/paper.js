// One playhead, in seconds. Only the camera responds to the viewer.
(() => {
  'use strict';
  const canvas = document.querySelector('canvas');
  const c = canvas.getContext('2d', {alpha:false});
  if (!c) return;
  const {h, at, point, centre, crossing, width} = Fold;
  const road = new Passage.Road();
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const animate = document.querySelector('button');
  const paper = '#faf8f1', pencil = '#99988e', ink = '#262b2a', red = '#db3921';
  const clamp = (t,a,b) => Math.min(b, Math.max(t,a));
  const ease = x => x<=0 ? 0 : x>=1 ? 1 : x*x*(3-2*x);
  const mix = (a,b,t) => [a[0]+(b[0]-a[0])*t, a[1]+(b[1]-a[1])*t];
  let time = 169.82;
  const angle = -Math.PI/6, cos = Math.cos(angle), sin = Math.sin(angle);
  let w, height, pixel, homeScale, reachX, reachY;
  let x, y, scale, following = true;
  let first, last;
  canvas.hidden = false;
  document.querySelector('img').hidden = true;

  // Each first meeting moves the view a little. Spread the displacement over
  // several seconds so that a burst of arrivals cannot jerk the camera.
  function follow() {
    const from = Math.max(2,road.front-24);
    // Aim three places along the fold to compensate for the gentle lag.
    let prior = centre(at(from+3));
    x = prior[0]; y = prior[1];
    for (let i=from+1; i<=road.front; i++) {
      const next = centre(at(i+3));
      const weight = ease((time-road.tables[i].first)/14);
      x += (next[0]-prior[0])*weight;
      y += (next[1]-prior[1])*weight;
      prior = next;
    }
    y *= .76;
    x += .16;
    scale = homeScale;
  }
  function bounds() {
    x = clamp(x, 0, at(road.front).x + 1 + w*.4/scale);
    y = clamp(y, -5, 5);
  }
  function dot([a,b], r, color) {
    c.beginPath();
    c.arc(a,b,r,0,2*Math.PI);
    c.fillStyle = color;
    c.fill();
  }
  function triangle(tile, ratio) {
    const x = 2*h*(1-ratio)/3;
    c.moveTo(...point(tile,x,0));
    c.lineTo(...point(tile,x+ratio*h,ratio/2));
    c.lineTo(...point(tile,x+ratio*h,-ratio/2));
    c.closePath();
  }
  function seat(tile, side) {
    return point(tile,.55,.115*side);
  }
  function meeting(v, table) {
    const age = time-table.cut, lost = time-table.spent;
    if (age<1.6) {
      const opening = ease(age/.32);
      c.globalAlpha = (1-ease((age-.56)/1.04)) * (1-ease(lost/.68));
      c.beginPath();
      triangle(v,-.5*opening);
      c.strokeStyle = ink;
      c.lineWidth = 1.45/scale;
      c.stroke();
      if (age<.32) dot(mix(centre(v),point(v,.72,.25),opening),.059,red);
    }
    if (lost>=0) {
      c.globalAlpha = 1-ease(lost/.85);
      c.beginPath();
      triangle(v,1-ease(lost/.85));
      c.strokeStyle = pencil;
      c.lineWidth = .95/scale;
      c.stroke();
      dot(centre(v),.056*(1-ease(lost/.65)),ink);
    }
    c.globalAlpha = 1;
  }

  function tables() {
    // Stroke all shared edges at once. A spent table leaves no outline.
    const visible = [];
    c.beginPath();
    for (let i=first; i<last; i++) {
      const v = at(i);
      if (Math.abs(v.x-x)>reachX+1 || Math.abs(v.y-y)>reachY+1) continue;
      const table = road.table(i);
      if (time-table.spent>=.85) continue;
      if (table.seat!==Passage.GONE) triangle(v,1);
      visible.push([v,table]);
    }
    c.lineWidth = clamp(.0085*scale,.58,1.2)/scale;
    c.strokeStyle = pencil;
    c.stroke();
    for (const [v,table] of visible) {
      if (time-table.cut<1.6 || time>=table.spent) meeting(v,table);
      if (table.seat===Passage.LEFT || table.seat===Passage.RIGHT) {
        dot(seat(v,table.seat),clamp(.044*scale,1.15,15)/scale,ink);
      }
    }
  }
  function returning(f,t) {
    const v = at(f.i);
    const corner = f.side===Passage.LEFT ? point(v,.29,0) : point(v,.72,-.25);
    const p = t<.13 ? mix(centre(v),corner,ease(t/.13)) :
      mix(corner,seat(v,f.side),ease((t-.22)/.78));
    dot(p,.041,ink);
  }
  function traveller(f,t) {
    let p = crossing(f.i-1,t);
    // Give each traveller a fixed widthwise position on the invisible
    // road. Even a dense procession can round a turn several abreast.
    const a = crossing(f.i-1,Math.max(0,t-.001));
    const b = crossing(f.i-1,Math.min(1,t+.001));
    const dx = b[0]-a[0], dy = b[1]-a[1];
    const lane = .42*(f.lane*.61803398875%1-.5) / Math.hypot(dx,dy);
    p = [p[0]-dy*lane,p[1]+dx*lane];
    if (t<.29 && f.source!=='pass') {
      const v = at(f.i-1);
      const start = f.source==='cut' ? point(v,.72,.25) : seat(v,f.side);
      p = mix(start,p,ease(t/.29));
    } else if (t>.72 && road.table(f.i).seat!==Passage.GONE) {
      p = mix(p,seat(at(f.i),f.side),ease((t-.72)/.28));
    }
    const r = clamp(.048*scale,1.65,19)/scale;
    dot(p,r+clamp(.011*scale,.7,2.5)/scale,paper);
    dot(p,r,red);
  }
  function draw() {
    road.advance(time);
    if (following) follow();
    reachX = (w*cos+height*Math.abs(sin))/(2*scale);
    reachY = (height*cos+w*Math.abs(sin))/(2*scale);
    first = Math.max(0,Math.floor((x-reachX-4)/3)*width);
    last = (Math.ceil((x+reachX+4)/3)+1)*width;
    c.setTransform(1,0,0,1,0,0);
    c.fillStyle=paper;
    c.fillRect(0,0,canvas.width,canvas.height);
    c.setTransform(pixel,0,0,pixel,pixel*w/2,pixel*height/2);
    c.rotate(angle);
    c.scale(scale,scale);
    c.translate(-x,-y);
    c.lineJoin = 'round';
    tables();
    for (const f of road.traffic) {
      if (f.i<first || f.i>last || time<f.start) continue;
      const t = (time-f.start)/f.duration;
      if (f.source==='local') returning(f,t);
      else traveller(f,t);
    }
  }

  let frame, previous, moving;
  function tick(now) {
    frame = null;
    if (moving && previous!=null) time += (now-previous)*.00062;
    previous = now;
    draw();
    if (moving) queue();
  }
  function queue() {
    if (!frame && !document.hidden) frame = requestAnimationFrame(tick);
  }
  function restart() {
    cancelAnimationFrame(frame);
    frame = previous = null;
    queue();
  }
  function setMotion(optIn=false) {
    moving = optIn || !still.matches;
    animate.hidden = moving;
    restart();
  }
  function resize() {
    w = canvas.clientWidth;
    height = canvas.clientHeight;
    pixel = Math.min(devicePixelRatio||1, 2.5);
    canvas.width = Math.round(w*pixel);
    canvas.height = Math.round(height*pixel);
    const zoom = scale/homeScale;
    homeScale = Math.max(w/11, height/9.2);
    if (!following) {
      scale = homeScale*zoom;
      bounds();
    }
    draw();
  }

  function reset() {
    following = true;
    queue();
  }
  function move(factor, from, to=from) {
    following = false;
    const next = clamp(scale*factor, homeScale*.32, homeScale*4);
    const dx = (from[0]-w/2)/scale - (to[0]-w/2)/next;
    const dy = (from[1]-height/2)/scale - (to[1]-height/2)/next;
    x += cos*dx + sin*dy;
    y += cos*dy - sin*dx;
    scale = next;
    bounds();
    queue();
  }

  const contacts = new Map();
  let tap, lastTap;
  function fingers() {
    const [a,b] = contacts.values();
    return {mid:mix(a,b,.5), span:Math.max(6,Math.hypot(a[0]-b[0],a[1]-b[1]))};
  }
  canvas.addEventListener('pointerdown', e => {
    if (e.button!==0 || contacts.size===2) return;
    canvas.setPointerCapture(e.pointerId);
    contacts.set(e.pointerId,[e.clientX,e.clientY]);
    tap = contacts.size===1 ? e : null;
    if (!tap) lastTap = null;
  });
  canvas.addEventListener('pointermove', e => {
    const old = contacts.get(e.pointerId);
    if (!old) return;
    const pos = [e.clientX,e.clientY];
    if (tap && Math.hypot(pos[0]-tap.clientX,pos[1]-tap.clientY)<5) return;
    tap = null;
    const start = contacts.size===2 ? fingers() : null;
    contacts.set(e.pointerId,pos);
    if (start) {
      const end = fingers();
      move(end.span/start.span,start.mid,end.mid);
    } else move(1,old,pos);
  });
  function release(e) {
    if (!contacts.delete(e.pointerId)) return;
    if (tap && e.type==='pointerup' && e.timeStamp-tap.timeStamp<320) {
      if (lastTap && e.timeStamp-lastTap.timeStamp<350 &&
          Math.hypot(e.clientX-lastTap.clientX,e.clientY-lastTap.clientY)<25) {
        lastTap = null;
        reset();
      } else lastTap = e;
    } else lastTap = null;
    tap = null;
  }
  for (const name of ['pointerup','pointercancel','lostpointercapture']) canvas.addEventListener(name,release);
  canvas.addEventListener('wheel', e => {
    e.preventDefault();
    const unit = e.deltaMode===1 ? 16 : e.deltaMode===2 ? height : 1;
    move(Math.exp(clamp(-e.deltaY*unit*(e.ctrlKey ? .01 : .002),-.65,.65)), [e.clientX,e.clientY]);
  },{passive:false});

  // Safari also supplies gesture events for a trackpad pinch.
  let pinch = 1;
  canvas.addEventListener('gesturestart', e => { e.preventDefault(); pinch=e.scale; });
  canvas.addEventListener('gesturechange', e => {
    e.preventDefault();
    if (!contacts.size && pinch && e.scale>0) {
      move(e.scale/pinch,Number.isFinite(e.clientX) ? [e.clientX,e.clientY] : [w/2,height/2]);
    }
    pinch = e.scale;
  });
  document.addEventListener('keydown', e => {
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    const step = e.shiftKey ? 12 : 50;
    switch (e.key) {
      case 'ArrowLeft': move(1,[0,0],[step,0]); break;
      case 'ArrowRight': move(1,[0,0],[-step,0]); break;
      case 'ArrowUp': move(1,[0,0],[0,step]); break;
      case 'ArrowDown': move(1,[0,0],[0,-step]); break;
      case '+': case '=': move(1.25,[w/2,height/2]); break;
      case '-': move(.8,[w/2,height/2]); break;
      case 'Home': case '0': reset(); break;
      default: return;
    }
    e.preventDefault();
  });
  document.addEventListener('visibilitychange',restart);
  still.addEventListener('change',() => setMotion());
  animate.addEventListener('click', e => {
    setMotion(true);
    if (e.detail===0) canvas.focus({preventScroll:true});
  });
  window.addEventListener('resize',resize);
  resize();
  setMotion(new URLSearchParams(location.search).get('motion')==='on');
})();
