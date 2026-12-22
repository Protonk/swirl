// The desk compares fresh preparations for the investigator. Each listener
// makes moves on one delivered slip. The covered game is separate.
const NineUI=(()=>{
  'use strict';
  const el=id=>document.getElementById(id);
  const [a,b,c]=Nine.stock;
  const slip=([x,y])=>'<span class="slip"><b>'+x+'</b><span>'+y+'</span></span>';
  const join=(x,y,s)=>({what:'Join',left:[x,y],right:s,word:null});
  const move=(x,s,w)=>({what:'Move',left:[x],right:s,word:w});
  const primary=(hash,label)=>'<a class="primary" href="#'+hash+'">'+label+'</a>';
  const next=(hash,label)=>'<a class="forward" href="#'+hash+'">'+label+' <span aria-hidden="true">→</span></a>';
  function pick(current,choices){
    return '<div class="options">'+choices.map(([key,name])=>
      '<a href="#'+key+'"'+(current===key?' aria-current="true"':'')+'>'+name+'</a>').join('')+'</div>';
  }
  function trio(left,stepped,other=a){
    const first=left?[0,1]:[1,2], last=left?c:other;
    const r=Nine.trio(first,stepped,[other,b,c]);
    const rows=[join(left?other:b,left?b:c,r.intermediate)];
    if(stepped)rows.push(move(r.intermediate,r.afterFirst,r.interimWord));
    rows.push(join(r.afterFirst,last,r.final));
    return {title:left?'Join 5 and 4 first':'Join the two 4s first',rows,final:r.final};
  }
  function early(){
    // Move two originals, then put the moved B together with C.
    const one=Nine.play([a,b,c],[0]),two=Nine.play(one.hand,[0]);
    const pair=Nine.play(two.hand,[0,2]),finish=Nine.play(pair.hand,[0,1]);
    const x=one.hand[2],y=two.hand[2],z=pair.hand[1];
    return {title:'Move two slips first',rows:[
      move(a,x,one.word),move(b,y,two.word),join(y,c,z),join(x,z,finish.hand[0])
    ],final:finish.hand[0]};
  }
  function withSpare(start,joinFirst){
    const s=Nine.spare(start,joinFirst), p=[1,1];
    const rows=joinFirst?
      [join(start,p,s.intermediate),move(s.intermediate,s.final,s.interimWord)]:
      [move(start,s.intermediate,s.interimWord),join(s.intermediate,p,s.final)];
    return {title:joinFirst?'Join before moving':'Move before joining',rows,final:s.final};
  }
  function sheet(data,i,count){
    const rows=data.rows.map(({what,left,right,word})=>
      '<div class="line"><span class="verb">'+what+'</span>'+
      '<div class="inputs">'+left.map(slip).join('<span class="op">+</span>')+
      (word!==null?'<span class="said">said '+word+'</span>':'')+'</div>'+
      '<span class="arr" aria-label="gives">→</span>'+slip(right)+'</div>').join('');
    const words=Nine.listen(data.final,count);
    return '<article class="sheet"><div class="writing">'+
      '<h2><i aria-hidden="true">'+(i?'B':'A')+'</i>'+data.title+'</h2>'+
      '<div class="rows">'+rows+'</div></div>'+
      '<div class="receipt"><span>Listener<span class="cost">'+(count===1?'One fresh move':'Two fresh moves')+
      '</span></span><output aria-label="Listener’s words">'+words.join('<small>then</small>')+'</output></div></article>';
  }
  function compare(prompt,actions,deals,result,onward,count=1){
    el('prompt').innerHTML=prompt;
    el('action').innerHTML=actions;
    el('desks').innerHTML=deals.map((d,i)=>sheet(d,i,count)).join('');
    el('result').innerHTML=result;
    el('next').innerHTML=onward;
  }
  function joins(mode){
    const paid=mode==='move';
    compare(paid?'A move replaces the smaller entry with the sum and says it. <strong>Both pairs say 14.</strong> Now join the last slip.':
      'Follow the red entries. Join left to left, right to right. <strong>A join is silent.</strong>',
      paid?primary('join','Take the move away'):primary('join/move','Give each pair one move'),
      [trio(true,paid),trio(false,paid)],
      paid?'<strong>30 or 29.</strong> Take away the original 21 and you get 9 or 8. We kept the thirteen and changed the other entry. We owe somebody an eight.':
      '<strong>Both hear 21.</strong> One paper had a nine, the other an eight. Both deliver (13, 8). A listener replaces the smaller entry with the sum and says it.',
      paid?next('rival','Can 30 fool us?'):next('join/move','Try one move'));
  }
  function rivals(mode){
    const timing=mode==='early';
    compare(timing?'Return to the original three slips. Let B move two of them <strong>before</strong> they meet.':
      'On B, change the last slip from (5, 2) to <strong>(5, 3)</strong>. Can the listener tell?',
      pick(timing?'rival/early':'rival',[['rival','Change one entry'],['rival/early','Change the timing']]),
      [trio(true,true),timing?early():trio(false,true,[5,3])],
      timing?'<strong>Same 30, no nine anywhere on B.</strong> The listener missed both sevens. Knowing the starting slips alone won’t do.':
      '<strong>Both hear 30.</strong> Both makers even said 14. With a different last slip, the earlier eight leaves exactly the same paper as the nine.',
      timing?next('spare/same','Can anyone say nine?'):next('rival/early','Keep the same slips'));
  }
  function spare(mode){
    const key=['same','twice','broken'].includes(mode)?'spare/'+mode:'spare';
    const same=mode==='same', two=['twice','broken'].includes(mode), broken=mode==='broken';
    const opening=broken?[5,2]:b,other=same?b:broken?[5,3]:a;
    const message=broken?'Break the promise. On B, start with eight in place of seven.':
      same?'Give each hand just (4, 3) and <strong>one quiet spare</strong>, (1, 1). Try the two orders.':
      'The traveller totals seven. The listener knows that much. Add one quiet spare, <strong>(1, 1)</strong>.';
    compare(message,
      pick(key,[['spare/same','Same start'],['spare','One word'],['spare/twice','Two words'],['spare/broken','Break the promise']]),
      [withSpare(opening,true),withSpare(other,false)],
      broken?'<strong>15 and 24, twice.</strong> On B the maker wrote eight. The spare turned it into nine in silence. Both listeners received (6, 9).':
      same?'<strong>There’s our 5 + 8.</strong> On B the listener says thirteen. Nobody said nine. On A the maker really did say nine.':
      two?'<strong>23 − 14 = 9. &nbsp; 22 − 14 = 8.</strong> The difference is the entry your first move kept. On the promised sevens, it tells you who said nine.':
      '<strong>Both hear 14.</strong> Only A’s maker said nine. Let each listener move the very same slip once more.',
      broken?next('hand/s','Try your own order'):same?next('spare','Change a traveller'):two?next('spare/broken','Try an eight'):next('spare/twice','Hear another word'),two?2:1);
  }
  function render(){
    const [key,...args]=location.hash.slice(1).split('/');
    const tab=['join','rival','spare','hand'].includes(key)?key:'join';
    for(const item of document.querySelectorAll('nav a')){
      if(item.hash.split('/')[0]==='#'+tab)item.setAttribute('aria-current','page');
      else item.removeAttribute('aria-current');
    }
    el('game').hidden=tab==='hand';
    el('bench').hidden=tab!=='hand';
    el('gap').hidden=tab==='hand'||tab==='spare';
    if(key==='listen')NineEar.open();
    else if(el('ear').open)el('ear').close();
    if(tab==='hand'){
      NineBench.show(args.join('/'),tape=>{
        const hash='#hand'+(tape?'/'+tape:'');
        history.replaceState(null,'',hash);
        render();
        const focus=el('bench').querySelector('.pieces button,button.primary:not(:disabled)');
        if(focus)focus.focus({preventScroll:true});
      });
    }else{
      ({join:joins,rival:rivals,spare})[tab](args[0]);
    }
  }
  function start(){
    let timer;
    el('copy').onclick=async()=>{
      try{
        await navigator.clipboard.writeText(location.href);
        el('copy').querySelector('span').textContent='Copied';
        clearTimeout(timer);
        timer=setTimeout(()=>el('copy').querySelector('span').textContent='Copy link',1700);
      }catch{
        el('link').value=location.href;
        el('address').showModal();
        el('link').select();
      }
    };
    el('guide').onclick=()=>el('rules').showModal();
    el('blind').onclick=()=>NineEar.open();
    el('ear').onclose=()=>{
      if(location.hash==='#listen')history.replaceState(null,'','#join');
    };
    addEventListener('hashchange',()=>{
      const clickedNext=el('next').contains(document.activeElement);
      render();
      if(clickedNext)document.querySelector('nav').scrollIntoView({block:'nearest'});
    });
    render();
  }
  return {slip,start};
})();
NineUI.start();
