(() => {
  'use strict';
  const canvas=document.querySelector('canvas');
  const c=canvas.getContext('2d',{alpha:false});
  const button=document.querySelector('button');
  const reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const params=new URLSearchParams(location.search);
  const view=View.make();
  const eye=Number(params.get('ant'));
  let phase=Number.isInteger(eye) ? eye & AntSky.mask : 0;
  const point={x:.5,y:.5};
  let frame=null, pointer=null, key=false, last=null, veil=0;
  let moving=!reduce.matches || params.get('motion')==='on';
  const sky=document.querySelector('#sky');
  const note=document.querySelector('.note');
  const letter=document.querySelector('#apology');
  const title=document.title;
  let reading=false, fromSky=false;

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

  function paint(elapsed=0) {
    if (reading) return;
    const alone=pointer!==null || key;
    document.body.classList.toggle('alone',alone);
    const delta=reduce.matches || !moving ? 1 : elapsed/230;
    veil=alone ? Math.min(1,veil+delta) : Math.max(0,veil-delta);
    view.draw(c,phase,veil,point);
  }
  function resize() {
    const w=canvas.clientWidth, h=canvas.clientHeight;
    const scale=Math.min(devicePixelRatio,2,Math.sqrt(2800000/(w*h)));
    canvas.width=Math.max(1,Math.round(w*scale));
    canvas.height=Math.max(1,Math.round(h*scale));
    view.resize(canvas.width,canvas.height,scale);
    paint();
  }
  function step(now) {
    frame=null;
    const elapsed=last===null ? 0 : Math.min(150,now-last);
    // Sixteen steps per second. Show the tide halfway between steps too.
    if (last===null || elapsed>=29) {
      phase=(phase+elapsed*.016)%AntSky.size;
      last=now;
      paint(elapsed);
    }
    schedule();
  }
  function schedule() {
    button.hidden=moving;
    if (moving && !document.hidden) {
      if (frame===null) frame=requestAnimationFrame(step);
    } else {
      cancelAnimationFrame(frame);
      last=frame=null;
    }
  }
  function release() {
    if (pointer===null && !key) return;
    pointer=null; key=false; paint();
  }
  const clamp=n=>Math.max(0,Math.min(1,n));
  function locate(e) {
    const box=canvas.getBoundingClientRect();
    point.x=clamp((e.clientX-box.left)/box.width);
    point.y=clamp((e.clientY-box.top)/box.height);
  }
  canvas.addEventListener('pointerdown',e=>{
    if (e.button!==0 || !e.isPrimary) return;
    canvas.setPointerCapture(e.pointerId);
    pointer=e.pointerId;
    locate(e);
    paint();
  });
  canvas.addEventListener('pointermove',e=>{
    if (e.pointerId===pointer) {
      locate(e);
      if (!moving) paint();
    } else if (pointer===null && !key && !veil && e.pointerType==='mouse') locate(e);
  });
  for (const event of ['pointerup','pointercancel','lostpointercapture'])
    canvas.addEventListener(event,e=>{
      if (e.pointerId===pointer) { pointer=null; paint(); }
    });
  window.addEventListener('blur',release);
  window.addEventListener('keydown',e=>{
    if (e.code==='Escape') {
      if (reading) back();
      else if (note.matches(':focus, :hover')) note.classList.add('quiet');
    }
    if (reading) return;
    if (key && e.code.startsWith('Arrow')) {
      e.preventDefault();
      const step=e.shiftKey?10:1;
      const dx=Number(e.code==='ArrowRight')-Number(e.code==='ArrowLeft');
      const dy=Number(e.code==='ArrowDown')-Number(e.code==='ArrowUp');
      point.x=clamp(point.x+dx*step/AntSky.directions);
      point.y=clamp(point.y+dy*step/view.span());
      if (!moving) paint();
    }
    if (e.code==='Space' && e.target!==button) {
      e.preventDefault();
      if (!key) { key=true; paint(); }
    }
  });
  window.addEventListener('keyup',e=>{
    if (key && e.code==='Space') { key=false; paint(); }
  });
  window.addEventListener('resize',resize);
  document.addEventListener('visibilitychange',()=>{ if (document.hidden) release(); schedule(); });
  button.addEventListener('click',()=>{ moving=true; schedule(); });
  reduce.addEventListener('change',()=>{ moving=!reduce.matches; paint(); schedule(); });
  turnPage();
  resize();
  schedule();
})();
