// Only the two original operations. The paper holder elects which
// occurrences meet. The observer never receives that list of choices.
const Nine = (rules => {
  'use strict';
  const {move,join}=rules;
  const stock=Object.freeze([[5,2],[4,3],[4,3]].map(s=>Object.freeze(s)));
  const valid=s=>Array.isArray(s) && s.length===2 && s.every(n=>Number.isSafeInteger(n) && n>0);

  // A new hand consists of the untouched slips followed by the single
  // result. A caller can repeat a plan for comparison on fresh material.
  function play(hand,picks){
    if(!Array.isArray(hand)||!hand.every(valid)||!Array.isArray(picks)||
       ![1,2].includes(picks.length)||new Set(picks).size!==picks.length||
       !picks.every(i=>Number.isInteger(i)&&i>=0&&i<hand.length))
      throw new RangeError('Choose one or two separate slips in hand.');
    const [a,b]=picks.map(i=>hand[i]);
    const next=b?join(a,b):move(a);
    if(!next)throw new RangeError('Equal entries rest. Try joining this slip.');
    if(!valid(next))throw new RangeError('This paper has run out of exact digits.');
    return {hand:[...hand.filter((_,i)=>!picks.includes(i)),next],word:b?null:a[0]+a[1]};
  }

  // These are the dealer's preparations. Only final is passed on.
  function trio(first,stepped,opening=stock){
    if(opening.length!==3||first.length!==2||typeof stepped!=='boolean')
      throw new RangeError('A first pair and three separate slips are needed.');
    const r=play(opening,first);
    const middle=stepped?play(r.hand,[1]):r;
    const last=play(middle.hand,[0,1]);
    return {intermediate:r.hand[1],afterFirst:middle.hand[1],
            interimWord:middle.word,final:last.hand[0]};
  }
  function spare(traveller=[4,3],joinFirst=true){
    if(typeof joinFirst!=='boolean')throw new RangeError('Choose an order.');
    const r=play([traveller,[1,1]],joinFirst?[0,1]:[0]);
    const s=play(r.hand,joinFirst?[0]:[0,1]);
    return {intermediate:r.hand.at(-1),final:s.hand[0],interimWord:r.word??s.word};
  }

  // Count attempts on one covered slip. A failed attempt supplies no word.
  function listen(slip,count){
    if(!valid(slip)||!Number.isSafeInteger(count)||count<0)
      throw new RangeError('Give one slip and a number of moves.');
    const words=[];
    for(let i=0;i<count;i++){
      const next=move(slip);
      if(!next)break;
      if(!valid(next))throw new RangeError('This paper has run out of exact digits.');
      words.push(slip[0]+slip[1]);
      slip=next;
    }
    return words;
  }
  return {stock,play,trio,spare,listen};
})(typeof module==='undefined'?Slips:require('../../site/slips.js'));
if(typeof module!=='undefined')module.exports=Nine;
