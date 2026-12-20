// One playhead for both drawings. Handling a sheet never moves either guest.
(() => {
  'use strict';
  const figures = [...document.querySelectorAll('figure')];
  const animate = document.querySelector('button');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (x,a,b) => Math.max(a,Math.min(x,b));
  let moving, previous, frame;
  let time = 2.26;
  const plates = figures.map((figure,i) => {
    const [base,active,ruler] = figure.querySelectorAll('canvas');
    const plate = new Engraving(base,active,i===1);
    plate.ruler = ruler;
    controls(plate);
    return plate;
  });

  // Lay the same stroke out straight. One gap is one guest moving.
  function measure(plate,move) {
    const {ruler,period,bottle} = plate;
    const {clientWidth:w,clientHeight:h} = ruler;
    const c = ruler.getContext('2d');
    const {distance,rubbing}=Journeys.mark(bottle,move);
    const step = (w-16)/6;
    const x = (w-period*step)*.5;
    const tip = x+distance*step;
    c.clearRect(0,0,w,h);
    c.fillStyle='#aaa79e';
    c.fillRect(x,h/2-.5,period*step,1);
    c.fillStyle='#d83920';
    c.fillRect(rubbing ? tip : x, h/2-.8, step*(rubbing ? period-distance : distance),1.6);
    for (let i=0; i<=period; i++) {
      c.beginPath();
      c.arc(x+i*step,h/2,1.9,0,2*Math.PI);
      c.fillStyle='#383c38';
      c.fill();
    }
    c.beginPath();
    c.arc(tip,h/2,3.8,0,2*Math.PI);
    c.fillStyle = rubbing ? '#faf8f1' : '#d83920';
    c.fill();
    c.lineWidth = 1.5;
    c.strokeStyle = '#d83920';
    c.stroke();
  }

  function paint(now) {
    frame=null;
    if (moving && previous!=null) time = (time+(now-previous)/2300)%12;
    previous=now;
    const move = time-.73*Math.sin(2*Math.PI*time)/(2*Math.PI);
    for (const plate of plates) {
      if (plate.dirty) { plate.etch(); plate.dirty=false; }
      plate.draw(move);
      measure(plate,move);
    }
    if (moving) queue();
  }
  function queue() {
    if (frame==null && !document.hidden) frame=requestAnimationFrame(paint);
  }
  function restart() {
    cancelAnimationFrame(frame);
    frame=previous=null;
    queue();
  }
  function motion(allow=false) {
    moving=allow || !preference.matches;
    animate.hidden=moving;
    restart();
  }
  function resize() {
    for (const plate of plates) {
      const {ruler}=plate, dpr=Math.min(devicePixelRatio||1,2.5);
      ruler.width=Math.round(ruler.clientWidth*dpr);
      ruler.height=Math.round(ruler.clientHeight*dpr);
      ruler.getContext('2d').setTransform(dpr,0,0,dpr,0,0);
      plate.resize();
    }
    queue();
  }

  function controls(plate) {
    const c=plate.active, touches=new Map();
    let tap, lastTap, pinch;
    function update(dx,dy) {
      const a=plate.angles;
      const scale=3.6/Math.min(plate.w,plate.h);
      a.yaw+=dx*scale;
      a.pitch+=dy*scale;
      plate.dirty=true;
      queue();
    }
    function magnify(factor,from,to=from) {
      const box=c.getBoundingClientRect();
      const zoom=clamp(plate.zoom*factor,.58,2.6), ratio=zoom/plate.zoom;
      const limit=Math.max(0,(zoom-1)/2);
      function pan(offset,centre,extent,k) {
        const a = from ? (from[k]-centre)/extent : 0;
        const b = to ? (to[k]-centre)/extent : 0;
        return clamp(b+(offset-a)*ratio,-limit,limit);
      }
      plate.panX=pan(plate.panX,box.left+box.width/2,box.width,'clientX');
      plate.panY=pan(plate.panY,box.top+box.height/2,box.height,'clientY');
      plate.zoom=zoom;
      update(0,0);
    }
    function reset() {
      plate.reset();
      update(0,0);
    }
    function fingers() {
      const [a,b]=touches.values();
      return {clientX:(a.clientX+b.clientX)/2,clientY:(a.clientY+b.clientY)/2,
        span:Math.max(8,Math.hypot(a.clientX-b.clientX,a.clientY-b.clientY))};
    }
    c.addEventListener('pointerdown',e=>{
      if (e.button!==0 || touches.size>=2) return;
      c.setPointerCapture(e.pointerId);
      touches.set(e.pointerId,e);
      tap=touches.size===1 ? e : null;
      if (!tap) lastTap=null;
    });
    c.addEventListener('pointermove',e=>{
      const old=touches.get(e.pointerId);
      if (!old) return;
      const dx=e.clientX-old.clientX, dy=e.clientY-old.clientY;
      if (tap && Math.hypot(dx,dy)<4) return;
      tap=null;
      const start=touches.size===2 && fingers();
      touches.set(e.pointerId,e);
      if (start) {
        const end=fingers();
        magnify(end.span/start.span,start,end);
      }
      else if (e.shiftKey) magnify(1,old,e);
      else update(dx,dy);
    });
    for (const event of ['pointerup','pointercancel','lostpointercapture']) {
      c.addEventListener(event,e=>{
        if (!touches.delete(e.pointerId)) return;
        if (tap && event==='pointerup' && e.timeStamp-tap.timeStamp<350) {
          if (lastTap && e.timeStamp-lastTap.timeStamp<350 &&
              Math.hypot(e.clientX-lastTap.clientX,e.clientY-lastTap.clientY)<30) {
            reset();
            lastTap=null;
          } else lastTap=e;
        } else lastTap=null;
        tap=null;
      });
    }
    c.addEventListener('wheel',e=>{
      e.preventDefault();
      const delta=e.deltaY*(e.deltaMode===1 ? 16 : e.deltaMode===2 ? plate.h : 1);
      magnify(Math.exp(clamp(-delta*(e.ctrlKey ? .01 : .002),-.65,.65)),e);
    },{passive:false});
    c.addEventListener('gesturestart',e=>{e.preventDefault(); pinch=e.scale;});
    c.addEventListener('gesturechange',e=>{
      e.preventDefault();
      if (!touches.size && pinch && e.scale>0) {
        magnify(e.scale/pinch, Number.isFinite(e.clientX) ? e : null);
      }
      pinch=e.scale;
    });
    c.addEventListener('keydown',e=>{
      if (e.metaKey || e.altKey || e.ctrlKey) return;
      switch (e.key) {
        case 'ArrowLeft': update(-20,0); break;
        case 'ArrowRight': update(20,0); break;
        case 'ArrowUp': update(0,-20); break;
        case 'ArrowDown': update(0,20); break;
        case '+': case '=': magnify(1.17); break;
        case '-': magnify(1/1.17); break;
        case '0': case 'Home': reset(); break;
        default: return;
      }
      e.preventDefault();
    });
  }

  document.addEventListener('visibilitychange',restart);
  preference.addEventListener('change',()=>motion());
  animate.addEventListener('click',e=>{
    motion(true);
    if (e.detail===0) plates[0].active.focus({preventScroll:true});
  });
  window.addEventListener('resize',resize);
  resize();
  motion(new URLSearchParams(location.search).get('motion')==='on');
})();
