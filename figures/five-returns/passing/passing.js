// One playhead for all walks. Handling a sheet never moves either guest.
(() => {
  'use strict';
  const main=document.querySelector('main'),all=document.querySelector('#all');
  const animate = document.querySelector('#animate');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (x,a,b) => Math.max(a,Math.min(x,b));
  let moving, previous, frame;
  let time = 8.43;
  const names=['Three','Four','Five','Six','Seven','Eight','Nine'];
  function prepare(n){
    const figure=document.querySelector('#drawing').content.firstElementChild.cloneNode(true);
    figure.dataset.points=n;
    main.append(figure);
    const plate=new Impression(figure);
    const label=figure.querySelector('.name'),name=names[n-3];
    const {faces}=plate.model.map;
    label.textContent=name;
    label.title='Show '+name.toLowerCase()+' points alone';
    plate.active.setAttribute('aria-label',name+' points. '+faces.length+
      (faces.length===1?' walk of ':' walks of ')+faces[0].length+
      ' steps. Drag or use the arrow keys to turn. Pinch, scroll or use plus and minus to zoom. Double tap or press Home to reset.');
    label.onclick=()=>show(main.classList.contains('single')?null:n);
    const prev=figure.querySelector('.prev'),next=figure.querySelector('.next');
    prev.disabled=n===3;
    next.disabled=n===9;
    prev.onclick=()=>show(n-1,'.prev');
    next.onclick=()=>show(n+1,'.next');
    if(faces.length>1)chooseWalk(plate);
    controls(plate);
    return plate;
  }
  const plates=[4,5,6].map(prepare);
  let visible=plates,extra;
  function show(n,focus='.name'){
    const single=!!n;
    main.classList.toggle('single',single);
    all.hidden=!single;
    if(extra){extra.figure.remove();extra=null}
    // Keep each of the three original cameras. Only the current extra
    // sheet needs to be resident when looking beyond the opening spread.
    if(single&&!plates.some(p=>p.n===n))extra=prepare(n);
    visible=single?[extra||plates.find(p=>p.n===n)]:plates;
    for(const p of extra?[...plates,extra]:plates){
      p.figure.hidden=!visible.includes(p);
      const label=p.figure.querySelector('.name');
      label.title=single?'See all three':'Show '+label.textContent.toLowerCase()+' points alone';
    }
    resize();
    const figure=visible[0].figure;
    const target=figure.querySelector(focus);
    (target.disabled?figure.querySelector('.name'):target).focus({preventScroll:true});
  }
  all.onclick=()=>show(null);
  const notes=document.querySelector('#notes');
  document.querySelector('#about').onclick=()=>notes.showModal();
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!notes.open&&!all.hidden)show(null);
  });

  // One row for each pen. Isolating a row only changes what's shown.
  function chooseWalk(plate){
    const {ruler,model}=plate,count=model.map.faces.length;
    ruler.removeAttribute('aria-hidden');
    ruler.tabIndex=0;
    ruler.setAttribute('role','button');
    ruler.title='Choose a row to follow one pencil. Choose it again to see them all.';
    function select(index){
      plate.solo=index;
      const label=index<0?'All '+count+' pencils':'Pencil '+(index+1)+' of '+count;
      ruler.setAttribute('aria-label',label+'. Press space to cycle through the pencils.');
      queue();
    }
    ruler.onclick=e=>{
      const box=ruler.getBoundingClientRect();
      const row=clamp(Math.floor((e.clientY-box.top)*count/box.height),0,count-1);
      select(row===plate.solo?-1:row);
    };
    ruler.onkeydown=e=>{
      if(e.key!==' '&&e.key!=='Enter')return;
      e.preventDefault();
      select(plate.solo+1===count?-1:plate.solo+1);
    };
    select(-1);
  }

  function measure(plate,move) {
    const {ruler,model}=plate;
    const {clientWidth:w,clientHeight:h}=ruler;
    const faces=model.map.faces;
    const c=ruler.getContext('2d'),gap=h/faces.length;
    c.clearRect(0,0,w,h);
    for(const [j,f] of faces.entries()){
      c.globalAlpha=plate.solo<0||plate.solo===j?1:.25;
      const {distance,rubbing}=Sheets.state(f.length,move);
      const step=(w-14)/Math.max(20,f.length);
      const x=(w-f.length*step)*.5,y=h/2+(j-(faces.length-1)/2)*gap;
      const tip=x+distance*step;
      c.fillStyle='#aaa79e';
      c.fillRect(x,y-.5,f.length*step,1);
      c.fillStyle='#d83920';
      c.fillRect(rubbing?tip:x,y-.85,step*(rubbing?f.length-distance:distance),1.7);
      for(let i=0;i<=f.length;i++) {
        c.beginPath();c.arc(x+i*step,y,Math.min(1.75,step*.28),0,2*Math.PI);
        c.fillStyle='#383c38';c.fill();
      }
      c.beginPath();c.arc(tip,y,3.6,0,2*Math.PI);
      c.fillStyle=rubbing?'#faf8f1':'#d83920';c.fill();
      c.lineWidth=1.5;c.strokeStyle='#d83920';c.stroke();
    }
    c.globalAlpha=1;
  }

  function paint(now) {
    frame=null;
    if (moving && previous!=null) time += (now-previous)/1450;
    previous=now;
    const move = time-.73*Math.sin(2*Math.PI*time)/(2*Math.PI);
    for (const plate of visible) {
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
    for (const plate of visible) {
      const {ruler}=plate, dpr=Math.min(devicePixelRatio||1,2.5);
      ruler.width=Math.round(ruler.clientWidth*dpr);
      ruler.height=Math.round(ruler.clientHeight*dpr);
      ruler.getContext('2d').setTransform(dpr,0,0,dpr,0,0);
      plate.resize();
    }
    queue();
  }

  // The same handling as the original in site/trace.js.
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
    if (e.detail===0) visible[0].active.focus({preventScroll:true});
  });
  window.addEventListener('resize',resize);
  resize();
  motion(new URLSearchParams(location.search).get('motion')==='on');
})();
