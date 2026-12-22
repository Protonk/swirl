'use strict';
(() => {
  const el=id=>document.getElementById(id);
  const policies=[[1,2,2],[1,1,2],[1,1,1]];
  const controls=document.querySelectorAll('[data-stock]');
  // Only the experiment wires the ring and sets a common trial limit.
  // The ear receives neither the size nor the number of events.
  let size,policy=0,next,ear,remaining,answer,history;
  function reset(fresh) {
    if(fresh)size=Math.random()<.5?10:11;
    next=Hoop.make(size,policies[policy]);
    ear=Hoop.ear(policy===1);
    remaining=30;answer=null;history=[];
    controls.forEach((b,i)=>b.setAttribute('aria-pressed',String(i===policy)));
    paint();
  }
  function listen() {
    if(answer!==null||remaining===0)return;
    const sound=next()%2;
    answer=ear(sound);
    history=history.slice(-2).concat(sound);
    remaining--;
  }
  function paint() {
    const tape=el('heard');
    tape.replaceChildren();
    for(let i=0;i<3;i++){
      const n=history[i],word=n===undefined?'—':n?'Odd':'Even';
      const tile=document.createElement('div'),lamp=document.createElement('b');
      if(n!==undefined)lamp.className=n?'odd':'even';
      tile.append(lamp,word);tape.append(tile);
    }
    const done=answer!==null||remaining===0;
    el('one-call').disabled=done;
    el('run').textContent=done?'Back to start':'Let Alice listen';
    const headline=el('ring-result'),note=el('ring-info');
    if(answer!==null){
      headline.textContent='Alice calls '+(answer===10?'ten.':'eleven.');
      const signal=history[0]?'Odd, even, odd.':'Three evens.';
      note.textContent=signal+' Try the '+(policy===0?'third':'second')+' visit instead. The same ring will give the other signal. Can Alice still tell its length?';
    }else if(!remaining) {
      headline.textContent='No decision.';
      note.textContent='The trial stops after 30 sounds. Every place kept giving the same slip. Both rings can give this whole record.';
    }else{
      headline.textContent=history.length?'Alice waits.':'No lap bell.';
      note.textContent=history.length?'The latest sound was '+(history.at(-1)?'odd':'even')+'. She waits for odd, even, odd or three evens in a row.':'Alice knows the stack order. She can keep track of up to two consecutive even sounds. She gets no count of visits.';
    }
  }
  controls.forEach((button,i)=>button.onclick=()=>{if(policy!==i){policy=i;reset(false);}});
  el('new-ring').onclick=()=>reset(true);
  el('one-call').onclick=()=>{listen();paint();};
  el('run').onclick=()=>{
    if(answer!==null||remaining===0){reset(false);return;}
    while(!answer&&remaining)listen();
    paint();
  };
  // A separate demonstration. The listener still gets only one bit at a time.
  el('visitor').onclick=()=>{
    const used=Hoop.make(11,policies[0],true), listenUsed=Hoop.ear();
    let called=null;
    for(let i=0;i<30&&called===null;i++)called=listenUsed(used()%2);
    el('mistake').textContent=called===10
      ?'Alice calls ten. She meets ten fresh places, then a place someone has used. Even the full numbers agree with a fresh ring of ten for all 30 calls.'
      :'Alice did not call ten.';
  };
  reset(true);
})();
