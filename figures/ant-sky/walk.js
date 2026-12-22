(() => {
  'use strict';
  const canvas=document.querySelector('canvas');
  const c=canvas.getContext('2d',{alpha:false});
  const toggle=document.querySelector('#toggle');
  const controls=document.querySelector('#controls');
  const source=SkyPaper.setup();
  const meeting=source?.alignment==='meeting';
  const paper=document.querySelector('#paper');
  const pause=document.querySelector('#pause');
  const switches=new Map(Array.from(controls.querySelectorAll('[data-code]'),b=>[b.dataset.code,b]));
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const params=new URLSearchParams(location.search);
  const view=View.make(source,source?SkyPaper.aim:'all');
  const inspector=document.querySelector('#inspector');
  const inspect=document.querySelector('#inspect');
  const selectionLabel=document.querySelector('#selection-label');
  const eyeInput=document.querySelector('#eye');
  const speed=document.querySelector('#speed');
  let selecting=false, selection=null;
  const eye=Number(params.get('ant'));
  let phase=params.has('ant') && Number.isInteger(eye) ? eye & AntSky.mask : source ? 0 : AntSky.size/2;
  const point={x:.5,y:meeting?1:.5};
  let frame=null, pointer=null, key=false, last=null, hold=null;
  let moving=params.get('motion')!=='off'&&(!reduce.matches || params.get('motion')==='on');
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
    const {art,marks,local,lens,drawing}=view.mode;
    document.body.classList.toggle('colour',art);
    const pixels=switches.get('KeyP');
    pixels.querySelector('span').textContent='Plain points';
    pixels.removeAttribute('aria-pressed');
    switches.get('KeyJ')?.setAttribute('aria-pressed',String(drawing==='joined'&&local));
    switches.get('KeyF')?.setAttribute('aria-pressed',String(drawing==='joined'&&!local));
    switches.get('KeyG')?.setAttribute('aria-pressed',String(drawing==='plate'));
    if(source)switches.get('KeyD').querySelector('span').textContent=Bottle.marks(view.mode.aim)+' directions';
    switches.get('KeyL').setAttribute('aria-pressed',String(lens));
    switches.get('KeyC').setAttribute('aria-pressed',String(art));
    switches.get('KeyD').setAttribute('aria-pressed',String(marks));
    document.querySelector('.hint .touch').textContent=lens ? 'Drag to magnify · Hold to count' : 'Hold for one ant’s view';
    document.querySelector('.hint .keys').textContent=lens ? 'Move the lens · Hold Space to count' : 'Hold the sky or press Space for one ant’s view';
    controls.querySelector('.touch').textContent=lens ? 'Drag the lens. Hold still to read the counts.' : 'Hold and drag to read the counts.';
    if(meeting){
      document.querySelector('.hint .keys').textContent='Read up for earlier sights · Hold Space to count';
      document.querySelector('.hint .touch').textContent='Earlier sights above · Hold to count';
    }
  }
  for (const [code,control] of switches){
    if(source&&control.classList.contains('original-only')){control.hidden=true;switches.delete(code);continue;}
    control.addEventListener('click',()=>change(code));
  }
  if(source)document.querySelector('#filament-example').hidden=true;
  if(meeting){
    inspect.hidden=true;
    document.querySelector('#eye-label').textContent='Reading';
    document.querySelector('#advance').textContent='Next side';
    canvas.setAttribute('aria-label','Your acquired meeting detector readings. The current reading is at the lower edge, earlier readings above. Hold to count.');
  }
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
      cancelInspect();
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
    schedule();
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
    if(document.activeElement!==eyeInput)eyeInput.value=Math.floor(phase);
    const alone=Boolean(pointer?.count) || key;
    document.body.classList.toggle('alone',alone);
    view.draw(c,phase,alone,point);
    if (source) SkyPaper.caption(source,phase,meeting ? view.acquired(phase) : null);
    if(selecting){
      const w=canvas.width,h=canvas.height;
      const from=selection?.point||point;
      const {mark,start,length}=selectedSpan();
      const end=(start+length-1)&AntSky.mask;
      selectionLabel.textContent='Mark '+mark+' · Eye '+start+(length===1?'':'…'+end)+' · Enter or drag';
      c.strokeStyle='#ffdc9d';c.lineWidth=1;
      c.strokeRect(Math.floor(from.x*w)-3,Math.min(from.y,point.y)*h-3,
        6,Math.abs(from.y-point.y)*h+6);
    }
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
    // Both skies use readings per second.
    if (last===null || elapsed>=29) {
      const next=phase+elapsed*Number(speed.value)/1000;
      phase=meeting?Math.min(AntSky.size-1,next):next%AntSky.size;
      if(meeting&&phase===AntSky.size-1)moving=false;
      last=now;
      paint();
    }
    schedule();
  }
  function schedule() {
    const caption=moving?'Pause':meeting&&phase===AntSky.size-1?'Replay':'Play';
    if(pause.textContent!==caption)pause.textContent=caption;
    if (moving && !document.hidden && !paper.open && !inspector.open && !reading) {
      if (frame===null) frame=requestAnimationFrame(step);
    } else {
      cancelAnimationFrame(frame);
      last=frame=null;
    }
  }
  function release() {
    if (selection)selection=null;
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
    if(selecting){
      locate(e);
      selection={id:e.pointerId,first:view.pick(phase,point),point:{...point}};
      paint();
      canvas.setPointerCapture(e.pointerId);
      return;
    }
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
    if (selecting&&e.pointerId===selection?.id){locate(e);paint();return;}
    if (e.pointerId===pointer?.id) {
      if (!pointer.count && Math.hypot(e.clientX-pointer.x,e.clientY-pointer.y)>6)
        clearTimeout(hold);
      locate(e);
      if (!moving) paint();
    } else if (!pointer && !key && e.pointerType==='mouse') {
      locate(e);
      if (!moving && (view.mode.lens||selecting)) paint();
    }
  });
  for (const event of ['pointerup','pointercancel','lostpointercapture'])
    canvas.addEventListener(event,e=>{
      if(e.pointerId===selection?.id){
        if(event==='pointerup'){
          locate(e);
          const {mark,start,length}=selectedSpan();
          selection=null;
          openInspect(mark,start,length);
        }else cancelInspect();
      }
      if (e.pointerId===pointer?.id) { clearTimeout(hold); pointer=null; paint(); }
    });
  window.addEventListener('blur',release);
  window.addEventListener('keydown',e=>{
    if(paper.open||inspector.open||e.defaultPrevented)return;
    if(e.target instanceof HTMLInputElement||e.target instanceof HTMLSelectElement)return;
    if (e.code==='Escape') {
      if (selecting) cancelInspect();
      else if (reading) back();
      else if (!controls.hidden) { menu(false); toggle.focus(); }
      else if (note.matches(':focus, :hover')) note.classList.add('quiet');
      else if (view.mode.lens) change('KeyL');
    }
    // The fragment can change before the browser delivers hashchange.
    if (reading || location.hash==='#apology' || e.ctrlKey || e.altKey || e.metaKey) return;
    if(!meeting&&e.code==='KeyI'&&!e.repeat){beginInspect();return;}
    if (switches.has(e.code) && !e.repeat) {
      change(e.code);
      return;
    }
    if(selecting&&e.code==='Enter'&&e.target===canvas){
      e.preventDefault();
      const {s,k}=view.pick(phase,point);openInspect(s,k,1);return;
    }
    if ((key || view.mode.lens || selecting) && e.code.startsWith('Arrow')) {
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
  function selectedSpan(){
    const end=view.pick(phase,point);
    if(!selection)return {mark:end.s,start:end.k,length:1};
    const {first}=selection;
    const down=point.y>selection.point.y;
    const delta=(down?first.k-end.k:end.k-first.k)&AntSky.mask;
    const length=Math.min(128,delta+1);
    return {mark:first.s,start:down?(first.k-length+1)&AntSky.mask:first.k,length};
  }
  function cancelInspect(){
    selecting=false; selection=null;
    inspect.textContent='Inspect';
    selectionLabel.hidden=true;
    sky.classList.remove('selecting');
    paint();
  }
  function beginInspect(){
    if(meeting)return;
    if(selecting){cancelInspect();return;}
    moving=false; schedule(); release(); menu(false);
    selecting=true;
    inspect.textContent='Cancel';
    selectionLabel.hidden=false;
    sky.classList.add('selecting');
    canvas.focus({preventScroll:true});paint();
  }
  function openInspect(mark,start,length){
    if(meeting)return;
    cancelInspect(); moving=false; schedule(); release(); menu(false);
    Filament.open({source,aim:view.mode.aim,mark,start,length});
  }
  inspect.onclick=beginInspect;
  document.querySelector('#filament-example').onclick=()=>openInspect(110,256,57);
  pause.addEventListener('click',()=>{cancelInspect();if(meeting&&phase===AntSky.size-1){phase=0;paint()}moving=!moving;schedule();});
  document.querySelector('#next-reading').onclick=()=>{
    cancelInspect(); moving=false; phase=meeting?Math.min(AntSky.size-1,Math.floor(phase)+1):(Math.floor(phase)+1)&AntSky.mask;
    schedule();paint();
  };
  eyeInput.addEventListener('focus',()=>{moving=false;schedule();});
  eyeInput.addEventListener('change',()=>{
    const value=Number(eyeInput.value);
    if(Number.isInteger(value)&&value>=0&&value<AntSky.size){
      cancelInspect();moving=false;phase=value;schedule();paint();
    }else eyeInput.value=Math.floor(phase);
  });
  if(source)document.querySelector('#advance').onclick=()=>{
    cancelInspect();moving=false;
    const next=(Math.floor(phase/source.stride)+1)*source.stride;
    phase=meeting?Math.min(AntSky.size-1,next):next%AntSky.size;
    schedule();
    paint();
  };
  paper.addEventListener('close',schedule);
  reduce.addEventListener('change',()=>{ moving=!reduce.matches&&!inspector.open; paint(); schedule(); });
  syncSwitches();
  turnPage();
  resize();
  schedule();
  const requested=params.get('inspect');
  if(!meeting&&requested&&/^\d+,\d+,\d+$/.test(requested)&&!paper.open&&!reading){
    const [mark,start,length]=requested.split(',').map(Number);
    if(mark>=0&&mark<(source?Bottle.marks(view.mode.aim):AntSky.directions)&&
        start>=0&&start<AntSky.size&&length>=1&&length<=128)
      openInspect(mark,start,length);
  }
})();
