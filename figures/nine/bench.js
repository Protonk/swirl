// A bounded, local replay of the same two operations as the prepared deals.
const NineBench=(Nine=>{
  'use strict';
  const limit=24;
  function replay(tape=''){
    if(typeof tape!=='string'||tape.length>4*limit+1||
      !/^(?:s(?:\.|$))?(?:(?:m[0-3]|j[0-3][0-3]|h[0-3]|l)(?:\.|$))*$/.test(tape)||
      tape.endsWith('.'))
      throw new RangeError('This bench has an unreadable tape.');
    const tokens=tape?tape.split('.'):[];
    const spare=tokens[0]==='s';
    const actions=spare?tokens.slice(1):tokens;
    if(actions.length>limit)throw new RangeError('The bench holds at most 24 actions.');
    let hand=Nine.stock.map(s=>s.slice()),covered=null;
    if(spare)hand.push([1,1]);
    const words=[],operations=[];
    for(const action of actions){
      const kind=action[0],a=Number(action[1]),b=Number(action[2]);
      if(kind==='l'){
        if(!covered)throw new RangeError('Hand over a slip before listening.');
        const result=Nine.play([covered],[0]);
        covered=result.hand[0];
        words.push(result.word);
      }else{
        if(covered)throw new RangeError('The receiver can only make a fresh move.');
        if(kind==='h'){
          if(a>=hand.length)throw new RangeError('Choose a slip in hand.');
          covered=hand[a];
          hand=hand.filter((_,i)=>i!==a);
        }else{
          const picks=kind==='m'?[a]:[a,b];
          const result=Nine.play(hand,picks);
          operations.push({kind,inputs:picks.map(i=>hand[i]),output:result.hand[result.hand.length-1],word:result.word});
          hand=result.hand;
        }
      }
    }
    return {spare,actions,hand,covered,words,operations};
  }

  function show(tape='',onChange){
    const section=document.getElementById('bench');
    section.hidden=false;
    section.replaceChildren();
    function element(tag,text,cls){
      const n=document.createElement(tag);
      if(text!==undefined)n.textContent=text;
      if(cls)n.className=cls;
      return n;
    }
    function button(text,fn,cls='plain'){
      const n=element('button',text,cls);
      n.type='button';n.onclick=fn;
      return n;
    }
    const change=next=>onChange(next);
    let state;
    try{state=replay(tape)}catch(error){
      section.append(element('h2','Work with slips'),element('p',error.message),
        button('Start fresh',()=>change(''),'primary'));
      return;
    }
    const maker=!state.covered;
    const full=state.actions.length>=limit;
    section.append(element('p',maker?'Maker':'Receiver','kicker'));
    section.append(element('h2',maker?'Work with slips':'A closed hand'));
    const message=element('p','');
    message.setAttribute('role','status');
    function action(token){
      if(full){message.textContent='The bench holds 24 actions. Undo or start fresh.';return}
      const next=tape?tape+'.'+token:token;
      try{replay(next)}catch(error){
        message.textContent=token==='l'&&error.message.startsWith('Equal entries')?
          'No word to record. The attempted move leaves the paper as it was.':error.message;
        return
      }
      change(next);
    }
    if(maker){
      section.append(element('p','Choose one slip to move or two separate slips to join. Hand one slip over when ready.'));
      const pieces=element('div',undefined,'pieces'),selected=[];
      const move=button('Move',()=>action('m'+selected[0]),'primary');
      const join=button('Join',()=>action('j'+selected.join('')),'primary');
      const handoff=button('Hand over',()=>action('h'+selected[0]));
      function selection(){
        move.disabled=full||selected.length!==1;
        join.disabled=full||selected.length!==2;
        handoff.disabled=full||selected.length!==1;
        pieces.querySelectorAll('button').forEach((n,i)=>n.setAttribute('aria-pressed',selected.includes(i)));
      }
      state.hand.forEach((slip,i)=>{
        const pick=button(undefined,()=>{
          const at=selected.indexOf(i);
          if(at>=0)selected.splice(at,1);
          else if(selected.length<2)selected.push(i);
          else {message.textContent='Choose at most two separate slips.';return}
          message.textContent='';selection();
        });
        pick.innerHTML=NineUI.slip(slip);
        pick.setAttribute('aria-label','Slip '+(i+1)+', '+slip[0]+' and '+slip[1]);
        pieces.append(pick);
      });
      selection();
      section.append(pieces,move,join,handoff);
      if(state.operations.length){
        const record=element('div');
        record.append(element('p','Maker’s last actions','kicker'));
        for(const op of state.operations.slice(-4)){
          const spell=s=>'('+s.join(', ')+')';
          record.append(element('p',(op.kind==='m'?'Move ':'Join ')+op.inputs.map(spell).join(' + ')+
            ' → '+spell(op.output)+(op.word===null?'':'. Said '+op.word+'.')));
        }
        section.append(record);
      }
    }else{
      section.append(element('p','The slip is covered. Make a fresh move to hear its word. Undo and shared links can recover the preparation.'));
      const heard=element('p',state.words.length?state.words.join(' · '):'No word yet','heard');
      const listen=button('Make a fresh move',()=>action('l'),'primary');
      listen.disabled=full;
      section.append(heard,listen);
    }
    if(full)message.textContent='The bench holds 24 actions. Undo or start fresh.';
    section.append(message);
    const controls=element('div');
    const undo=button('Undo last action',()=>{
      const earlier=state.actions.slice(0,-1);
      change([...(state.spare?['s']:[]),...earlier].join('.'));
    });
    undo.disabled=!state.actions.length;
    controls.append(undo,button('Fresh trio',()=>change('')),button('Fresh trio + spare (1,1)',()=>change('s')));
    section.append(controls);
  }
  return {show,replay};
})(typeof module==='undefined'?Nine:require('./paper.js'));
if(typeof module!=='undefined')module.exports=NineBench;
