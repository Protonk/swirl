(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const machine=el('machine'),sky=el('horizon'),ink=new Ink(machine);
  const ctx=sky.getContext('2d',{alpha:false}),track=el('track');
  const dialog=document.querySelector('dialog'),reduce=matchMedia('(prefers-reduced-motion: reduce)');
  const frames=Eclipse.journey(),seats=frames[0].field.tables.length;
  const params=new URLSearchParams(location.search);
  const index=(key,lo,hi)=>Scale.clamp(Math.floor(Number(params.get(key))||0),lo,hi);
  let seat=index('seat',1,seats)-1,ride=Eclipse.ride(frames,seat);
  const start=index('call',0,Eclipse.end);
  let row=ride.stops[start];
  if(params.has('sample')&&start&&row-ride.stops[start-1]===Eclipse.rise)
    row=ride.stops[start-1]+index('sample',1,Eclipse.rise);
  let playing=!params.has('call')&&!reduce.matches,last=0,raf=0;
  let counts,image,bytes,pitch;
  const current=()=>ride.samples[row];
  const paperURL='https://protonk.github.io/swirl/freehand/';
  const links=()=>{
    const {field}=frames[current().call];
    const hash=Paper.pack(field,Eclipse.view(field));
    el('paper').href=paperURL+hash;
    el('sky').href=SkyLink.fromPaper(paperURL,hash,'oldest');
  };

  function picture(){
    const {w,h,g}=ink;
    const {call,t,lane}=current(),{field,step}=frames[call];
    // Pan with the six generations. Keep the drawing on the same
    // ruler during a meeting, even if the current extremes change.
    const span=10.35;
    const completed=Math.floor(call/Eclipse.period);
    const centre=22.45+completed+Math.min(1,(call%Eclipse.period)/42);
    const view={centre,zoom:h/(span*Scale.pitch(h,1))};
    const opening=t<1?{...step,x:ink.x(lane),t}:null;
    ink.travels.clear();
    ink.draw({field,view,marks:Scale.marks(view,h),hands:[],echoes:[],opening});
    const hit=ink.hits.find(v=>v.piece.lane===lane && !v.piece.pair);
    if(hit){
      g.beginPath();
      g.arc(hit.x,hit.y,ink.r*1.47,0,2*Math.PI);
      g.lineWidth=2;g.strokeStyle='#ffda91';g.stroke();
      g.fillStyle='#ffda91';g.fillRect(hit.x-2,hit.y-2,4,4);
    }
    const table=field.tables.find(p=>p.lane===lane);
    el('rider').textContent='Table '+String(table.n);
  }

  function expose(){
    counts=Eclipse.expose(frames,ride.samples,sky.width);
  }
  function panorama(){
    const {width:w,height:h}=sky;
    let lit=0;
    for(let i=row*w;i<(row+1)*w;i++)if(counts[i])lit++;
    el('spread').innerHTML='<span>294 sights in </span>'+lit+' pixels';
    for(let j=0,i=0;j<h;j++){
      const k=(row+Math.floor((h-1-j)/pitch))%ride.samples.length;
      for(let x=k*w,end=x+w;x<end;x++)bytes[i++]=BottlePrint.colour[counts[x]];
    }
    ctx.putImageData(image,0,0);
  }
  function paint(){
    const {call}=current();
    picture();
    panorama();
    if(el('call').textContent!=='Call '+call){
      el('call').textContent='Call '+call;
      track.value=call;
      el('back').disabled=call===0;
      el('forward').disabled=call===Eclipse.end;
      for(const b of el('jumps').children)b.setAttribute('aria-current',Number(b.textContent)===call);
      links();
    }
  }
  function resize(){
    ink.resize();
    const scale=Math.min(3,devicePixelRatio);
    const u=(x+.5)/sky.width,v=(y+.5)/sky.height;
    sky.width=Math.max(1,Math.min(4096,Math.round(sky.clientWidth*scale)));
    sky.height=Math.max(1,Math.min(4096,Math.round(sky.clientHeight*scale)));
    pitch=Math.ceil(sky.height/900);
    image=ctx.createImageData(sky.width,sky.height);
    bytes=new Uint32Array(image.data.buffer);
    expose();paint();
    if(keyboard){
      x=Math.floor(u*sky.width);
      y=Math.floor(v*sky.height);
      inspectPixel();
    }
  }

  function tick(now){
    if(!last)last=now;
    const next=(row+1)%ride.samples.length;
    const pause=current().call%42===0&&current().t===1;
    const delay=pause?1200:ride.samples[next].call===current().call?32:115;
    if(now-last>=delay){
      row=next;
      last=Math.max(now-delay, last+delay);
      paint();
    }
    raf=requestAnimationFrame(tick);
  }
  function play(on){
    if(on&&keyboard)hidePixel();
    cancelAnimationFrame(raf);
    playing=on;last=0;
    el('play').textContent=playing?'Pause':'Play';
    el('play').classList.toggle('playing',playing);
    if(playing&&!dialog.open&&!document.hidden)raf=requestAnimationFrame(tick);
  }
  function go(call){
    play(false);
    row=ride.stops[Scale.clamp(call,0,Eclipse.end)];
    paint();
  }
  function board(i){
    const call=current().call;
    if(i===seat)return;
    seat=(i+seats)%seats;
    ride=Eclipse.ride(frames,seat);
    row=ride.stops[call];
    expose();paint();
  }
  el('prev').onclick=()=>board(seat-1);
  el('next').onclick=()=>board(seat+1);
  machine.onpointerdown=e=>{
    const rect=machine.getBoundingClientRect();
    const hit=ink.hit(e.clientX-rect.left,e.clientY-rect.top,true);
    if(hit)board(frames[0].field.tables.findIndex(t=>t.lane===hit.piece.lane));
  };
  let resume=false,keyboard=false;
  sky.onpointerdown=e=>{
    if(keyboard)hidePixel();
    else resume=playing;
    sky.setPointerCapture(e.pointerId);
    play(false);
    count(e);
  };
  function countAt(x,y){
    x=Scale.clamp(x,0,sky.width-1);y=Scale.clamp(y,0,sky.height-1);
    const k=(row+Math.floor((sky.height-1-y)/pitch))%ride.samples.length;
    const n=counts[k*sky.width+x];
    el('count').textContent='Call '+ride.samples[k].call+' · '+n+(n===1?' sight':' sights')+' in this pixel';
    el('count').hidden=false;
  }
  function count(e){
    const rect=sky.getBoundingClientRect();
    countAt(Math.floor((e.clientX-rect.left)*sky.width/rect.width),Math.floor((e.clientY-rect.top)*sky.height/rect.height));
  }
  const marker=el('pixel');
  let x=0,y=0;
  function inspectPixel(){
    if(!keyboard){resume=playing;play(false);keyboard=true}
    marker.hidden=false;
    marker.style.left=(sky.offsetLeft+(x+.5)*sky.clientWidth/sky.width)+'px';
    marker.style.top=(sky.offsetTop+(y+.5)*sky.clientHeight/sky.height)+'px';
    countAt(x,y);
  }
  function hidePixel(){
    keyboard=false;
    marker.hidden=el('count').hidden=true;
  }
  sky.onblur=()=>{
    if(!keyboard)return;
    hidePixel();
    play(resume);
  };
  sky.onkeydown=e=>{
    if(e.ctrlKey||e.altKey||e.metaKey)return;
    if(!keyboard||e.key==='Enter'){
      x=Math.floor(sky.width/2);
      y=Math.floor(sky.height/2);
    }
    const step=e.shiftKey?10:1;
    switch(e.key){
      case 'ArrowLeft': x-=step; break;
      case 'ArrowRight': x+=step; break;
      case 'ArrowUp': y-=step; break;
      case 'ArrowDown': y+=step; break;
      case 'Enter': break;
      default: return;
    }
    e.preventDefault();
    e.stopPropagation();
    x=Scale.clamp(x,0,sky.width-1);
    y=Scale.clamp(y,0,sky.height-1);
    inspectPixel();
  };
  sky.onpointermove=e=>{if(sky.hasPointerCapture(e.pointerId))count(e)};
  sky.onlostpointercapture=()=>{el('count').hidden=true;play(resume)};
  el('play').onclick=()=>play(!playing);
  el('back').onclick=()=>go(current().call-1);
  el('forward').onclick=()=>go(current().call+1);
  track.oninput=()=>go(Number(track.value));
  for(const n of [0,42,84,168,252,336,420,504]){
    const b=document.createElement('button');
    b.textContent=n;
    b.style.left=n*100/Eclipse.end+'%';
    b.setAttribute('aria-label','Jump to call '+n);
    b.onclick=()=>go(n);
    el('jumps').append(b);
  }
  let timer;
  el('copy').onclick=async()=>{
    const url=new URL('https://protonk.github.io/swirl/eclipse/');
    url.searchParams.set('call',current().call);
    url.searchParams.set('seat',seat+1);
    if(current().t<1)url.searchParams.set('sample',current().t*Eclipse.rise);
    try{
      await navigator.clipboard.writeText(url.href);
      el('copy').textContent='Copied';
      clearTimeout(timer);
      timer=setTimeout(()=>el('copy').textContent='Copy ride',1500);
    }catch{window.prompt('Copy this ride',url.href)}
  };
  el('about').onclick=()=>{dialog.showModal();play(playing)};
  dialog.onclose=()=>play(playing);
  document.addEventListener('visibilitychange',()=>play(playing));
  reduce.addEventListener('change',()=>{if(reduce.matches)play(false)});
  document.addEventListener('keydown',e=>{
    if(dialog.open||e.ctrlKey||e.altKey||e.metaKey)return;
    if(e.code==='Space'&&!(e.target instanceof HTMLButtonElement)){
      e.preventDefault();if(!e.repeat)play(!playing);
    }
    if(e.code==='ArrowLeft'||e.code==='ArrowRight'){
      e.preventDefault();
      go(current().call+(e.code==='ArrowLeft'?-1:1));
    }
  });
  window.addEventListener('resize',resize);
  resize();play(playing);
})();
