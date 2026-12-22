(() => {
  'use strict';
  const canvas=document.querySelector('canvas');
  const c=canvas.getContext('2d',{alpha:false});
  const button=document.querySelector('#animate');
  const toggle=document.querySelector('#toggle');
  const controls=document.querySelector('#controls');
  const source=SkyPaper.setup();
  const paper=document.querySelector('#paper');
  const pause=document.querySelector('#pause');
  const switches=new Map(Array.from(controls.querySelectorAll('[data-code]'),b=>[b.dataset.code,b]));
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const params=new URLSearchParams(location.search);
  const view=View.make(source,SkyPaper.aim);
  const eye=Number(params.get('ant'));
  let phase=params.has('ant') && Number.isInteger(eye) ? eye & AntSky.mask : source ? 0 : AntSky.size/2;
  const point={x:.5,y:.5};
  let frame=null, pointer=null, key=false, last=null, hold=null;
  let moving=!reduce.matches || params.get('motion')==='on';
  const sky=document.querySelector('#sky');
  const note=document.querySelector('.note');
  const letter=document.querySelector('#apology');
  const title=document.title;
  let reading=false, fromSky=false;

  function menu(open) {
    controls.hidden=!open;
    toggle.setAttribute('aria-expanded',String(open));
  }
  toggle.addEventListener('click',()=>menu(controls.hidden));
  sky.addEventListener('focusin',e=>{
    if (e.target!==toggle && !controls.contains(e.target)) menu(false);
  });
  function change(code) {
    view.change(code);
    syncSwitches();
    paint();
  }
  function syncSwitches() {
    const {art,marks,local,lens}=view.mode;
    document.body.classList.toggle('colour',art);
    const pixels=switches.get('KeyP');
    pixels.querySelector('span').textContent=source?'Plain points':art||marks ? 'Back to filaments' : 'Fine lines';
    if (source||art||marks) pixels.removeAttribute('aria-pressed');
    else pixels.setAttribute('aria-pressed',String(!local));
    if(source)switches.get('KeyD').querySelector('span').textContent=Bottle.marks(view.mode.aim)+' directions';
    switches.get('KeyL').setAttribute('aria-pressed',String(lens));
    switches.get('KeyC').setAttribute('aria-pressed',String(art));
    switches.get('KeyD').setAttribute('aria-pressed',String(marks));
    document.querySelector('.hint .touch').textContent=lens ? 'Drag to magnify · Hold to count' : 'Hold for one ant’s view';
    document.querySelector('.hint .keys').textContent=lens ? 'Move the lens · Hold Space to count' : 'Hold the sky or press Space for one ant’s view';
    controls.querySelector('.touch').textContent=lens ? 'Drag the lens. Hold still to read the counts.' : 'Hold and drag to read the counts.';
  }
  for (const [code,control] of switches)
    control.addEventListener('click',()=>change(code));
  if(source)SkyPaper.steer(aim=>{
    view.turn(aim);
    syncSwitches();
    paint();
  });

  // Print the eye's counts directly, before any light is scattered.
  const strokes=[];
  AntSky.look(243).forEach((n,i)=>{
    if (n) {
      const half=6*Math.sqrt(n);
      strokes.push(`M${3*i+1.5} ${57-half}v${2*half}`);
    }
  });
  document.querySelector('#reading').setAttribute('d',strokes.join(''));

  function turnPage(event) {
    const wasReading=reading;
    reading=location.hash==='#apology';
    sky.inert=reading;
    document.title=reading ? 'How we drew the sky · Swirl' : title;
    if (reading) {
      fromSky=Boolean(event);
      menu(false);
      release();
      letter.scrollTop=0;
      letter.focus({preventScroll:true});
    } else if (wasReading) {
      note.classList.add('quiet');
      note.focus({preventScroll:true});
      paint();
    }
  }
  function back() {
    if (fromSky) history.back();
    else location.replace('#sky');
  }
  window.addEventListener('hashchange',turnPage);
  letter.querySelector('a').addEventListener('click',e=>{
    if (e.button || e.metaKey || e.ctrlKey || e.shiftKey || e.altKey) return;
    e.preventDefault();
    back();
  });
  note.addEventListener('pointerenter',()=>note.classList.remove('quiet'));
  note.addEventListener('pointerleave',()=>{
    if (document.activeElement!==note) note.classList.remove('quiet');
  });
  note.addEventListener('blur',()=>note.classList.remove('quiet'));

  function paint() {
    if (reading) return;
    if (source) SkyPaper.caption(source,phase);
    const alone=Boolean(pointer?.count) || key;
    document.body.classList.toggle('alone',alone);
    view.draw(c,phase,alone,point);
  }
  function resize() {
    const w=canvas.clientWidth, h=canvas.clientHeight;
    // Keep native pixels through 4K. Bound the rolling film on larger displays.
    const scale=Math.min(devicePixelRatio||1,Math.sqrt(8400000/(w*h)),4096/Math.max(w,h));
    canvas.width=Math.max(AntSky.directions,Math.round(w*scale));
    canvas.height=Math.max(1,Math.round(h*scale));
    view.resize(canvas.width,canvas.height,scale);
    paint();
  }
  function step(now) {
    frame=null;
    const elapsed=last===null ? 0 : Math.min(150,now-last);
    // The paper gives the ant one side every four seconds.
    if (last===null || elapsed>=29) {
      phase=(phase+elapsed*(source?source.stride/4000:.016))%AntSky.size;
      last=now;
      paint();
    }
    schedule();
  }
  function schedule() {
    button.hidden=moving||Boolean(source);
    if(source&&pause.textContent!==(moving?'Pause':'Play'))pause.textContent=moving?'Pause':'Play';
    if (moving && !document.hidden && !paper.open) {
      if (frame===null) frame=requestAnimationFrame(step);
    } else {
      cancelAnimationFrame(frame);
      last=frame=null;
    }
  }
  function release() {
    if (pointer===null && !key) return;
    clearTimeout(hold);
    pointer=null; key=false; paint();
  }
  const clamp=n=>Math.max(0,Math.min(1,n));
  function locate(e) {
    const box=canvas.getBoundingClientRect();
    point.x=clamp((e.clientX-box.left)/box.width);
    point.y=clamp((e.clientY-box.top)/box.height);
    point.touch=e.pointerType==='touch';
  }
  canvas.addEventListener('pointerdown',e=>{
    if (pointer || e.button!==0 || !e.isPrimary) return;
    menu(false);
    canvas.setPointerCapture(e.pointerId);
    const lens=view.mode.lens && e.pointerType!=='mouse';
    pointer={id:e.pointerId,x:e.clientX,y:e.clientY,count:!lens};
    // With the lens on, a finger can drag it or hold still to inspect
    // the ant underneath. After the hold, dragging reads adjacent ants.
    if (lens) hold=setTimeout(()=>{pointer.count=true; paint();},350);
    locate(e);
    paint();
  });
  canvas.addEventListener('pointermove',e=>{
    if (e.pointerId===pointer?.id) {
      if (!pointer.count && Math.hypot(e.clientX-pointer.x,e.clientY-pointer.y)>6)
        clearTimeout(hold);
      locate(e);
      if (!moving) paint();
    } else if (!pointer && !key && e.pointerType==='mouse') {
      locate(e);
      if (!moving && view.mode.lens) paint();
    }
  });
  for (const event of ['pointerup','pointercancel','lostpointercapture'])
    canvas.addEventListener(event,e=>{
      if (e.pointerId===pointer?.id) { clearTimeout(hold); pointer=null; paint(); }
    });
  window.addEventListener('blur',release);
  window.addEventListener('keydown',e=>{
    if(paper.open||e.defaultPrevented)return;
    if (e.code==='Escape') {
      if (reading) back();
      else if (!controls.hidden) { menu(false); toggle.focus(); }
      else if (note.matches(':focus, :hover')) note.classList.add('quiet');
      else if (view.mode.lens) change('KeyL');
    }
    // The fragment can change before the browser delivers hashchange.
    if (reading || location.hash==='#apology' || e.ctrlKey || e.altKey || e.metaKey) return;
    if (switches.has(e.code) && !e.repeat) {
      change(e.code);
      return;
    }
    if ((key || view.mode.lens) && e.code.startsWith('Arrow')) {
      e.preventDefault();
      const step=e.shiftKey?10:1;
      const dx=Number(e.code==='ArrowRight')-Number(e.code==='ArrowLeft');
      const dy=Number(e.code==='ArrowDown')-Number(e.code==='ArrowUp');
      point.touch=false;
      view.shift(phase,point,dx*step,dy*step);
      if (!moving) paint();
    }
    if (e.code==='Space' && !(e.target instanceof HTMLButtonElement)) {
      e.preventDefault();
      if (!key) { key=true; paint(); }
    }
  });
  window.addEventListener('keyup',e=>{
    if (key && e.code==='Space') { key=false; paint(); }
  });
  let resizeFrame=null;
  window.addEventListener('resize',()=>{
    cancelAnimationFrame(resizeFrame);
    resizeFrame=requestAnimationFrame(resize);
  });
  document.addEventListener('visibilitychange',()=>{ if (document.hidden) release(); schedule(); });
  pause.addEventListener('click',()=>{moving=!moving;schedule();});
  if(source)document.querySelector('#advance').onclick=()=>{
    moving=false;
    phase=((Math.floor(phase/source.stride)+1)*source.stride)%AntSky.size;
    schedule();
    paint();
  };
  paper.addEventListener('close',schedule);
  button.addEventListener('click',()=>{ moving=true; schedule(); });
  reduce.addEventListener('change',()=>{ moving=!reduce.matches; paint(); schedule(); });
  syncSwitches();
  turnPage();
  resize();
  schedule();
})();
