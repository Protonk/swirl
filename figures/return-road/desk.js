/* The fitter owns the road. The hand can only move and join. */
'use strict';
(() => {
  const el = id => document.getElementById(id);
  const rings = Roads.nineRings();
  const route = Corners.opposite(rings,0,1);
  const coin = () => Math.random() < .5;
  function deal(matched) {
    const home = coin() ? [3,5] : [5,3];
    const away = matched || coin() ? home.slice() : home.slice().reverse();
    const via = coin() ? null : 1;
    const ear = ReturnListener.start(home,away,p => Corners.carry(rings,route,p,via));
    return {ear,matched,stage:0,words:[],outcome:null};
  }
  const hands = new Map();
  let hand;
  function choose(matched, fresh=false) {
    if (fresh || !hands.has(matched)) hands.set(matched,deal(matched));
    hand = hands.get(matched);
    el('matched').setAttribute('aria-pressed',String(matched));
    el('loose').setAttribute('aria-pressed',String(!matched));
    el('terms').textContent = matched
      ? 'Two covered slips start with 3 and 5 in the same order. Keep one. Send the other.'
      : 'Both slips still have 3 and 5. The dealer may have turned one over before you began.';
    paint();
  }
  const calls = ['Move & send','Join the slips','Hear a word','Hear one more'];
  function step() {
    if (hand.stage === 1) hand.ear.join();
    else hand.words.push(hand.ear.move());
    hand.stage++;
  }
  function decide(guess) {
    const crossed = ReturnListener.read(hand.words,hand.matched);
    const answer = crossed === null ? 'both' : crossed ? 'one' : 'four';
    hand.outcome = {guess,answer};
  }
  function paint() {
    const {stage,words,outcome,matched}=hand;
    for(let i=0;i<3;i++) {
      el('w'+i).textContent=words[i] ?? '—';
      el('w'+i).classList.toggle('wait',words[i]===undefined);
      if (i>0) el('g'+(i-1)).textContent=i<words.length ? '+'+(words[i]-words[i-1]) : '';
    }
    const decision=stage===4 && !outcome;
    el('actions').hidden=decision;
    el('choices').hidden=!decision;
    el('verdict').hidden=!outcome;
    el('verdict').textContent='';
    el('act').textContent=calls[stage] ?? (matched ? 'Lift the promise' : 'Try matched slips');
    el('auto').textContent=outcome ? 'Fresh deal' : 'Let Alice play';
    const prompts=[
      'Move the travelling slip once. You hear its sum before it leaves.',
      'You heard '+words[0]+'. The slip has come back under cover. Join it to the one you kept.',
      'The join was quiet. Move the joined slip to hear its first call.',
      'You heard '+words.join(' and ')+'. Both kinds of turn still fit. Move once more.',
      'You heard '+words.join(', ')+'. Which turn can you vouch for?'
    ];
    el('prompt').textContent=prompts[stage];
    if (outcome) {
      const {answer,guess}=outcome;
      const verdict={one:'One turn.',four:'Four little turns.',both:'Either turn fits.'}[answer];
      el('verdict').textContent=guess===undefined ? 'Alice says “'+verdict+'”' :
        guess===answer ? 'Yes. '+verdict : 'Look again. '+verdict;
      el('prompt').textContent=matched ?
        (answer==='one' ? 'Both gaps are 13. The entries came back exchanged. Only the single turn does that on this trip.'
          : 'The jumps were 13 and 11. The entries kept their places. The far junction took four little turns.')
        : 'You heard '+words.join(', ')+'. Turn the travelling slip over at the start and change the turn. Even the joined slip will be identical.';
    }
  }
  function advance(auto) {
    if (hand.outcome) choose(auto ? hand.matched : !hand.matched, auto);
    else {
      do { step(); } while (auto && hand.stage<4);
      if (auto) decide();
      paint();
    }
    if (el('actions').hidden) el('choices').querySelector('button').focus({preventScroll:true});
  }
  el('fresh').onclick=()=>choose(hand.matched,true);
  el('matched').onclick=()=>choose(true);
  el('loose').onclick=()=>choose(false);
  el('act').onclick=()=>advance(false);
  el('auto').onclick=()=>advance(true);
  el('choices').onclick=event=>{
    const button=event.target.closest('button');
    if (!button) return;
    decide(button.dataset.choice);
    paint();
    el('act').focus({preventScroll:true});
  };
  el('help').onclick=()=>el('rules').showModal();
  choose(true);

  // Independent local model. Every placement is made by the corner machine.
  const ring=rings[1], path=Corners.arc(ring,0,4,1);
  const wheel=el('wheel');
  const gold='#ffb267',mint='#a1ecda',pale='#b0d5c6',dark='#113b3b';
  const polar=(deg,r)=>[Math.sin(deg*Math.PI/180)*r,-Math.cos(deg*Math.PI/180)*r];
  const point=(deg,r)=>polar(deg,r).map(x=>x.toFixed(2)).join(' ');
  function svg(name,attrs,content='') {
    const node=document.createElementNS('http://www.w3.org/2000/svg',name);
    for(const [k,v] of Object.entries(attrs))node.setAttribute(k,v);
    node.textContent=content;
    wheel.append(node);
  }
  const line=(a,b,col,width=1)=>svg('path',{d:'M'+a+' L'+b,fill:'none',stroke:col,'stroke-width':width});
  function textAt(x,y,word,mode='label') { svg('text',{x,y,class:mode},word); }
  let pos=0,markers=['circle','square'],large=false;
  function renderJunction() {
    wheel.replaceChildren();
    const angle=pos*45;
    for (let i=0;i<8;i++){
      const t=i*45;
      svg('path',{d:'M0 0 L'+point(t,124)+' L'+point(t+45,124)+' Z',fill:i%2?'#214f4b':'#194846',stroke:'#53847b','stroke-width':.8});
      line(point(t,52),point(t,128),'#7ca39a',1.1);
    }
    for (const r of [42,50,94,135]) svg('circle',{r,fill:r===42?dark:'none',stroke:'#58887e','stroke-width':.85});
    for (let t=0;t<360;t+=3) {
      if(t%45===0)continue;
      line(point(t,139),point(t,t%15===0?146:142),t%15===0?'#8faea4':'#47766d');
    }
    for (let i=0;i<8;i++){
      const t=i*45;
      svg('circle',{cx:0,cy:-124,r:4,fill:t===angle?gold:dark,stroke:pale,transform:'rotate('+t+')'});
      if(i>0&&i<4) {
        const [x,y]=polar(t,155);
        textAt(x,y+4,String(i),'count');
      }
    }
    line('-98 -140','-34 -140','#90b7aa');
    textAt(-133,-136,'START');
    line('34 140','98 140','#90b7aa');
    textAt(125,144,'EXIT');
    if(pos) {
      for(const dir of large?[-1,1]:[1]){
        const end=dir*angle;
        svg('path',{d:'M'+point(dir*8,108)+' A108 108 0 0 '+(dir>0?1:0)+' '+point(end-dir*8,108),stroke:dir>0?mint:gold,'stroke-width':2.1,fill:'none','stroke-dasharray':large?'none':'4 4'});
      }
    }
    textAt(0,-3,pos===4?'Across':pos===0?'Start':String(pos)+' of 4','big');
    textAt(0,16,pos===4?(large?'ONE TURN':'FOUR TURNS'):'8 ROADS');
    markers.forEach((name,i)=>{
      const [cx,cy]=polar(angle+(i===0?-10:10),107);
      const attrs={stroke:dark,'stroke-width':2.3};
      if(name==='circle')svg('circle',{...attrs,cx,cy,r:11,fill:gold});
      else svg('rect',{...attrs,x:cx-10,y:cy-10,width:20,height:20,rx:3,transform:'rotate('+angle+' '+cx+' '+cy+')',fill:mint});
    });
    const caption=pos===0?'Try two ways to the opposite exit. Watch the circle and square.':
      pos<4?'Little turn '+pos+' of 4. The markers change places at each turn.':
      (large?'One turn. The circle finishes on the left.':'Four turns. The circle finishes on the right.')+' Try the other way.';
    el('observation').textContent=caption;
    wheel.setAttribute('aria-label','Eight roads. '+caption);
    el('step').textContent=pos>0&&pos<4?'Take turn '+(pos+1):'Take a little turn';
  }
  function reset() { pos=0; large=false; markers=['circle','square']; }
  el('rewind').onclick=()=>{reset();renderJunction();};
  el('direct').onclick=()=>{
    reset();
    markers=Corners.turn(ring,path[0],path[4],markers);
    large=true;pos=4;renderJunction();
  };
  el('step').onclick=()=>{
    if(pos===4)reset();
    markers=Corners.turn(ring,path[pos],path[pos+1],markers);
    pos++;renderJunction();
  };
  renderJunction();

  // Two supplied itineraries. Both use direct turns and separate material.
  function letter(next) {
    const s=coin()?[3,5]:[5,3];
    const ear=ReturnListener.start(s,s.slice(),p=>Corners.carry(rings,[0,1,next,0],p));
    const calls=[ear.move()];
    ear.join(); calls.push(ear.move(),ear.move());
    return {calls,exchanged:ReturnListener.read(calls,true)};
  }
  const message=el('postscript').textContent;
  let first;
  function post(id,trip) {
    el(id+'-tape').textContent=trip.calls.join(' · ');
    el(id).disabled=true;
    el(id).textContent=trip.exchanged?'Exchanged':'Kept';
  }
  el('first').onclick=()=>{
    first=letter(5); post('first',first);
    el('second').disabled=false;
    el('postscript').textContent=first.exchanged?'The gaps agree. Every proposal that still fits now requires a second exchange.':'No exchange. That promise is silent.';
    el('second').focus({preventScroll:true});
  };
  el('second').onclick=()=>{
    const second=letter(7); post('second',second);
    el('postscript').textContent=first.exchanged&&!second.exchanged?
      'The second slip kept its places. Together the two receipts rule out all six proposals for how the roads carry entries.':
      'These receipts leave the promise standing.';
    el('again').hidden=false;
    el('again').focus({preventScroll:true});
  };
  el('again').onclick=()=>{
    first=null;
    for(const id of ['first','second']){
      el(id+'-tape').textContent='—';el(id).textContent='Send '+id;
      el(id).disabled=id==='second';
    }
    el('again').hidden=true;el('postscript').textContent=message;
    el('first').focus({preventScroll:true});
  };
})();
