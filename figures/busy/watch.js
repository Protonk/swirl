(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const sides=['left','right'];
  let record=Busy.decode(location.hash);
  let copyTimer=0;

  function pairText(pair){return '('+pair.join(', ')+')'}
  function pairRow(label,pair,changed=-1){
    return '<div class="pair-row"><span class="row-name">'+label+'</span>'+
      pair.map((n,i)=>'<span class="entry'+(i===changed?' changed':'')+'">'+n+'</span>').join('')+'</div>';
  }
  function preview(pair){
    const next=Busy.move(pair);
    return next?pair[0]+' + '+pair[1]+' = '+next.sum+' · write '+next.sum+' on the '+sides[next.side]:
      'Both numbers agree. The slip rests.';
  }
  function showSlip(paper,id,wordsId){
    const {pair,before,operation,words}=paper;
    const headings='<div class="pair-head"><span></span><span>Left</span><span>Right</span></div>';
    let rows=headings;
    if(operation?.kind==='move'){
      rows+=pairRow('Before',before);
      rows+='<p class="calculation">'+before[0]+' + '+before[1]+' = <strong>'+operation.sum+'</strong>'+
        '<span> replaces the '+sides[operation.side]+' number</span></p>';
      rows+=pairRow('Now',pair,operation.side);
    }else if(operation?.kind==='flip'){
      rows+=pairRow('Before',before);
      rows+='<p class="calculation">Turn the paper over. <span>Left and right exchange.</span></p>';
      rows+=pairRow('Now',pair);
    }else{
      rows+=pairRow('Start',pair);
      rows+='<p class="calculation prelude"><strong>Next move</strong><span>'+preview(pair)+'</span></p>';
    }
    el(id).innerHTML=rows;
    el(wordsId).textContent=words.length?'Said '+words.join(', '):'No words yet';
  }
  function receipt(id,value){
    const {you,me,pair,next}=value;
    const result=el(id);
    result.dataset.pair=pair.join(',');
    result.dataset.still=String(!next);
    result.innerHTML=
      '<table class="sums"><thead><tr><th></th><th scope="col">Left</th><th scope="col">Right</th></tr></thead>'+
      '<tbody><tr><th scope="row">Yours</th><td>'+you[0]+'</td><td>'+you[1]+'</td></tr>'+
      '<tr><th scope="row">+ Mine</th><td>'+me[0]+'</td><td>'+me[1]+'</td></tr>'+
      '<tr class="total"><th scope="row">Joined</th><td><span>'+you[0]+' + '+me[0]+' =</span><strong>'+pair[0]+
      '</strong></td><td><span>'+you[1]+' + '+me[1]+' =</span><strong>'+pair[1]+'</strong></td></tr></tbody></table>'+
      '<div class="outcome '+(next?'moves':'rests')+'"><strong>'+ (next?'It can move.':'It rests.')+'</strong>'+
      '<span>'+(next?pair[0]+' + '+pair[1]+' = '+next.sum+' → '+pairText(next.pair):
      pair[0]+' = '+pair[1]+'. There is no smaller number.')+'</span></div>';
  }
  function paint(){
    const state=Busy.snapshot(record),comparison=Busy.compare(state);
    showSlip(state.you,'your-paper','your-words');
    showSlip(state.me,'my-paper','my-words');
    const youFull=state.you.words.length>=Busy.maxMoves,meFull=state.me.words.length>=Busy.maxMoves;
    el('move-you').disabled=youFull;el('move-me').disabled=meFull;
    el('move-you').textContent=youFull?'Three moves made':'Make one move on yours';
    el('move-me').textContent=meFull?'Three moves made':'Make one move on mine';
    el('example').disabled=youFull||meFull;
    el('example').textContent=state.you.words.length||state.me.words.length?'Make one move each':'Show one move each';
    el('undo').disabled=record.at===0;
    el('redo').disabled=record.at===record.actions.length;
    el('rewind').disabled=record.at===0;
    el('history').textContent=record.actions.length?record.at+' of '+record.actions.length+' changes':'Beginning';
    for(const b of document.querySelectorAll('[data-wait]'))b.setAttribute('aria-pressed',String(b.dataset.wait===state.wait));
    const extra=comparison.extra;
    el('extra').textContent=(state.wait==='you'?'Yours':'Mine')+' '+pairText(extra.before)+' → '+pairText(extra.pair)+
      ' · '+extra.before[0]+' + '+extra.before[1]+' = '+extra.sum+'.';
    receipt('join-now',comparison.now);receipt('join-later',comparison.later);
    for(const [id,value] of [['quick-now',comparison.now],['quick-later',comparison.later]]){
      el(id).textContent=pairText(value.pair)+' · '+(value.next?'can move':'rests');
      el(id).className=value.next?'moves':'rests';
    }
    const same=state.you.words.length&&state.you.words.join(',')===state.me.words.join(',');
    el('bridge-note').textContent=same?
      'Both of us have said '+state.you.words.join(', ')+'. Turn my slip over. Those words stay the same, and the join changes.':
      'The word tells you the sum. The paper also tells you which place got it. Turn my slip over and compare the join while my words stay the same.';
    const next=Busy.encode(record);
    if(location.hash!==next)history.replaceState(null,'',next);
  }
  function act(action){record=Busy.append(record,action);paint()}
  el('move-you').onclick=()=>act('y');
  el('move-me').onclick=()=>act('m');
  el('flip').onclick=()=>act('f');
  el('example').onclick=()=>{
    record=Busy.append(record,'y');record=Busy.append(record,'m');paint();
  };
  el('undo').onclick=()=>{record=Busy.jump(record,record.at-1);paint()};
  el('redo').onclick=()=>{record=Busy.jump(record,record.at+1);paint()};
  el('rewind').onclick=()=>{record=Busy.jump(record,0);paint()};
  for(const b of document.querySelectorAll('[data-wait]'))b.onclick=()=>act(b.dataset.wait==='you'?'Y':'M');
  el('copy').onclick=async()=>{
    try{
      const url='https://protonk.github.io/swirl/busy/'+location.search+location.hash;
      await navigator.clipboard.writeText(url);
      el('copy').textContent='Copied';
      clearTimeout(copyTimer);copyTimer=setTimeout(()=>{el('copy').textContent='Copy this paper'},1800);
    }catch{window.prompt('Copy this paper’s address','https://protonk.github.io/swirl/busy/'+location.search+location.hash)}
  };
  window.addEventListener('hashchange',()=>{record=Busy.decode(location.hash);paint()});
  paint();
})();
