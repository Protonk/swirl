(() => {
  'use strict';
  const el = id => document.getElementById(id);
  const field = el('field'), turn = el('turn'), animate = el('animate');
  const caption = el('caption'), plate = new Drawing(field.firstElementChild);
  const description = field.getAttribute('aria-label');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  let playing = !preference.matches || new URLSearchParams(location.search).get('motion')==='on';
  let turned = false, previous, raf, age, camera, ruler, paths, words, frame, action, said;

  function cue(state) {
    action = Flight.move(state);
    frame = plan(state,action,ruler);
    said = false;
  }

  function typeset() {
    if (words.length===0) return;
    caption.replaceChildren();
    for (const [i,n] of words.entries()) {
      const tag = document.createElement('span');
      const digits = String(n);
      tag.textContent = digits.length>5 ? digits.slice(0,2)+'…'+digits.slice(-2) : digits;
      tag.style.opacity = String(1-(words.length-1-i)*.15);
      caption.appendChild(tag);
    }
    // Keep the most recent words in view in a narrow window.
    while (caption.children.length>1 && caption.scrollWidth>caption.clientWidth+1) {
      caption.firstChild.remove();
    }
  }

  function restart() {
    const state = Flight.opening(turned);
    ruler = new Ruler();
    cue(state);
    camera = frame.address-1;
    paths = [];
    words = [];
    age = -.84;
    previous = null;
    turn.lastElementChild.textContent = turned ? 'Restore pair' : 'Turn one over';
    field.setAttribute('aria-label', turned ?
      'Two lights approach on the same side. They leave as one traveller, spending the only table.' :
      description);
    caption.textContent = state.queue.map(p=>'('+p.join(', ')+')').join('　');
    paint(0);
    request();
  }

  function paint(dt) {
    animate.hidden = playing;
    caption.hidden = !playing;
    age += dt;
    for (const path of paths) path.age+=dt;
    if (age >= .9 && !said) {
      words.push(action.word);
      if (words.length>5) words.shift();
      typeset();
      said = true;
    }
    const duration = frame.meeting ? 2.34 : 1.18;
    if (age >= duration) {
      paths.unshift({a:frame.start[0],b:frame.dest,age:duration-.9});
      if (frame.meeting && !frame.next) {
        paths.unshift({a:[0,frame.address],b:frame.end[0],age:0});
      }
      paths.length = Math.min(paths.length,4);
      age -= duration;
      cue(action.after);
    }
    const t = ease(age/.9);
    const open = frame.meeting ? ease((age-1.08)/1.03) : 0;
    const aim = frame.table ? frame.address-1 : lerp(frame.address,frame.dest[1],t);
    camera = lerp(camera,aim,1-Math.exp(-dt*(frame.table ? 1.45 : 2.5)));
    plate.draw(frame,ruler,camera,paths,t,open);
  }
  function step(now) {
    raf = 0;
    const dt = playing && previous!==null ? Math.min(.1,(now-previous)/1000) : 0;
    previous = now;
    paint(dt);
    if (playing) request();
  }
  function request() {
    if (!raf && !document.hidden) raf = requestAnimationFrame(step);
  }
  function resize() {
    plate.resize();
    typeset();
    paint(0);
  }
  turn.onclick = () => { turned=!turned; restart(); };
  animate.onclick = () => { playing=true; previous=null; request(); };
  el('replay').onclick = () => { playing=true; restart(); };
  el('about').onclick = () => el('notes').showModal();
  document.addEventListener('visibilitychange', () => {
    previous = null;
    if (document.hidden) {
      cancelAnimationFrame(raf);
      raf = 0;
    } else request();
  });
  preference.addEventListener('change', () => {
    playing = !preference.matches;
    previous = null;
    request();
  });
  restart();
  new ResizeObserver(resize).observe(field);
  resize();
})();
