// The reader and fitter communicate only by spoken totals and move orders.
const Agnesi=(()=>{
  'use strict';
  const slips=typeof module==='undefined'?Slips:require('../../site/slips.js');
  function extra(s,t){return s>=t?0:1;}
  function aligned(words){
    if(words.length!==5)return null;
    const [s,t,r,u,v]=words;
    return v===u+r+words[1-extra(s,t)];
  }
  function start(a,b){
    let hands=[a.slice(),b.slice()],log=[];
    if(hands.some(x=>x.length!==2||x[0]===x[1]||
        x.some(k=>!Number.isSafeInteger(k)||k<=0)))throw Error('Give two positive unequal slips');
    function call(){
      if(log.length===5)throw Error('The five moves are spent');
      if(log.length===3)hands=[slips.join(...hands)];
      const i=log.length<2?log.length:log.length===2?extra(...log):0;
      const hand=hands[i],word=hand[0]+hand[1];
      if(!Number.isSafeInteger(word))throw Error('Call too large');
      hands[i]=slips.move(hand);
      if(!hands[i])throw Error('Unexpected silent join');
      log.push(word);
      return word;
    }
    return call;
  }
  return {start,extra,aligned};
})();
if(typeof module!=='undefined')module.exports=Agnesi;
