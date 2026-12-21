(() => {
  'use strict';
  const el = id => document.getElementById(id);
  const field = el('field'), split = el('split'), animate = el('animate');
  const caption = el('caption'), about = el('notes');
  const plate = new Drawing(field.firstElementChild);
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = x => Math.max(0, Math.min(1, x));
  const smooth = x => (x = clamp(x), x*x*(3 - 2*x));
  let playing = !preference.matches || new URLSearchParams(location.search).get('motion') === 'on';
  let roads, elapsed, spread, target, previous, raf, drag;
  let manual = false;

  // Releasing the queue once takes one sweep. A child's flight starts at
  // its parent's arrival, including across the boundary of two sweeps.
  function cue(machine, previousFrame) {
    const frame = machine.sweep();
    const n = frame.number;
    frame.duration = n===15 ? 5.6 : n>=14 && n<=17 ? 2.55 : 1.24;
    const release = new Map();
    if (previousFrame) {
      for (const event of previousFrame.events) {
        for (const slip of event.returns) release.set(slip,event.end-previousFrame.duration);
      }
    }
    frame.events.forEach((event,i) => {
      const fraction = i / frame.events.length;
      let due = .71 + .26*fraction;
      if (n===15) due = [.21,.29,.49,.77][i] ?? .8 + .18*fraction;
      event.start = release.get(event.slip) ?? 0;
      event.end = due*frame.duration;
    });
    return frame;
  }

  function advance() {
    for (const road of roads) {
      road.last = road.frame;
      road.frame = road.next || cue(road.machine);
      road.next = cue(road.machine,road.frame);
    }
  }

  function restart() {
    roads = [false,true].map(exchange => ({machine:new Thirteen.Road(exchange)}));
    elapsed = .25;
    previous = null;
    manual = false;
    spread = target = 0;
    advance();
    paint(0);
  }

  function line(n, phase) {
    if (n<=4) return 'One guest waits at each table.';
    if (n<=8) return 'Each traveller counts up.';
    if (n<=13) return 'The first meetings count down.';
    if (n===14) return 'Now watch thirteen.';
    if (n===15 && phase < .47) return spread < .75 ? 'Two travellers trade places.' :
      plate.wide ? 'Below, two travellers trade places.' : 'On the right, two travellers trade places.';
    if (n===15) return 'Both say thirteen.';
    if (n<=17) return 'Keep an eye on eight.';
    if (n<=21) return 'One table remains.';
    return 'Eight keeps sending travellers.';
  }

  function paint(dt) {
    if (playing) {
      elapsed += dt;
      while (elapsed >= roads[0].frame.duration) {
        elapsed -= roads[0].frame.duration;
        advance();
      }
    }
    const {number:n, duration} = roads[0].frame;
    const phase = elapsed/duration;
    if (!manual && !drag) spread = target = smooth((n+phase-13.5)/1.45);
    if (manual && !drag) {
      spread += (target-spread)*(1-Math.exp(-dt*7));
      if (Math.abs(target-spread)<.001) spread = target;
    }
    const message = line(n,phase);
    if (message!==caption.textContent) caption.textContent = message;
    const apart = target>=.5;
    if (split.getAttribute('aria-pressed')!==String(apart)) {
      split.setAttribute('aria-pressed',String(apart));
      split.lastElementChild.textContent = apart ? 'Overlay' : 'Separate';
    }
    animate.hidden = playing;
    caption.hidden = !playing;
    plate.draw(roads,phase,spread);
  }

  function step(now) {
    raf = 0;
    const dt = previous===null ? 0 : Math.min(.1, (now-previous)/1000);
    previous = now;
    paint(dt);
    if (playing || (!drag && spread!==target)) request();
  }

  function request() {
    if (!raf && !document.hidden) raf = requestAnimationFrame(step);
  }

  function resize() {
    plate.resize();
    document.body.classList.toggle('wide',plate.wide);
    paint(0);
  }

  function choose(value) {
    manual = true;
    target = clamp(value);
    if (!playing) spread = target;
    request();
  }

  field.addEventListener('pointerdown', e => {
    if (!e.isPrimary || e.button!==0) return;
    field.setPointerCapture(e.pointerId);
    drag = {x:e.clientX,y:e.clientY,initial:spread};
  });
  field.addEventListener('pointermove', e => {
    if (!drag || !e.isPrimary) return;
    const x = e.clientX-drag.x, y = e.clientY-drag.y;
    const d = Math.abs(x)>Math.abs(y) ? x : y;
    if (Math.abs(d)<4 && !drag.moved) return;
    drag.moved = true;
    manual = true;
    const direction = drag.initial<.5 ? 1 : -1;
    spread = target = clamp(drag.initial + direction*Math.abs(d)/(.38*Math.min(plate.w,plate.h)));
    request();
  });
  field.addEventListener('lostpointercapture', () => {
    if (drag?.moved) choose(spread>.5 ? 1 : 0);
    drag = null;
  });
  field.addEventListener('keydown', e => {
    if (['ArrowUp','ArrowRight','ArrowDown','ArrowLeft','Enter',' '].includes(e.key)) {
      e.preventDefault();
      if (e.key.startsWith('Arrow')) choose(e.key==='ArrowUp'||e.key==='ArrowRight' ? 1 : 0);
      else choose(target>=.5 ? 0 : 1);
    }
  });
  split.onclick = () => choose(target>=.5 ? 0 : 1);
  animate.onclick = () => { playing=true; previous=null; request(); };
  el('replay').onclick = () => { playing=true; restart(); request(); };
  el('about').onclick = () => about.showModal();
  document.addEventListener('visibilitychange', () => {
    previous = null;
    if (document.hidden) {
      cancelAnimationFrame(raf);
      raf = 0;
    } else request();
  });
  preference.addEventListener('change', () => {
    playing = !preference.matches;
    if (!playing) spread = target;
    previous = null;
    request();
  });
  restart();
  new ResizeObserver(resize).observe(field);
  resize();
  request();
})();
