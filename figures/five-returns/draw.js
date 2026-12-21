(() => {
  'use strict';
  const R=Returns, {tau,mod}=R;
  const $=id=>document.getElementById(id);
  const ink='#1f292b',paper='#f8f6f0',red='#ac361d';
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  let n=location.hash==='#six'?6:location.hash==='#four'?4:5,t=0,setting=20,playing=!motion.matches;
  let k=0,lap,section,windowRecord,previous=null,frame=null;
  let rotation=-.24,drag=null,segments=[],width,height,scale;
  const canvas=$('trace'), c=canvas.getContext('2d');
  const format=v=>String(v/10);
  const dot=(x,y,r,fill,stroke=fill,w=1)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+
    '" fill="'+fill+'" stroke="'+stroke+'" stroke-width="'+w+'"/>';
  const line=(x,y,a,b,color,w)=>'<line x1="'+x+'" y1="'+y+'" x2="'+a+'" y2="'+b+
    '" stroke="'+color+'" stroke-width="'+w+'"/>';
  const label=(x,y,text,cl='')=>'<text x="'+x+'" y="'+y+'" class="'+cl+'">'+text+'</text>';

  function configure(){
    lap=R.period(n,setting,120);
    section=R.section(n);
    windowRecord=Array.from({length:n+1},(_,i)=>R.row(n,setting,i,120)[0]);
    $('samples').innerHTML=windowRecord.map((v,i)=>'<button title="After '+i+
      ' steps" aria-label="Step '+i+', reading '+format(v)+'">'+format(v)+'</button>').join('');
    $('value').value=format(setting);
    $('phase').value=setting/10;
    $('four').setAttribute('aria-pressed',n===4);
    $('five').setAttribute('aria-pressed',n===5);
    $('six').setAttribute('aria-pressed',n===6);
    $('pencil').hidden=n!==6;
    document.querySelector('h1').textContent=n===6?'A sixth point':'A fifth point';
    document.title=document.querySelector('h1').textContent+' · The dials · Swirl';
    document.querySelector('.more a').href='index.html'+(n===6?'#six':n===4?'#four':'');
    $('rule').textContent=lap===1?'Every dial agrees. The window stays at '+format(windowRecord[0])+'.':
      n!==5?'Each neighbour has the opposite reading. One turn of the outline reverses the setting.':
      'The equal pair gives away one edge. The red line marks where the sign rule fails.';
    $('path').textContent=lap===1?'The pencil comes home with the outline. It draws the same circle at 0 and 6.':
      n===6&&$('double').checked?'Opposite arrows cancel. The pencil draws one circle twice while the readings exchange.':
      n!==5?'The pencil goes twice around the large circle and once around its waist.':
      'Five times around the large circle and twice around its waist. The trace is a cinquefoil.';
    $('fibre').textContent=n!==5?'The two ways from 0 to 6 make a circle. Turning one place exchanges them.':
      'Five placements of the equal pair. Two ways from 0 to 6 for each. All ten paths share their ends.';
    $('result').textContent='All readings return after '+lap+(lap===1?' place.':' places.');
    prepare();
    paint();
  }

  // One station takes two seconds including a brief rest at each window.
  function showStep(value){
    k=Math.floor(value);
    if(k===n)return n;
    const a=Math.max(0,Math.min(1,(value-k-.17)/.73));
    return k+a*a*(3-2*a);
  }
  function rim(dials){
    const coords=dials.map(({angle})=>[-99*Math.sin(angle),-99*Math.cos(angle)]);
    const bad=R.breaks(R.row(n,setting,0,120),120);
    let html='<circle r="99" fill="none" stroke="#bbbdb5" stroke-dasharray="2 4"/>';
    for(let j=0;j<n;j++){
      const [x,y]=coords[j],[a,b]=coords[(j+1)%n];
      html+=line(x,y,a,b,bad.includes(j)?red:ink,bad.includes(j)?3:1.35);
    }
    for(let j=0;j<n;j++){
      const [x,y]=coords[j];
      html+=dot(x,y,21,paper,ink,1.3)+label(x,y+5,format(Math.round(10*dials[j].value)));
    }
    html+=dot(0,0,2,ink)+'<path d="M-5 -136H5L0 -128Z" fill="'+red+'"/>';
    $('rim').innerHTML=html;
  }

  // A transverse section at the most recent return of the outline.
  // Opposite arcs are drawn on opposite sides of the page.
  function slice(){
    const m=section.arcs.length,r=95;
    const u=setting*tau/120, y=-r*Math.cos(u);
    const current=section.place(k,setting<=60?1:-1);
    const size=i=>(i<m/2?1:-1)*(m===2?94:15+24*(i%(m/2)));
    let html='';
    for(let i=0;i<m;i++){
      const d=size(i);
      const path='M0 -95 A'+Math.abs(d)+' 95 0 0 '+(d>0?1:0)+' 0 95';
      const active=i===current&&lap!==1;
      html+='<path d="'+path+'" fill="none" stroke="'+(active?red:'#798481')+
        '" stroke-width="'+(active?2.6:1.1)+'"/>';
      if(lap!==1)html+=dot(d*Math.abs(Math.sin(u)),y,active?5:2.4,active?red:paper,active?paper:'#798481');
    }
    html+=dot(0,-r,5,setting%120===0?red:ink,paper)+dot(0,r,5,setting===60?red:ink,paper);
    html+=label(0,-110,'0')+label(0,121,'6');
    if(lap!==1)html+=dot(size(current)*Math.abs(Math.sin(u)),y,5,red,paper,1.4);
    $('slice').innerHTML=html;
    for(const [i,button] of [...$('samples').children].entries())
      button.setAttribute('aria-current',i===k);
  }

  // Put the outline angle on the large circle. The measured vector
  // controls the small circle. Only the drawing uses floating point.
  function project(step,dials){
    const {x,y}=R.measure(dials,$('double').checked),a=tau*step+rotation;
    const radius=1+.52*x;
    const u=radius*Math.cos(a),v=radius*Math.sin(a),z=.52*y;
    const unit=.30*Math.min(width,height*1.06);
    return [width/2+u*unit,height/2+(.90*v-.436*z)*unit,.436*v+.90*z];
  }
  function prepare(){
    const box=canvas.getBoundingClientRect();
    scale=Math.min(devicePixelRatio||1,3);
    width=box.width;height=box.height;
    canvas.width=Math.round(width*scale);canvas.height=Math.round(height*scale);
    c.setTransform(scale,0,0,scale,0,0);
    c.lineCap='round';
    segments=[];
    let prev=project(0,R.pose(n,0,setting/10));
    for(let j=1;j<=lap*144;j++){
      const step=j/144,p=project(step,R.pose(n,step,setting/10));
      segments.push({from:prev,to:p,step,depth:(p[2]+prev[2])/2});
      prev=p;
    }
    // Leave a small gap under each crossing. Only the display is cut.
    const gap=2.05*Math.min(3.5,width/98);
    for(const s of segments) {
      const x=(s.from[0]+s.to[0])/2,y=(s.from[1]+s.to[1])/2;
      for(const q of segments) {
        if(q.depth<s.depth+.11 || Math.abs(q.from[0]-x)>gap*2.5 ||
            Math.abs(q.from[1]-y)>gap*2.5)continue;
        const dx=q.to[0]-q.from[0],dy=q.to[1]-q.from[1];
        const u=Math.max(0,Math.min(1,((x-q.from[0])*dx+(y-q.from[1])*dy)/(dx*dx+dy*dy)));
        if((x-q.from[0]-u*dx)**2+(y-q.from[1]-u*dy)**2<gap*gap){s.hidden=true;break}
      }
    }
  }
  function trace(step,dials){
    c.clearRect(0,0,width,height);
    const w=Math.min(3.5,width/98);
    c.lineWidth=w;
    for(const [lit,colour] of [[false,ink],[true,red]]){
      let start=true;
      c.beginPath();
      for(const s of segments) {
        if(s.hidden||(mod(step-s.step,lap)<.42)!==lit){start=true;continue}
        if(start)c.moveTo(s.from[0],s.from[1]);
        c.lineTo(s.to[0],s.to[1]);
        start=false;
      }
      c.strokeStyle=colour;c.stroke();
    }
    const [x,y]=project(step,dials);
    c.beginPath();c.arc(x,y,2.05*w,0,tau);c.fillStyle=red;c.fill();
    c.lineWidth=1.5;c.strokeStyle=paper;c.stroke();
  }
  function paint(){
    const step=showStep(t);
    const dials=R.pose(n,step,setting/10);
    rim(dials);
    trace(step,dials);
    slice();
  }
  function loop(now){
    if(previous!==null)t=mod(t+Math.min(180,now-previous)/2000,n+1);
    previous=now;
    // Hold the last snapshot, then begin again in the same pose.
    if(t>n+0.24)t=0;
    paint();
    frame=requestAnimationFrame(loop);
  }
  function run(on){
    playing=on;
    $('run').textContent=on?'Pause':'Play';
    cancelAnimationFrame(frame);
    previous=null;
    if(on&&!document.hidden)frame=requestAnimationFrame(loop);
  }
  function visit(i){run(false);t=i;paint()}
  $('step').onclick=()=>visit(k===n?1:k+1);
  $('run').onclick=()=>run(!playing);
  $('reset').onclick=()=>{t=0;rotation=-.24;setting=20;$('double').checked=false;configure()};
  $('double').onchange=configure;
  for(const [id,num] of [['four',4],['five',5],['six',6]]) $(id).onclick=()=>{
    n=num;t=0;configure();
  };
  function setDial(v){
    // Set the dials at a whole step so the trial at zero is repeatable.
    run(false); t=k; setting=v; configure();
  }
  $('phase').oninput=e=>setDial(Math.round(10*Number(e.target.value)));
  for(const button of document.querySelectorAll('[data-set]'))button.onclick=()=>{
    setDial(10*Number(button.dataset.set));
  };
  $('samples').onclick=e=>{
    if(e.target.tagName==='BUTTON')visit([...$('samples').children].indexOf(e.target));
  };
  canvas.addEventListener('pointerdown',e=>{
    if(!e.isPrimary)return;
    canvas.setPointerCapture(e.pointerId);
    drag={x:e.clientX,angle:rotation};
  });
  canvas.addEventListener('pointermove',e=>{
    if(!drag||!e.isPrimary)return;
    rotation=drag.angle+4*(e.clientX-drag.x)/width;
    prepare();paint();
  });
  canvas.addEventListener('lostpointercapture',()=>{drag=null});
  window.addEventListener('resize',()=>{prepare();paint()});
  document.addEventListener('visibilitychange',()=>run(playing));
  motion.addEventListener('change',()=>run(!motion.matches));

  function book(){
    const selected=Number($('vertex').value);
    $('number').value=selected;
    const pos=i=>20+i*19;
    $('pages').innerHTML=R.roads().map((edges,p)=>{
      let html='<svg viewBox="0 0 405 115" role="img" aria-label="Page '+p+'">'+label(12,18,p,'small');
      const nodes=new Set();
      for(const [i,j] of edges.sort((a,b)=>Number(a.includes(selected))-Number(b.includes(selected)))){
        const focus=i===selected||j===selected;
        if(focus)nodes.add(i===selected?j:i);
        const rx=9.5*(j-i),ry=4.7*(j-i);
        html+='<path d="M'+pos(i)+' 100 A'+rx+' '+ry+' 0 0 1 '+pos(j)+
          ' 100" fill="none" stroke="'+(focus?red:'#9da39b')+'" stroke-width="'+(focus?2.5:1.25)+'"/>';
      }
      html+=line(pos(0),100,pos(19),100,ink,1);
      for(let i=0;i<20;i++)html+=dot(pos(i),100,i===selected?4.6:3,i===selected||nodes.has(i)?red:ink);
      return html+'</svg>';
    }).join('');
  }
  $('vertex').oninput=book;
  configure();book();run(playing);
})();
