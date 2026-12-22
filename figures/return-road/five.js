'use strict';
(()=>{
  const el=id=>document.getElementById(id);
  // The geometry is a fixed illustration. It receives no hand or words.
  const points=Array.from({length:369},(_,i)=>[24+i,126-100/(1+(i/100)**2)]);
  el('locus').setAttribute('d','M'+points.join('L'));
  const tiles=el('five').querySelectorAll('b');
  function covered(){
    const a=1+Math.floor(8*Math.random()),b=1+Math.floor(7*Math.random());
    return [a,b>=a?b+1:b];
  }
  let pair,words,call;
  function begin(fresh=false){
    if(fresh)pair=[covered(),covered()];
    call=Agnesi.start(...pair);
    words=[];
    show();
  }
  function show(){
    const n=words.length,done=n===5;
    const chosen=n<2?'':Agnesi.extra(words[0],words[1])===0?'A':'B';
    el('which').textContent=chosen?chosen+' again':'Again';
    tiles.forEach((tile,i)=>tile.textContent=words[i]??'—');
    const action=['Move A','Move B','Move '+chosen+' again','Join & move','Move again'];
    el('a-step').textContent=action[n]??'Turn one over';
    el('a-play').textContent=done?'Turn both over':'Let Alice play';
    const result=el('a-result'),info=el('a-info');
    if(!done){
      result.textContent='Two covered slips.';
      info.textContent=[
        'Start with one move on each. Alice can hear the sum written by a move.',
        'Keep that call. Move the other slip once.',
        (words[0]===words[1]?'A tie. Choose A.':'The larger call came from '+chosen+'.')+' Give it one more move so the join cannot fall silent.',
        'Join the slips, then listen twice. The join spends both originals.',
        'One word after the join. Alice still needs one more.'
      ][n];
    }else{
      const same=Agnesi.aligned(words);
      const [s,t,r,u,v]=words,other=words[1-Agnesi.extra(s,t)];
      result.textContent=same?'Same side at the join.':'Opposite sides at the join.';
      info.textContent='The last calls before joining add to '+r+' + '+other+' = '+(r+other)+
        '. The jump afterwards is '+v+' − '+u+' = '+(v-u)+'. '+
        (same?'The two larger entries met.':'Each larger entry met a smaller one.');
    }
    el('paid').hidden=!done;
  }
  function act(automatic){
    if(words.length===5){
      pair[0].reverse();
      if(automatic)pair[1].reverse();
      begin();
      automatic=true;
    }
    do{words.push(call());}while(automatic&&words.length<5);
    show();
  }
  el('a-new').onclick=()=>begin(true);
  el('a-step').onclick=()=>act(false);
  el('a-play').onclick=()=>act(true);
  begin(true);
})();
