(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const canvas=el('sky'),c=canvas.getContext('2d'),help=el('help');
  const N=Pointing.marks,wrap=n=>(n+N)%N;
  const gold='#f8d697',blue='#83b6e6',background='#060708';
  const category={one:'light on one side',both:'light on both sides',dark:'darkness'};
  const brief={one:'One side',both:'Both sides',dark:'Dark'};
  let game,state,mark;
  function start(example=false){
    game=Pointing.make({start:0});
    // A prepared opening, dealt anew with its own opaque aperture.
    mark=example?170:77;
    if(example){
      // Pay for the walk and post. There is no special reply or blade.
      game.step();game.step();
      game.ask(mark,{neighbours:true});
      game.step();game.step();
    }
    document.querySelector('input[name=description][value=shoulders]').checked=true;
    clearPrediction();
    update();
  }
  function clearPrediction(){
    el('manual').open=false;
    for(const input of document.querySelectorAll('input[name=prediction]'))input.checked=false;
  }
  function fit(){
    const box=canvas.getBoundingClientRect();
    if(!box.width||!box.height)return;
    const scale=Math.min(3,devicePixelRatio||1);
    const w=Math.round(box.width*scale),h=Math.round(box.height*scale);
    if(canvas.width!==w||canvas.height!==h){canvas.width=w;canvas.height=h}
    c.setTransform(scale,0,0,scale,0,0);
    return {w:box.width,h:box.height,x:box.width/2,y:box.height/2,scale,
      r:Math.max(4,Math.min(box.width,box.height)/2-27)};
  }
  function point(g,m,r){
    const a=-2*Math.PI*m/N;
    return [g.x+r*Math.cos(a),g.y+r*Math.sin(a)];
  }
  function circle(g,r){
    c.beginPath();c.arc(g.x,g.y,r,0,2*Math.PI);c.stroke();
  }
  function draw(){
    const g=fit();
    if(!g)return;
    c.fillStyle=background;c.fillRect(0,0,g.w,g.h);
    c.strokeStyle='#303637';c.lineWidth=1;circle(g,g.r);circle(g,g.r*.45);
    c.textAlign='center';c.textBaseline='middle';c.font='12px system-ui';
    c.fillStyle='#a6adae';
    for(let i=0;i<8;i++){
      const m=i*N/8,[x,y]=point(g,m,g.r+14);
      c.fillText(m,x,y);
      const [a,b]=point(g,m,g.r-4),[d,e]=point(g,m,g.r+3);
      c.beginPath();c.moveTo(a,b);c.lineTo(d,e);c.stroke();
    }
    const [x,y]=point(g,mark,g.r),[a,b]=point(g,mark,g.r*.35);
    c.strokeStyle='#806c45';c.setLineDash([3,5]);
    c.beginPath();c.moveTo(a,b);c.lineTo(x,y);c.stroke();c.setLineDash([]);
    // Counts are radial stacks rather than ranges. Each counted arrival
    // adds one integer pixel at the centre of its own angular mark.
    const pitch=g.r*.47/Math.max(16,...state.counts);
    const pixels=new Map();
    for(let m=0;m<N;m++){
      for(let i=0;i<state.counts[m];i++){
        const [px,py]=point(g,m,g.r*.46+(i+1)*pitch);
        const key=Math.round(py*g.scale)*canvas.width+Math.round(px*g.scale);
        const pixel=pixels.get(key)||{n:0,chosen:false};
        pixel.n++;pixel.chosen ||=m===mark;
        pixels.set(key,pixel);
      }
    }
    c.save();c.setTransform(1,0,0,1,0,0);
    for(const [key,{n,chosen}] of pixels){
      c.fillStyle=n>1?'#ffffff':chosen?gold:blue;
      c.fillRect(key%canvas.width,Math.floor(key/canvas.width),1,1);
    }
    c.restore();
    const size=Math.max(23,Math.min(54,g.r*.25));
    c.fillStyle='#f3f2e9';c.font='normal '+size+'px Georgia,serif';
    c.fillText(String(state.counts[mark]),g.x,g.y-size*.24);
    c.fillStyle='#a6adae';c.font='12px system-ui';c.fillText('Mark '+mark,g.x,g.y+size*.5+4);
  }
  function select(value){
    if(state.stage!=='ready')return;
    if(Number.isInteger(value)&&value>=0&&value<N)mark=value;
    el('mark').value=mark;paint();
  }
  function nextLit(){
    for(let i=1;i<=N;i++){
      const next=wrap(mark+i);
      if(state.counts[next]){select(next);return}
    }
  }
  function words(question){
    return String(question.count)+(question.neighbours?' · neighbours '+question.neighbours.join(' and '):'');
  }
  function replyWords(reply){
    if(reply.kind==='unique')return 'I found one. Sections '+reply.sections.join(' and ')+'.';
    if(reply.kind==='which')return 'Which one? '+reply.matches+' marks fit your description.';
    return 'None fit your description.';
  }
  function outcome(rules,observed){
    const letter=rules.letter===observed,local=rules.local===observed;
    if(letter&&local)return 'Both rules held.';
    if(!letter&&!local)return 'Both rules missed.';
    return letter?'Only the letter rule held.':'Only the count rule held.';
  }
  function compare(rules,observed){
    const {letter,local,count}=rules;
    function label(id,guess){
      el(id).textContent=brief[guess];
      if(observed){
        const result=document.createElement('small');
        result.textContent=guess===observed?'Held':'Missed';
        el(id).append(result);
      }
    }
    el('rule-title').textContent=observed?'Two guesses made at step '+state.prediction.age:
      'Two guesses for mark '+mark+' on step '+(state.age+1);
    el('from-letter').textContent=state.reply.sections.join(' and ')+
      (letter==='one'?'. One side lit.':'. Both sides lit.');
    el('from-count').textContent=count===0?'No arrivals. Assume it stays dark.':
      count===1?'One arrival. Assume one again.':count+' arrivals. Assume they split.';
    label('letter-guess',letter);
    label('count-guess',local);
  }
  function post(){
    const {stage,question,reply,prediction,check,backQuestion,backReply}=state;
    const ready=stage==='ready',borrowed=stage==='borrowed',checked=stage==='checked';
    el('age').textContent='Step '+state.age;
    el('example').hidden=state.age!==0||!ready;
    el('custody').textContent={dido:'Dido has the aperture',away:'Awaiting a reply',toDido:'Aperture sent back',
      alice:stage==='fitted'?'Aperture fitted':'You have the aperture'}[state.custody];
    el('mark').value=mark;
    el('reading-label').textContent='Now at mark '+mark;
    el('selected-count').textContent=state.counts[mark];
    el('shoulders').textContent=state.counts[wrap(mark-1)]+' · '+state.counts[wrap(mark+1)];
    el('selected-note').textContent=ready?
      (state.age===0&&!state.record.length&&mark===77?'A prepared opening at mark 77. Choose what to send.':
       state.counts[mark]?'Choose what to send about this mark.':'This mark is empty. Choose a lit one or take a step.'):
      'You sent '+words(question)+' at step '+question.age+'.';
    for(const id of ['mark','previous-mark','next-mark','lit-mark'])el(id).disabled=!ready;
    el('describe').hidden=!ready;el('predict').hidden=!borrowed;el('check').hidden=!checked;
    el('rules').hidden=!(borrowed||checked&&check.rules);
    el('ask').disabled=!ready||!state.counts[mark];
    el('return').hidden=!(borrowed||checked);
    el('look-again').hidden=!checked;
    el('step').textContent=borrowed||checked?'Wait one step':'Take one step';
    el('step').classList.toggle('primary',!ready&&!borrowed&&!checked);
    el('fit').disabled=!(borrowed&&document.querySelector('input[name=prediction]:checked'));
    el('post-label').textContent=ready?((backReply||reply?.kind==='which'||reply?.kind==='lost')?'Dido’s last reply':'Your envelope'):stage==='waiting'?'Letter away':
      stage==='returning'?'Aperture away':stage==='waitingBack'?'Waiting for Dido':checked?'Your test at step '+check.age:stage==='fitted'?'Your test':'Dido’s reply';
    const message=el('message'),detail=el('message-detail');
    message.classList.toggle('reply',!!reply&&stage!=='waiting'&&stage!=='returning'&&stage!=='waitingBack');
    if(stage==='waiting'){
      message.textContent='Waiting for Dido.';
      detail.textContent=state.age===question.age?'One step takes your letter to her. One more brings her answer.':'One more step brings her answer.';
    }else if(stage==='returning'){
      message.textContent='The aperture is on its way.';
      detail.textContent=backQuestion?'You sent your finding with the aperture. Three steps bring her new reading.':'Take one step to hand it back to Dido.';
    }else if(stage==='waitingBack'){
      message.textContent='Waiting for her next look.';
      detail.textContent=state.age===backQuestion.age+1?'She can now fit the aperture to the mark she kept in her notebook.':'One more step brings her new reading.';
    }else if(stage==='fitted'){
      message.textContent='Your prediction is set.';
      detail.textContent='You predict '+category[prediction.value]+'. Take one step to try the aperture at mark '+question.mark+'.';
    }else if(borrowed){
      message.textContent='“I counted '+reply.sections.join(' and ')+'.”';
      detail.textContent='Dido found one match. Her aperture splits a mark in two. A zero means that side was dark.';
      compare(Pointing.forecasts(reply.sections,state.counts[mark]));
    }else if(checked&&check.rules){
      message.textContent=brief[check.observed]+(check.observed==='dark'?'.':' lit.');
      detail.textContent='At mark '+mark+' you counted '+check.sections.join(' and ')+'. '+outcome(check.rules,check.observed);
      compare(check.rules,check.observed);
      el('check-result').textContent='';
      el('check-detail').textContent='Send the result back and Dido can try it at her mark.';
    }else if(checked){
      message.textContent=check.observed==='dark'?'The light has gone.':check.exact?'The section counts agree.':
        check.didoAgrees?'Same distinction, different counts.':'The sections differ.';
      detail.textContent='Dido counted '+reply.sections.join(' and ')+'. You counted '+check.sections.join(' and ')+'.';
      el('check-result').textContent=check.agrees?'Your prediction held.':'Your prediction missed.';
      el('check-detail').textContent='You predicted '+category[check.predicted]+'. You found '+category[check.observed]+'.';
    }else if(backReply){
      message.textContent=backReply.agrees?'Dido’s new reading agrees.':'Dido’s new reading differs.';
      detail.textContent='She predicted '+category[backReply.predicted]+' from your finding. She now reports '+backReply.sections.join(' and ')+', '+category[backReply.observed]+'.';
    }else if(reply&&reply.kind!=='unique'){
      message.textContent=reply.kind==='which'?'Which one?':'None fit.';
      detail.textContent=reply.kind==='which'?
        'Dido found '+reply.matches+' marks matching your letter. Try another description now that the sky has moved.':
        'Dido found no mark matching '+words(question)+'. The light or its count may have changed.';
    }else{
      message.textContent='What will you tell her?';
      detail.textContent='Your compass number stays with you. Dido will search her sky using only the counts you send.';
    }
  }
  function notebook(){
    const {record,age}=state;
    const list=el('entries'),items=[];
    let sent=0,received=0,numbers=0,ambiguous=0,lost=0,unused=0,empty=0,loan=false,tested=false;
    for(const event of record){
      let text;
      switch(event.type){
        case 'ask':
          sent++;numbers+=event.question.neighbours?3:1;
          text='Sent '+words(event.question)+' from my mark '+event.question.mark+'.';
          break;
        case 'reply':
          received++;
          if(event.reply.kind==='unique'){loan=true;tested=false}
          if(event.reply.kind==='which')ambiguous++;
          if(event.reply.kind==='lost')lost++;
          text='Dido wrote “'+replyWords(event.reply)+'”';
          break;
        case 'predict':
          if(event.prediction.rules){
            const {letter,local,count}=event.prediction.rules;
            text='The letter rule predicted '+category[letter]+'. The count rule used '+count+' and predicted '+category[local]+'.';
          }else text='I predicted '+category[event.prediction.value]+'.';
          break;
        case 'fit':
          text='Fitted the borrowed aperture for my next step.';
          break;
        case 'check':
          tested=true;
          if(event.check.observed==='dark')empty++;
          text='I counted '+event.check.sections.join(' and ')+'. '+
            (event.check.rules?outcome(event.check.rules,event.check.observed):'My prediction '+(event.check.agrees?'held.':'missed.'))+
            ' We lit '+(event.check.didoAgrees?'the same number of sides.':'different numbers of sides.');
          break;
        case 'return':
          sent++;
          if(loan&&!tested)unused++;
          loan=false;
          text=event.backQuestion?'Sent the aperture and my finding ('+category[event.backQuestion.observed]+'). Asked Dido to look again.':
            tested?'Sent the aperture back.':'Sent the aperture back without a test.';
          break;
        case 'backReply':
          received++;
          text='Dido retested. Sections '+event.backReply.sections.join(' and ')+'. Her prediction '+(event.backReply.agrees?'held':'missed')+'.';
          break;
        case 'ready':
          text='Dido has her aperture again.';
          break;
      }
      if(text)items.push({text,age:event.age,type:event.type});
    }
    el('costs').textContent=age+(age===1?' step':' steps')+' · '+sent+' sent · '+received+' received · '+numbers+' numbers described';
    el('opportunities').textContent=ambiguous+' ambiguous · '+lost+' no match · '+empty+' empty tests · '+unused+' unused loans';
    el('empty-notebook').hidden=items.length>0;
    list.replaceChildren(...items.reverse().map(item=>{
      const li=document.createElement('li'),time=document.createElement('time'),text=document.createElement('span');
      time.textContent='Step '+item.age;text.textContent=item.text;
      if(item.type==='reply'||item.type==='backReply')text.className='didoreply';
      li.append(time,text);return li;
    }));
  }
  function paint(){post();draw();notebook()}
  function update(){
    state=game.read();
    if(state.question&&state.stage!=='ready')mark=state.question.mark;
    paint();
  }
  el('mark').onchange=e=>select(Number(e.target.value));
  el('previous-mark').onclick=()=>select(wrap(mark-1));
  el('next-mark').onclick=()=>select(wrap(mark+1));
  el('lit-mark').onclick=nextLit;
  canvas.onclick=e=>{
    const box=canvas.getBoundingClientRect(),x=e.clientX-box.left-box.width/2,y=e.clientY-box.top-box.height/2;
    if(Math.hypot(x,y)>5)select(wrap(Math.round(-Math.atan2(y,x)*N/(2*Math.PI))));
  };
  canvas.onkeydown=e=>{
    if(e.key==='ArrowLeft'||e.key==='ArrowRight'||e.key==='ArrowUp'||e.key==='ArrowDown'){
      e.preventDefault();select(wrap(mark+(['ArrowLeft','ArrowDown'].includes(e.key)?-1:1)));
    }
  };
  el('ask').onclick=()=>{
    const neighbours=document.querySelector('input[name=description]:checked').value==='shoulders';
    if(game.ask(mark,{neighbours})){clearPrediction();update();el('step').focus({preventScroll:true})}
  };
  function showPost(){
    const panel=el('letter');
    if(panel.getBoundingClientRect().top<0||panel.getBoundingClientRect().bottom>innerHeight)
      panel.scrollIntoView({block:'start'});
  }
  el('step').onclick=()=>{
    game.step();update();
    if(state.stage==='borrowed'||state.stage==='checked')showPost();
  };
  el('test-rules').onclick=()=>{
    if(game.predictWithRules()&&game.fit()){
      game.step();update();showPost();
    }
  };
  for(const input of document.querySelectorAll('input[name=prediction]'))input.onchange=post;
  el('fit').onclick=()=>{
    const choice=document.querySelector('input[name=prediction]:checked');
    if(choice&&game.predict(choice.value)&&game.fit()){update();el('step').focus({preventScroll:true})}
  };
  el('return').onclick=()=>{if(game.returnSplitter()){update();el('step').focus({preventScroll:true})}};
  el('look-again').onclick=()=>{if(game.returnSplitter({question:true})){update();el('step').focus({preventScroll:true})}};
  el('example').onclick=e=>{
    if(e.ctrlKey||e.metaKey||e.altKey||e.shiftKey)return;
    e.preventDefault();
    history.replaceState(null,'','#letter');
    start(true);showPost();
  };
  el('reset').onclick=()=>{
    if(location.hash==='#letter')history.replaceState(null,'',location.href.split('#')[0]);
    start();
  };
  el('about').onclick=()=>help.showModal();
  help.querySelector('.close').onclick=()=>help.close();
  new ResizeObserver(draw).observe(canvas);
  start(location.hash==='#letter');
})();
