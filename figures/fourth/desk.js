'use strict';
(() => {
  const $=id=>document.getElementById(id);
  const write=(id,text)=>{$(id).textContent=text;};
  const names=['Blank','Twos','Threes','Both'];
  const symbols=['○','2','3','2·3'];
  let game;
  for(let i=0;i<24;i++) {
    const ray=document.createElementNS('http://www.w3.org/2000/svg','path');
    ray.setAttribute('d',i%2?'M0 -21V-32':'M-2 -22L0 -39 2 -22Z');
    ray.setAttribute('transform','rotate('+15*i+')');
    $('rays').appendChild(ray);
  }
  function show(returned=false) {
    const {first,cards,turned,offered,match,spent}=game.see();
    document.querySelectorAll('.cards div').forEach((tile,i)=>{
      const mark=cards[i+cards.length-3];
      tile.classList.toggle('absent',mark===undefined);
      tile.querySelector('b').textContent=symbols[mark]??'–';
      tile.querySelector('span').textContent=names[mark]??'No card';
    });
    $('coin').classList.toggle('down',turned);
    write('face',turned?'Face down':'Face up');
    write('token',first===2?'Threes came first. A double mark turns the token over.':
      first===1?'Twos came first. Leave the token face up.':'Keep the first single mark you get.');
    write('pass',spent?'Slip sent':offered?'Pass this offer':match?'Keep walking':'To the next match');
    $('step').disabled=$('pass').disabled=spent;
    $('start').disabled=spent;
    $('before').hidden=spent;
    $('after').hidden=!spent;
    if(spent) return;
    $('accept').disabled=!match;
    $('accept').classList.toggle('risk',match && !offered);
    if(offered) {
      write('status',returned?'Another chance.':'You can offer.');
      write('guide','The two single marks came in the order you remember. The blank completes the run. Your token is face up.');
      write('try',first===2?'Pass this offer. Watch the face of the token when these cards return.':
        'Pass as often as you like. On this route the token stays face up.');
      write('accept','Accept & send');
    } else if(match) {
      write('status','Same cards. Face down.');
      write('guide','The three cards match again. A double mark turned the token over on the way here.');
      write('try','Keep walking to get another chance. Or break the rule and see what Dido makes of this slip.');
      write('accept','Spend it anyway');
    } else {
      write('status','Keep walking.');
      write('guide',first?'Look for '+(first===1?'twos, threes':'threes, twos')+' and a blank, in that order.':
        'One move writes a number and gives you a card. A card can carry two marks, one, or neither.');
      write('try','Make one move at a time, or let the traveller walk to the next match.');
      write('accept','Waiting for a match');
    }
  }
  function reset(start=false) {
    game=Fourth.deal(...Array.from($('preset').value,Number));
    if(!start) game.untilMatch();
    show();
  }
  $('step').onclick=()=>{game.step();show();};
  $('pass').onclick=()=>{const wasMatch=game.see().match;game.untilMatch();show(wasMatch);};
  $('reset').onclick=()=>reset();
  $('start').onclick=()=>reset(true);
  $('preset').onchange=()=>reset();
  $('accept').onclick=()=>{
    if(!game.accept(!game.see().offered)) return;
    show();
    write('heard1','Unheard');
    write('heard2','Unheard');
    write('verdict','A slip arrives.');
    write('why','A shared mark means agreement. A blank settles disagreement on its own.');
    $('detour').hidden=false;
    write('listen','Take the slip & move');
    $('listen').focus({preventScroll:true});
  };
  $('detour').onclick=()=>{
    if(game.wander()) write('verdict','One more call missed.');
  };
  $('listen').onclick=()=>{
    const {readings,answer}=game.hear();
    $('detour').hidden=true;
    const label=([a,b])=>names[Number(a)+2*Number(b)];
    write('heard1',label(readings[0]));
    write('heard2',readings.length===2?label(readings[1]):answer===null?'Unheard':'Unneeded');
    if(answer===null) {
      write('verdict','One more move.');
      write('why','Dido keeps this card and the slip that came with it.');
      write('listen','Make the second move');
      return;
    }
    write('verdict',answer?'Dido says they agreed.':'Dido says they differed.');
    // Check against the printed deal only after the reader has answered.
    const [a,b]=Array.from($('preset').value,Number);
    const agreed=(a<2)===(b<2);
    const score=agreed===answer?'Right this time. ':'Wrong this time. ';
    const text=agreed?'Both called '+(b<2?'33.':'34.'):'One called 33, the other 34.';
    write('why',score+text+(game.see().turned?' The token was face down.':''));
    write('listen','Listen again');
  };
  reset();
})();
