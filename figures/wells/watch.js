(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const sky=el('echo-scope'),ctx=sky.getContext('2d');
  const walkSky=el('walk-scope'),wc=walkSky.getContext('2d');
  const paperDialog=el('paper-dialog'),help=el('help');
  const gold='#f8d697',blue='#83b6e6',background='#050607',quiet='#9ea4a5';
  const defaultPaper='#1//3.2.500/6,1';
  const countText=n=>n.toLocaleString('en-US');
  let field=null,feedback=new URLSearchParams(location.search).get('feedback')!=='off',hash=null;
  let eye,current,earlier=null,playing=false,timer=0,status='';
  let port=192,metric='age',active='echo';
  let walking=Footfall.make(),walkTimer=0,walkResult=null,local=walking.dial(110);

  function fit(canvas,c){
    const box=canvas.getBoundingClientRect();
    if(!box.width||!box.height)return;
    const scale=Math.min(3,window.devicePixelRatio||1);
    const w=Math.round(box.width*scale),h=Math.round(box.height*scale);
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h}
    c.setTransform(scale,0,0,scale,0,0);
    return {w:box.width,h:box.height,x:box.width/2,y:box.height/2,scale,
      r:Math.max(5,Math.min(box.width,box.height)/2-32)};
  }
  function arc(c,x,y,r){c.moveTo(x+r,y);c.arc(x,y,r,0,Math.PI*2)}
  function circle(c,x,y,r){c.beginPath();arc(c,x,y,r);c.stroke()}
  function direction(mark){return -2*Math.PI*mark/Wells.ports}
  function bearing(g,mark,r){
    const a=direction(mark);
    return [g.x+r*Math.cos(a),g.y+r*Math.sin(a)];
  }
  function axes(c,g,ticks,mark){
    c.fillStyle=background;c.fillRect(0,0,g.w,g.h);
    c.lineWidth=1;c.strokeStyle='#252c30';
    for(let i=1;i<=4;i++)circle(c,g.x,g.y,g.r*i/4);
    c.font='11px system-ui,sans-serif';c.fillStyle=quiet;c.textAlign='center';c.textBaseline='middle';
    for(let i=0;i<8;i++){
      const p=i*32,[x,y]=bearing(g,p,g.r+16);
      c.fillText(String(p),x,y);
      const [a,b]=bearing(g,p,g.r),[d,e]=bearing(g,p,g.r+6);
      c.beginPath();c.moveTo(a,b);c.lineTo(d,e);c.stroke();
    }
    for(let i=1;i<=4;i++){
      c.textAlign='left';c.fillText(String(ticks*i/4),g.x+4,g.y-g.r*i/4+9);
    }
    const a=direction(mark);
    c.strokeStyle='#8d815f';c.setLineDash([3,5]);
    c.beginPath();c.moveTo(g.x,g.y);c.lineTo(g.x+g.r*Math.cos(a),g.y+g.r*Math.sin(a));c.stroke();
    c.setLineDash([]);
    c.strokeStyle='#62686a';circle(c,g.x,g.y,3);
  }
  function plotted(reply){return metric==='age'?reply.age:(reply.age-reply.work)/2}
  function pastAtShutter(){return earlier?earlier.arrivals.filter(reply=>reply.age<=current.age):[]}
  function plot(g,now,past){
    // Count exact device-pixel collisions before converting to colour.
    // Each reply deposits at its own rounded integer point only.
    const pixels=new Map(),maximum=metric==='age'?Wells.limit:48;
    function deposit(items,kind){
      for(const reply of items){
        if(metric==='travel'&&reply.work===undefined)continue;
        const [x,y]=bearing(g,reply.port,g.r*plotted(reply)/maximum);
        const i=Math.round(x*g.scale),j=Math.round(y*g.scale);
        const key=j*sky.width+i;
        const pixel=pixels.get(key)||{now:0,past:0};
        pixel[kind]++;pixels.set(key,pixel);
      }
    }
    deposit(now,'now');deposit(past,'past');
    ctx.save();ctx.setTransform(1,0,0,1,0,0);
    for(const [key,{now,past}] of pixels){
      ctx.fillStyle=now&&past?'#ffffff':now>1?'#fff3ce':now?gold:past>1?'#c5e4ff':blue;
      ctx.fillRect(key%sky.width,Math.floor(key/sky.width),1,1);
    }
    ctx.restore();
  }
  function drawEcho(){
    const g=fit(sky,ctx);
    if(!g)return;
    const radius=metric==='age'?Wells.limit:48;
    axes(ctx,g,radius,port);
    if(metric==='age'&&current.number&&current.age>0){
      ctx.strokeStyle='#54534c';ctx.setLineDash([2,5]);
      circle(ctx,g.x,g.y,g.r*current.age/Wells.limit);ctx.setLineDash([]);
    }
    plot(g,current.arrivals,earlier&&el('previous').checked?pastAtShutter():[]);
  }
  function drawReplies(){
    // Keep one row per envelope even when the screen merges their dots.
    const atMark=a=>a.port===port;
    const rows=current.arrivals.filter(atMark),past=pastAtShutter().filter(atMark);
    el('mark-count').textContent=rows.length+' '+(rows.length===1?'reply':'replies')+' at mark '+port+
      (earlier?' · Earlier '+past.length:'');
    const list=el('reply-list'),columns=['Pulse','Age','Work','Contacts'];
    if(!rows.length&&!(earlier&&el('previous').checked&&past.length)){
      list.textContent='No replies here yet.';return;
    }
    const table=document.createElement('table'),head=table.createTHead().insertRow();
    for(const title of columns){const th=document.createElement('th');th.scope='col';th.textContent=title;head.append(th)}
    const body=table.createTBody();
    if(!el('previous').checked)past.length=0;
    while(rows.length||past.length){
      const prior=(past.at(-1)?.age??0)>(rows.at(-1)?.age??0);
      const a=prior?past.pop():rows.pop(),row=body.insertRow();
      if(prior)row.className='prior';
      for(const value of [prior?'Earlier':'Now',a.age,a.work??'—',a.work===undefined?'—':(a.age-a.work)/2])
        row.insertCell().textContent=value;
    }
    list.replaceChildren(table);
  }
  function controls(){
    const running=current.number&&current.age<Wells.limit;
    el('pulse-label').textContent=current.number?'Pulse '+current.number+
      (current.receipts?' · receipts on':' · receipts off'):'Ready to send';
    el('clock').textContent='Your clock · '+current.age;
    el('received').textContent=countText(current.arrivals.length);
    el('knock').disabled=!!running;
    el('receipts').disabled=!!running;
    el('knock').textContent=current.number?'Next pulse':'Send pulse';
    el('step').disabled=!running;
    el('run').disabled=!running;
    el('run').textContent=playing?'Pause':current.age===96?'Continue':'Play';
    el('previous-label').hidden=!earlier;
    el('previous-count').hidden=!earlier;
    if(earlier)el('previous-count').textContent='Earlier at age '+current.age+' · '+countText(pastAtShutter().length);
    el('echo-status').textContent=status;
    const travel=document.querySelector('input[name=arrange][value=travel]');
    travel.disabled=!current.receipts;
    if(travel.disabled&&metric==='travel'){
      metric='age';document.querySelector('input[name=arrange][value=age]').checked=true;
    }
    el('scope-scale').textContent=metric==='age'?'Radius · elapsed beats':'Radius · outgoing contacts';
    el('receipt-note').textContent=current.receipts?
      'Contacts = (age − work) / 2.'+
        (earlier&&!earlier.receipts&&metric==='travel'?' Earlier pulse has no receipts.':''):
      'Ask for receipts before sending to count the work done on the way.';
  }
  function paintEcho(){controls();drawEcho();drawReplies()}
  function halt(){clearInterval(timer);timer=0;playing=false}
  function tick(){
    if(!eye.step()){halt();paintEcho();return}
    current=eye.read();
    if(current.age===96){halt();status='Shutter closed at 96 beats. Read the returns, then continue.'}
    else if(current.age===Wells.limit){halt();status='At 192 beats. Send again through the same contacts.'}
    else status='Listening for returning echoes…';
    paintEcho();
  }
  function play(){
    if(playing){halt();status='Paused at '+current.age+' beats.';paintEcho();return}
    if(!current.number||current.age>=Wells.limit)return;
    playing=true;status='Listening for returning echoes…';timer=setInterval(tick,36);paintEcho();
  }
  function knock(){
    if(current.number&&current.age<Wells.limit)return;
    halt();
    if(current.number)earlier=current;
    eye.knock({receipts:el('receipts').checked});
    current=eye.read();
    status='Pulse sent. Listening for returning echoes…';
    play();
  }
  function reset(nextField=field,nextFeedback=feedback){
    const next=Wells.make({field:nextField,feedback:nextFeedback});
    halt();
    field=nextField;feedback=nextFeedback;eye=next;
    current=eye.read();earlier=null;metric='age';
    el('previous').checked=false;
    document.querySelector('input[name=arrange][value=age]').checked=true;
    status=feedback?'Ask for receipts to count the contacts crossed.':'Feedback off. Each new pulse has the same work.';
    paintEcho();
  }
  function dial(value){
    const parsed=Number(value);
    const valid=String(value).trim()!==''&&Number.isInteger(parsed)&&parsed>=0&&parsed<Wells.ports;
    el('mark-error').hidden=valid;
    if(valid)port=parsed;
    else el('mark-error').textContent='Enter a whole compass mark from 0 to 255.';
    el('port').value=port;paintEcho();
  }
  el('knock').onclick=knock;
  el('run').onclick=play;
  el('step').onclick=()=>{halt();tick()};
  el('reset').onclick=()=>reset();
  el('previous').onchange=paintEcho;
  el('port').onchange=e=>dial(e.target.value);
  for(const radio of document.querySelectorAll('input[name=arrange]'))
    radio.onchange=e=>{metric=e.target.value;paintEcho()};
  sky.onclick=e=>{
    const rect=sky.getBoundingClientRect();
    const x=e.clientX-rect.left-rect.width/2,y=e.clientY-rect.top-rect.height/2;
    if(Math.hypot(x,y)<4)return;
    dial((Math.round(-Math.atan2(y,x)*Wells.ports/(2*Math.PI))+Wells.ports)%Wells.ports);
  };
  sky.onkeydown=e=>{
    const delta={ArrowLeft:-1,ArrowRight:1,ArrowUp:-32,ArrowDown:32}[e.key];
    if(delta===undefined)return;
    e.preventDefault();dial((port+delta+Wells.ports)%Wells.ports);
  };

  function drawWalk(){
    const g=fit(walkSky,wc);
    if(!g)return;
    wc.fillStyle=background;wc.fillRect(0,0,g.w,g.h);
    // The chosen compass mark and only the arrivals that the current
    // detector heard at this footfall.
    wc.strokeStyle='#30373a';wc.lineWidth=1;
    circle(wc,g.x,g.y,g.r*.88);
    wc.font='12px system-ui';wc.textAlign='center';wc.textBaseline='middle';wc.fillStyle=quiet;
    for(let i=0;i<8;i++){
      const p=i*32,[x,y]=bearing(g,p,g.r+8);wc.fillText(p,x,y);
    }
    const [edgeX,edgeY]=bearing(g,local.mark,g.r*.88);
    wc.strokeStyle='#8d815f';wc.setLineDash([3,5]);wc.beginPath();wc.moveTo(g.x,g.y);wc.lineTo(edgeX,edgeY);wc.stroke();wc.setLineDash([]);
    const [x,y]=bearing(g,local.mark,g.r*.56);
    const count=local.count,cols=Math.max(1,Math.ceil(Math.sqrt(count)));
    const pitch=Math.min(10,g.r/(cols+1));
    wc.save();wc.setTransform(1,0,0,1,0,0);wc.fillStyle=gold;
    for(let i=0;i<count;i++){
      const row=Math.floor(i/cols),col=i%cols;
      const px=x-(cols-1)*pitch/2+col*pitch,py=y-(Math.ceil(count/cols)-1)*pitch/2+row*pitch;
      wc.fillRect(Math.round(px*g.scale),Math.round(py*g.scale),1,1);
    }
    wc.restore();
    wc.fillStyle=quiet;wc.font='14px system-ui';wc.fillText('Mark '+local.mark,g.x,g.y+14);
    wc.fillStyle=gold;wc.font='normal 36px Georgia,serif';wc.fillText(String(local.count),g.x,g.y-12);
  }
  function paintWalk(){
    el('walk-count').textContent=local.count;
    el('walk-note').textContent='Mark '+local.mark;
    el('walk-before').textContent=walkResult?'Before · '+walkResult.before.count:'';
    el('walk-observation').textContent=walkResult?
      (walkResult.kind==='carry'?'The carried appointment has been read.':
       walkResult.kind==='hand-one'?'The follower read after one footfall.':
       walkResult.kind==='hand-two'?'The follower read after two footfalls.':
       'The follower has handed both receipts forward.'):
      'This mark has been read at your current footfall.';
    const result=el('walk-result');
    if(walkResult?.replies){
      result.textContent='Carry ('+walkResult.replies.carry.count+') · Hand back one ('+walkResult.replies['hand-one'].count+
        ') · Hand back two ('+walkResult.replies['hand-two'].count+').';
    }else result.textContent=walkResult?(walkResult.before.count===local.count?'The report agrees.':'The report changed.'):'';
    drawWalk();
  }
  function stopWalking(){
    clearInterval(walkTimer);walkTimer=0;el('until-change').textContent='Carry until change';
  }
  function appointment(kind){
    stopWalking();walkResult=walking.appoint(kind);local=walkResult.received;paintWalk();
  }
  for(const kind of ['carry','hand-one','hand-two'])el(kind).onclick=()=>appointment(kind);
  el('walk-mark').onchange=e=>{
    stopWalking();
    const mark=Number(e.target.value);
    const valid=e.target.value!==''&&Number.isInteger(mark)&&mark>=0&&mark<256;
    el('walk-mark-error').hidden=valid;
    if(valid)local=walking.dial(mark);
    else el('walk-mark-error').textContent='Enter a whole compass mark from 0 to 255.';
    e.target.value=local.mark;walkResult=null;paintWalk();
  };
  el('walk-reset').onclick=()=>{
    stopWalking();walking=Footfall.make();local=walking.dial(local.mark);walkResult=null;paintWalk();
  };
  el('compare-walk').onclick=()=>{
    stopWalking();walkResult=walking.compare();local=walkResult.received;paintWalk();
  };
  el('until-change').onclick=()=>{
    if(walkTimer){stopWalking();return}
    const count=local.count;
    el('until-change').textContent='Stop walking';
    walkTimer=setInterval(()=>{
      walkResult=walking.appoint('carry');local=walkResult.received;paintWalk();
      if(local.count!==count)stopWalking();
    },75);
  };
  function mode(next){
    halt();stopWalking();active=next;
    el('echo').hidden=next!=='echo';el('walk').hidden=next!=='walk';
    el('echo-tab').setAttribute('aria-pressed',String(next==='echo'));
    el('walk-tab').setAttribute('aria-pressed',String(next==='walk'));
    el('echo-help').hidden=next!=='echo';el('walk-help').hidden=next!=='walk';
    if(next==='echo')paintEcho();else paintWalk();
  }
  el('echo-tab').onclick=()=>mode('echo');
  el('walk-tab').onclick=()=>mode('walk');
  el('about').onclick=()=>{halt();stopWalking();controls();help.showModal()};
  for(const b of document.querySelectorAll('[data-close]'))b.onclick=()=>b.closest('dialog').close();
  function paperFields(){
    const pair=field?field.queue[0]?.pair:[3n,2n];
    el('left').value=pair?String(pair[0]):'';
    el('right').value=pair?String(pair[1]):'';
    el('paper-link').value=hash||'';
    el('feedback').checked=feedback;
    el('paper-out').href=SkyLink.paper(location.href,hash||defaultPaper);
  }
  function saveAddress(){
    const address=new URL(location.href);
    address.search='';address.hash='';
    if(!feedback)address.searchParams.set('feedback','off');
    if(hash){address.searchParams.set('freehand','');address.hash=hash}
    history.replaceState(null,'',address.href);
  }
  el('open-paper').onclick=()=>{
    halt();paintEcho();paperFields();
    el('paper-error').textContent='';
    paperDialog.showModal();
  };
  for(const name of ['left','right'])el(name).oninput=()=>{el('paper-link').value=''};
  el('paper-link').oninput=()=>{el('left').value='';el('right').value=''};
  el('paper-form').onsubmit=e=>{
    e.preventDefault();
    try{
      const link=el('paper-link').value.trim();
      let nextHash;
      if(link)nextHash=SkyLink.fragment(link);
      else{
        const a=el('left').value.trim(),b=el('right').value.trim();
        if(!/^[1-9][0-9]{0,1023}$/.test(a)||!/^[1-9][0-9]{0,1023}$/.test(b)||a===b)
          throw Error('Choose two unequal positive integers, up to 1,024 digits.');
        nextHash=Paper.pack(Paper.write(Paper.blank(),[BigInt(a),BigInt(b)],500));
      }
      const nextField=Paper.unpack(nextHash).field;
      reset(nextField,el('feedback').checked);
      hash=nextHash;saveAddress();paperFields();paperDialog.close();
    }catch(error){el('paper-error').textContent=error.message}
  };
  document.addEventListener('visibilitychange',()=>{
    if(document.hidden){halt();stopWalking();controls()}
  });
  new ResizeObserver(()=>{if(active==='echo'&&current)drawEcho()}).observe(sky);
  new ResizeObserver(()=>{if(active==='walk')drawWalk()}).observe(walkSky);
  function readAddress(){
    const incoming=SkyLink.read(location.href);
    const nextFeedback=new URLSearchParams(location.search).get('feedback')!=='off';
    if(current&&incoming===hash&&nextFeedback===feedback)return;
    try{
      reset(incoming===null?null:Paper.unpack(incoming).field,nextFeedback);
      hash=incoming;paperFields();
    }catch(error){
      if(!current)reset(null,nextFeedback);
      paperFields();el('paper-link').value=incoming||'';
      el('left').value='';el('right').value='';
      el('paper-error').textContent=error.message;
      if(!paperDialog.open)paperDialog.showModal();
    }
  }
  window.addEventListener('hashchange',readAddress);
  window.addEventListener('popstate',readAddress);
  readAddress();
  paintWalk();
})();
