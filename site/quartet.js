// One playhead for all walks. Handling a sheet never moves either guest.
(() => {
  'use strict';
  const main=document.querySelector('main');
  const animate = document.querySelector('#animate');
  const preference = matchMedia('(prefers-reduced-motion: reduce)');
  const clamp = (x,a,b) => Math.max(a,Math.min(x,b));
  let moving, previous, frame;
  let time = 8.43;
  const names=['Three','Four','Five','Six'];
  let selected=null;
  function prepare(n){
    const figure=document.querySelector('#drawing').content.firstElementChild.cloneNode(true);
    figure.dataset.points=n;
    main.append(figure);
    const plate=new Impression(figure);
    const label=figure.querySelector('.name'),name=names[n-3];
    const {faces}=plate.model.map;
    label.textContent=name;
    label.title='Enlarge '+name;
    plate.active.setAttribute('aria-label',name+' points. '+faces.length+
      (faces.length===1?' walk of ':' walks of ')+faces[0].length+
      ' steps. Drag or use the arrow keys to turn. Pinch, scroll or use plus and minus to zoom. Double tap or press Home to reset.');
    label.onclick=()=>focusOn(selected===plate?null:plate);
    if(faces.length>1)chooseWalk(plate);
    controls(plate);
    return plate;
  }
  const plates=names.map((_,i)=>prepare(i+3));
  const notes=document.querySelector('#notes');
  document.querySelector('#about').onclick=()=>notes.showModal();
  document.addEventListener('keydown',e=>{
    if(e.key==='Escape'&&!notes.open&&selected)focusOn(null);
  });

  function focusOn(plate){
    selected=plate;
    main.classList.add('moving');
    arrange();
  }

  // Move the live layers with transforms. Size the ink for the destination
  // once per change, keeping the same mesh, camera and playhead.
  function arrange(){
    const w=main.clientWidth,h=main.clientHeight;
    if(!w||!h)return;
    const columns=w>1.24*h?4:2,rows=4/columns;
    const short=h<450;
    const label=clamp(Math.min(w/columns/230,h/470),.74,1.11);
    const bigLabel=clamp(h/670,.69,1.08),smallLabel=short ? .62 : .75;
    const gap=Math.min(h*.056,50);
    const railHeight=89*smallLabel;
    const available=h-railHeight-89*bigLabel;
    const small=Math.min(w/3,Math.max(48,available*.23));
    const large=Math.min(w*.98,Math.max(72,available-small));
    const normal=Math.max(48,Math.min(w/columns,(h-gap*(rows-1))/rows-89*label,large*.84));
    const rowDistance=normal+89*label+gap;
    const pitch=Math.min(w/columns,normal*1.31);
    const railWidth=Math.min(w/3,small*1.92);
    const spare=Math.max(0,available-large-small);
    const start=spare*.36;
    const diameter=Math.ceil(Math.max(normal,large,small));
    main.style.setProperty('--plate',diameter+'px');
    let j=0;
    for(const [i,plate] of plates.entries()){
      const {figure,ruler}=plate;
      const active=plate===selected;
      let x,y,side,scale;
      if(!selected){
        side=normal;
        scale=label;
        x=w/2+(i%columns-(columns-1)/2)*pitch;
        y=(h-89*label)/2+(Math.floor(i/columns)-(rows-1)/2)*rowDistance;
      }else if(active){
        side=large;
        scale=bigLabel;
        x=w/2;
        y=start+large/2;
      }else{
        side=small;
        scale=smallLabel;
        x=w/2+(j++-1)*railWidth;
        y=h-start-railHeight-small/2;
      }
      plate.resize(side);
      figure.style.transform='translate('+x+'px,'+y+'px)';
      figure.style.setProperty('--scale',side/diameter);
      figure.style.setProperty('--offset',side/2+'px');
      figure.style.setProperty('--label-scale',scale);
      figure.style.setProperty('--ruler',clamp(side*.78/scale,120,340)+'px');
      figure.classList.toggle('focus',active);
      const button=figure.querySelector('.name');
      button.setAttribute('aria-pressed',active);
      button.title=active?'Return to all four':'Enlarge '+button.textContent;
      const dpr=Math.min(2.5,devicePixelRatio||1);
      ruler.width=Math.round(ruler.clientWidth*dpr);
      ruler.height=Math.round(ruler.clientHeight*dpr);
      ruler.getContext('2d').setTransform(dpr,0,0,dpr,0,0);
    }
    queue();
  }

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
  function resize(){
    main.classList.remove('moving');
    arrange();
  }

  // The same handling as the original in site/trace.js.
  function controls(plate) {
    const c=plate.active, touches=new Map();
    let tap, lastTap, pinch;
    function update(dx,dy) {
      const a=plate.angles;
      const scale=3.6/c.getBoundingClientRect().width;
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
    if (e.detail===0) (selected||plates[0]).active.focus({preventScroll:true});
  });
  window.addEventListener('resize',resize);
  resize();
  motion(new URLSearchParams(location.search).get('motion')==='on');
})();
