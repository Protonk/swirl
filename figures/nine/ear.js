// One local ear. The dealer's route stays in this closure until revealed.
const NineEar=(Nine=>{
  'use strict';
  function possibilities(words){
    const orders=new Set();
    for(let left=1;left<7;left++)for(const joinFirst of [false,true]){
      let slip=Nine.spare([left,7-left],joinFirst).final;
      let agrees=true;
      for(const word of words){
        const next=Nine.play([slip],[0]);
        if(next.word!==word){agrees=false;break}
        slip=next.hand[0];
      }
      if(agrees)orders.add(joinFirst);
    }
    return [...orders];
  }
  function make(random=Math.random){
    const left=1+Math.floor(random()*6),opening=[left,7-left],joinFirst=random()<.5;
    const delivered=Nine.spare(opening,joinFirst).final;
    let slip=delivered,words=[];
    function read(){return {words:words.slice(),orders:possibilities(words)}}
    function hear(){
      if(words.length===2)return false;
      const next=Nine.play([slip],[0]);
      slip=next.hand[0];words.push(next.word);
      return true;
    }
    function reveal(){
      if(words.length!==2)return null;
      return {opening:opening.slice(),joinFirst,delivered:delivered.slice()};
    }
    return {read,hear,reveal};
  }
  function open(){
    const dialog=document.getElementById('ear');
    // Keep the mounted controls, their game and any opened help across a close.
    if(!dialog.querySelector('#ear-hear'))prepare(dialog);
    if(!dialog.open)dialog.showModal();
    dialog.querySelector('button:enabled').focus({preventScroll:true});
  }
  function prepare(dialog){
    document.getElementById('blind').innerHTML='Return to this hand <span aria-hidden="true">↗</span>';
    dialog.innerHTML=`
      <p class="kicker">Under cover</p>
      <h2>Listen to one hand</h2>
      <p>A dealer starts with two positive numbers adding to seven, joins (1, 1) and makes one move, in either order. Did the dealer say nine?</p>
      <p>You get the slip under cover. Each move replaces the smaller entry with the sum. You hear that sum.</p>
      <p class="ear-lifetime">Close keeps your hand. Choose Fresh deal or reload the page to start over.</p>
      <output id="ear-words" class="heard" aria-label="Words received" aria-live="polite">—</output>
      <p><button class="primary" type="button" id="ear-hear">Hear a word</button></p>
      <details id="ear-help" hidden>
        <summary>Help me read this</summary>
        <p id="ear-verdict" role="status"></p>
        <p id="ear-why"></p>
      </details>
      <p><button class="plain" type="button" id="ear-reveal">Reveal the deal</button>
      <button class="plain" type="button" id="ear-repeat">Fresh deal</button>
      <button class="plain" type="button" id="ear-close">Close</button></p>`;
    const el=id=>dialog.querySelector('#ear-'+id);
    let game=make();
    function paint(){
      const {words,orders}=game.read();
      el('words').textContent=words.length?words.join(' · '):'—';
      el('help').hidden=!words.length;
      if(!words.length)el('help').open=false;
      const one=orders.length===1;
      el('verdict').textContent=!words.length?'Both orders remain possible.':
        one?(orders[0]?'The join came first. The dealer said nine.':'The move came first. The dealer said seven.'):
        orders.length?'Both orders fit this word.':'The words break the promise.';
      el('why').textContent=words.length<2?'If the dealer moved first you can hear 13 to 15. If they joined first you can hear 14 to 16.':
        words[1]+' − '+words[0]+' = '+(words[1]-words[0])+'. Your first move kept '+
        (orders[0]?'the nine that the dealer wrote.':'an eight. The dealer wrote seven and the spare added one.');
      el('hear').disabled=words.length===2;
      el('reveal').disabled=words.length!==2||!!el('revealed');
    }
    el('hear').onclick=()=>{
      if(game.hear())paint();
      if(el('hear').disabled)el('reveal').focus({preventScroll:true});
    };
    el('reveal').onclick=()=>{
      const deal=game.reveal();
      if(!deal||el('revealed'))return;
      const line=document.createElement('p');
      line.id='ear-revealed';
      line.textContent='The dealer started with ('+deal.opening.join(', ')+'), '+(deal.joinFirst?'joined the spare and said nine':'said seven and joined the spare')+
        ', then handed you ('+deal.delivered.join(', ')+').';
      el('reveal').parentElement.before(line);paint();
      el('repeat').focus({preventScroll:true});
    };
    el('repeat').onclick=()=>{
      el('revealed')?.remove();
      game=make();paint();el('hear').focus({preventScroll:true});
    };
    el('close').onclick=()=>dialog.close();
    paint();
  }
  return {make,possibilities,open};
})(typeof module==='undefined'?Nine:require('./paper.js'));
if(typeof module!=='undefined')module.exports=NineEar;
