(() => {
  'use strict';
  const el=id=>document.getElementById(id);
  const {short}=Ink;
  const canvas=document.querySelector('canvas'), ink=new Ink(canvas);
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  const hands=new Map(), holds=new Paper.Holds(), history=[];
  const readout=el('readout'), mode=el('mode');
  let field=Paper.blank(), view=Paper.home(), marks, hover, cursor, moving=false;
  let instrument='tables', frozen=null;
  let words=[], echoes=[], opening=null, step=null, route=null, elapsed=0, previous=null, raf=0;
  let notice='', expiry, gesture, checkpoint=null, follow=true;
  let animate=!motion.matches || new URLSearchParams(location.search).get('motion')==='on';

  function tell(message) {
    notice=message;
    clearTimeout(expiry);
    expiry=setTimeout(()=>{ notice=''; caption(); },2800);
    caption();
  }
  function caption() {
    const lines=[];
    for (const hand of hands.values()) {
      if (hand.table) lines.push('Table at '+short(hand.table.n));
      else if (hand.piece) {
        const p=hand.piece;
        lines.push(p.pair ? '('+p.pair.map(short).join(', ')+')' : 'Table at '+short(p.n));
      } else if (hand.draft) {
        lines.push(hand.draft.pieces.length ? hand.draft.pieces.slice(-3).map(p=>
          '('+p.pair.map(short).join(', ')+')').join('　') : short(hand.path[0]));
      }
    }
    let message=lines.join('　') || notice;
    if (!message && moving) message='Drag to move. Pinch to zoom.';
    if (!message && cursor) message=short(cursor.n)+' · Enter to write';
    if (!message && !words.length) message=instrument==='tables' ? 'Tap to leave a table.' : 'Draw between numbers.';
    if (message) readout.textContent=message;
    else {
      readout.replaceChildren();
      const recent=words.slice(ink.w<430 && words.some(n=>n>=10000n) ? -4 : -5);
      recent.forEach((n,i)=>{
        const span=document.createElement('span');
        span.textContent=short(n);
        span.style.opacity=String(1-.14*(recent.length-i-1));
        readout.appendChild(span);
      });
    }
  }
  function controls() {
    const busy=hands.size>0;
    for (const id of ['copy','mode','tables','numbers','more','less','home','above','below','about']) el(id).disabled=busy;
    el('clear').disabled=busy || !(field.queue.length || field.tables.length);
    el('undo').disabled=busy || !history.length;
    el('motion').hidden=animate;
    document.body.classList.toggle('moving',moving);
    for (const id of ['tables','numbers']) el(id).setAttribute('aria-pressed',String(instrument===id));
    mode.setAttribute('aria-pressed',String(moving));
    caption();
  }
  function snapshot() {
    return {field,view,follow,words,elapsed,opening:opening && {...opening},
      echoes:echoes.map(trail=>({...trail})),motion:ink.snapshot()};
  }
  function save(state=snapshot()) {
    history.push(state);
    if (history.length>48) history.shift();
  }
  function stopClock() {
    cancelAnimationFrame(raf);
    raf=0;
    previous=null;
  }
  function restore(state,nextInstrument=instrument) {
    stopClock();
    field=state.field;
    view=state.view;
    follow=state.follow ?? true;
    words=state.words || [];
    instrument=nextInstrument;
    moving=false;
    cursor=hover=notice=null;
    step=route=null;
    opening=state.opening || null;
    echoes=state.echoes || [];
    elapsed=state.elapsed || 0;
    ink.restore(state.motion);
    frozen=instrument==='tables' ? new Map(ink.positions) : null;
    controls();
    paint();
  }
  function load() {
    if (hands.size) cancelHands();
    history.length=0;
    try {
      restore(location.hash ? Paper.unpack(location.hash) : {field:Paper.blank(),view:Paper.home()},
        location.hash ? 'numbers' : 'tables');
    } catch (error) {
      restore({field:Paper.blank(),view:Paper.home()},'tables');
      tell(error.message);
    }
  }
  function setField(next) {
    // A hand may move a table while the front slip is approaching.
    // Keep the caller's progress but look up the destination again.
    if (next.queue[0]!==field.queue[0]) elapsed=0;
    field=next;
    step=null;
  }
  function commit() {
    const {word,seat,made,out}=step;
    if (animate && route) echoes.push({...route,strength:.43});
    if (seat?.guest) opening={seat,made,out,x:route?.end ?? ink.x(seat.lane),t:0};
    holds.forget();
    words=words.slice(-4).concat(word);
    setField(step.field);
    controls();
  }
  function bounds(dt) {
    const h=ink.h, dy=Scale.pitch(h,view.zoom);
    const low=view.centre-h/(2*dy), high=view.centre+h/(2*dy);
    let above=Infinity, below=-Infinity, bottom=Infinity;
    function see(n) {
      const i=Scale.rank(n);
      bottom=Math.min(bottom,i);
      if (i>high) above=Math.min(above,i);
      if (i<low) below=Math.max(below,i);
    }
    for (const t of field.tables) see(t.n);
    for (const p of field.queue) see(Paper.high(p.pair));
    el('above').hidden=!Number.isFinite(above);
    el('below').hidden=!Number.isFinite(below);
    el('above').dataset.target=above;
    el('below').dataset.target=below;
    // Let a moving company carry the paper upward. An occupied table
    // left behind keeps the paper still. Touching it also holds it still.
    if (follow && animate && dt && !hands.size && !cursor && !moving && field.queue.length) {
      const offset=bottom-view.centre-.18*h/dy;
      if (offset>0) view={...view,centre:Math.min(320000,view.centre+offset*(1-Math.exp(-dt*2.8)))};
    }
  }
  function paint(dt=0) {
    bounds(dt);
    view=Scale.fit(view,ink.h);
    marks=Scale.marks(view,ink.h);
    if (!step && field.queue.length) step=Paper.call(field);
    const t=animate ? Scale.clamp((elapsed-.17)/.83,0,1) : 0;
    route=ink.draw({field,view,marks,hands:[...hands.values()],selection:cursor?.n,instrument,frozen,
                    step,progress:t*t*(3-2*t),echoes,opening:animate ? opening : null});
    if (!moving && !hands.size) cursorStyle();
    if (field.queue.length || echoes.length || opening) request();
  }
  function tick(now) {
    raf=0;
    if (instrument==='tables') { previous=null; return; }
    const dt=previous===null ? 0 : Math.max(0,Math.min(.1,(now-previous)/1000));
    previous=now;
    for (const trail of echoes) trail.strength-=dt*.17;
    echoes=echoes.filter(p=>p.strength>0);
    if (opening) {
      opening.t+=dt/.74;
      if (opening.t>=1) opening=null;
    } else if (step) {
      elapsed+=dt;
      if (elapsed>=1) commit();
    }
    paint(dt);
    if (!raf) previous=null;
  }
  function request() {
    if (instrument==='numbers' && !raf && !document.hidden) raf=requestAnimationFrame(tick);
  }

  function point(e) {
    const box=canvas.getBoundingClientRect();
    return {x:e.clientX-box.left,y:e.clientY-box.top};
  }
  function nearest(y) { return Scale.nearest(marks,y); }
  function cursorStyle() {
    canvas.style.cursor=hover && ink.hit(hover.x,hover.y,instrument==='tables') ? 'grab' : '';
  }
  function beginEdit() {
    if (!checkpoint) checkpoint=snapshot();
  }
  function start(id,x,y,pan) {
    hover=notice=null;
    const tables=instrument==='tables';
    const hit=pan || id==='keys' ? null : ink.hit(x,y,tables);
    const hand={x,y,startX:x,startY:y,time:performance.now(),pan,keyboard:id==='keys'};
    if (hit) {
      beginEdit();
      hand.piece=hit.piece;
      if (hit.piece===field.queue[0]) hand.elapsed=elapsed;
      setField(holds.take(field,hit.piece));
    }
    if (!pan && tables) {
      if (hit || hand.keyboard || !ink.hit(x,y)) {
        hand.table=hit ? {...hit.piece} : {n:nearest(y).n,lane:ink.lane(x),guest:null};
      }
    } else if (!pan && !hit) {
      hand.path=[(hand.keyboard ? nearest(y) : ink.origin(x,y,marks)).n];
      hand.lane=ink.lane(x);
      hand.draft=Paper.draft(hand.path,hand.lane);
    }
    hands.set(id,hand);
    if (pan) anchor();
    controls();
    paint();
  }
  function measure() {
    const [a,b]=[...hands.values()].filter(p=>p.pan);
    if (!a) return null;
    return {mid:b ? (a.y+b.y)/2 : a.y, span:b ? Math.max(12,Math.hypot(a.x-b.x,a.y-b.y)) : 1};
  }
  function anchor() { gesture={view,...measure()}; }
  function drag(hand,x,y) {
    const changed=x!==hand.x || y!==hand.y;
    hand.x=x; hand.y=y;
    if (Math.hypot(x-hand.startX,y-hand.startY)>8) hand.dragged=true;
    if (hand.pan) {
      const {mid,span}=measure();
      view=Scale.move(gesture.view,ink.h,gesture.mid,mid,span/gesture.span);
      follow=false;
      marks=Scale.marks(view,ink.h);
    } else if (hand.table && changed && (!hand.piece || hand.dragged)) {
      const origin=hand.piece;
      const row=origin ? ink.y(origin.n)+y-hand.startY : y;
      const n=nearest(row);
      if (!hand.table.guest && Math.abs(n.y-row)+4<Math.abs(ink.y(hand.table.n)-row)) hand.table.n=n.n;
      hand.table.lane=ink.lane(origin ? ink.x(origin.lane)+x-hand.startX : x);
    } else if (hand.path && changed) {
      const n=nearest(y);
      const last=hand.path[hand.path.length-1];
      // Cross the midpoint decisively before adding a turn.
      if (Math.abs(n.y-y)+4<Math.abs(ink.y(last)-y)) Paper.extend(hand.path,n.n);
      // A table names an exact sum, even if it lies between marks.
      // Keep the last observed aim if the pen stays still and a second
      // hand lifts the table. The slip calls its number regardless.
      hand.target=hand.keyboard ? null : ink.aim(x,y);
      hand.draft=Paper.draft(hand.path,hand.lane,hand.target?.piece.n ?? null);
    }
  }
  function finish(id,cancel=false) {
    const hand=hands.get(id);
    if (!hand) return;
    hands.delete(id);
    if (hand.pan) anchor();
    else if (hand.table) {
      const piece=hand.piece;
      const {n,lane}=hand.table;
      if (piece) {
        if (cancel || (piece.n===n && piece.lane===lane)) setField(holds.cancel(field,piece));
        else setField(Paper.relocate(field,piece,n,lane));
      } else if (!cancel) {
        beginEdit();
        setField(Paper.place(field,n,lane));
      }
    }
    else if (hand.piece) {
      const tap=!hand.dragged && performance.now()-hand.time<350;
      if (cancel || (tap && !hand.piece.pair)) {
        const reserved=holds.reserved(hand.piece);
        setField(holds.cancel(field,hand.piece));
        if (reserved && hand.piece===field.queue[0]) elapsed=hand.elapsed ?? 0;
      } else {
        const lane=hand.dragged ? ink.lane(hand.x) : hand.piece.lane;
        setField(Paper.release(field,hand.piece,lane,tap));
      }
    } else if (!cancel && hand.draft?.pieces.length) {
      beginEdit();
      setField(Paper.write(field,hand.path,hand.lane,hand.target?.piece.n ?? null));
    }
    if (!hands.size) {
      holds.forget();
      // An interrupted touch with no intervening call leaves no edit.
      const before=checkpoint?.field;
      if (before && ['tables','queue'].some(k=>
          field[k].length!==before[k].length || field[k].some((p,i)=>p!==before[k][i]))) save(checkpoint);
      checkpoint=null;
    }
    controls();
    paint();
  }
  function cancelHands() {
    for (const id of [...hands.keys()]) finish(id,true);
    cursor=null;
  }

  canvas.addEventListener('pointerdown',e=>{
    if (e.button!==0 && e.button!==1) return;
    if (hands.has('keys')) finish('keys',true);
    cursor=null;
    const pan=moving || e.button===1;
    if (hands.size && hands.values().next().value.pan!==pan) return;
    e.preventDefault();
    canvas.setPointerCapture(e.pointerId);
    const {x,y}=point(e);
    start(e.pointerId,x,y,pan);
  });
  canvas.addEventListener('pointermove',e=>{
    const hand=hands.get(e.pointerId);
    if (!hand) {
      if (!moving && !hands.size && e.pointerType==='mouse') {
        const keyboard=cursor!==null;
        cursor=null;
        hover=point(e);
        if (keyboard) { caption(); paint(); }
        else cursorStyle();
      }
      return;
    }
    const samples=e.getCoalescedEvents?.() || [];
    for (const event of samples.length ? samples : [e]) {
      const {x,y}=point(event);
      drag(hand,x,y);
    }
    caption();
    paint();
  });
  canvas.addEventListener('pointerup',e=>{
    const hand=hands.get(e.pointerId);
    if (!hand) return;
    const {x,y}=point(e);
    drag(hand,x,y);
    if (e.pointerType==='mouse' && !moving && x>=0 && x<=ink.w && y>=0 && y<=ink.h) hover={x,y};
    finish(e.pointerId);
  });
  for (const type of ['pointercancel','lostpointercapture']) {
    canvas.addEventListener(type,e=>finish(e.pointerId,true));
  }
  canvas.addEventListener('contextmenu',e=>e.preventDefault());
  canvas.addEventListener('pointerleave',()=>{ hover=null; paint(); });

  function navigate(next) {
    if (hands.size) return;
    follow=false;
    view=next;
    cursor=hover=null;
    controls();
    paint();
  }
  function zoom(factor) { navigate(Scale.move(view,ink.h,ink.h/2,ink.h/2,factor)); }
  canvas.addEventListener('wheel',e=>{
    e.preventDefault();
    const dy=e.deltaY*(e.deltaMode===1 ? 14 : e.deltaMode===2 ? ink.h : 1);
    const y=point(e).y;
    navigate(e.ctrlKey || e.metaKey ? Scale.move(view,ink.h,y,y,Math.exp(-dy*.012)) :
             Scale.move(view,ink.h,0,-dy));
  },{passive:false});
  el('more').onclick=()=>zoom(1.7);
  el('less').onclick=()=>zoom(1/1.7);
  el('home').onclick=()=>{navigate(Paper.home()); follow=true;};
  for (const [id,arrow] of [['above','↑'],['below','↓']]) {
    const button=el(id);
    button.textContent=arrow;
    button.onclick=()=>navigate({...view,centre:Number(button.dataset.target)});
  }
  mode.onclick=()=>{
    moving=!moving;
    canvas.style.cursor='';
    cursor=hover=null;
    controls();
    paint();
  };
  function select(next) {
    if (hands.size) return;
    if (next!==instrument) {
      stopClock();
      instrument=next;
      frozen=next==='tables' ? new Map(ink.positions) : null;
    }
    moving=false;
    cursor=hover=null;
    canvas.style.cursor='';
    controls();
    paint();
  }
  for (const id of ['tables','numbers']) el(id).onclick=()=>select(id);
  el('clear').onclick=()=>{save(); restore({field:Paper.blank(),view:Paper.home()},'tables');};
  el('undo').onclick=()=>{if (history.length) restore(history.pop());};
  el('about').onclick=()=>el('guide').showModal();
  el('sky').onclick=()=>{
    try {
      window.open(SkyLink.fromPaper(location.href,Paper.pack(field,view)),'_blank','noopener');
    } catch (error) {tell(error.message);}
  };
  el('wells').onclick=()=>{
    try {
      if(!field.queue.length&&!field.tables.some(t=>t.guest))return tell('Draw a traveller or seat a guest first.');
      window.open(SkyLink.wells(location.href,Paper.pack(field,view)),'_blank','noopener');
    } catch (error) {tell(error.message);}
  };
  el('copy').onclick=async()=>{
    let url;
    try {
      url=location.href.split('#')[0]+Paper.pack(field,view);
    } catch (error) {tell(error.message);return;}
    try {
      if (location.protocol==='file:') throw new Error('local');
      await navigator.clipboard.writeText(url);
      tell('Link copied.');
    } catch {
      el('local').hidden=location.protocol!=='file:';
      el('address').value=url;
      el('link').showModal();
      el('address').select();
    }
  };
  canvas.addEventListener('keydown',e=>{
    if (hands.size && !hands.has('keys')) return;
    if (e.key==='Escape') {cancelHands();controls();paint();return;}
    if (e.key==='Home') {el('home').click();return;}
    if ('+-='.includes(e.key)) {zoom(e.key==='-' ? 1/1.7 : 1.7);return;}
    if (!hands.size && !e.ctrlKey && !e.metaKey && !e.altKey && /^[tn]$/i.test(e.key)) {
      e.preventDefault();
      select(e.key.toLowerCase()==='t' ? 'tables' : 'numbers');
      return;
    }
    if (!['ArrowUp','ArrowDown','Enter'].includes(e.key)) return;
    e.preventDefault();
    if (moving) { moving=false; controls(); }
    cursor=cursor || nearest(ink.h/2);
    if (e.key==='Enter') {
      if (e.repeat) return;
      if (hands.has('keys')) finish('keys');
      else start('keys',ink.w/2,cursor.y,false);
    } else {
      const i=marks.indexOf(cursor);
      const index=i>=0 ? i : marks.findIndex(m=>m.n===cursor.n);
      cursor=marks[Scale.clamp(index+(e.key==='ArrowUp' ? 1 : -1),0,marks.length-1)];
      if (hands.has('keys')) drag(hands.get('keys'),ink.w/2,cursor.y);
    }
    caption();
    paint();
  });
  canvas.addEventListener('blur',()=>{
    if (hands.has('keys')) finish('keys',true);
    cursor=null; caption(); paint();
  });
  el('motion').onclick=()=>{animate=true;controls();el('guide').close();};
  motion.addEventListener('change',()=>{
    animate=!motion.matches;
    echoes=[];
    controls(); paint();
  });
  window.addEventListener('blur',cancelHands);
  window.addEventListener('hashchange',load);
  document.addEventListener('visibilitychange',()=>{
    previous=null;
    if (document.hidden) {
      cancelHands();
      cancelAnimationFrame(raf);
      raf=0;
    } else paint();
  });
  new ResizeObserver(()=>{
    cancelHands();
    ink.resize();
    controls();
    paint();
  }).observe(canvas);
  load();
})();
