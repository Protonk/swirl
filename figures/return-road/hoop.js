const Hoop=(()=>{
  'use strict';
  const slips=typeof module==='undefined'?Slips:require('../../site/slips.js');
  function make(size,stock,previousVisitor=false){
    const stations=Array.from({length:size},()=>({stock:stock.slice(),next:null}));
    stations.forEach((station,i)=>{station.next=stations[(i+1)%size]});
    let station=previousVisitor?stations.at(-1):stations[0],slip=[1,2];
    function next(){
      const k=station.stock.shift();
      if(k===undefined)throw Error('Quiet stock exhausted');
      const joined=slips.join(slip,[k,k]);
      slip=slips.move(joined);
      if(!slip)throw Error('Move failed');
      station=station.next;
      return joined[0]+joined[1];
    }
    if(previousVisitor){
      next();  // Spend the predecessor's top slip. The first visitor leaves.
      slip=[1,2];
    }
    return next;
  }
  function ear(delayed=false){
    let zeros=2,answer=null;
    return bit=>{
      if(answer!==null)return answer;
      if(bit===1){
        if(zeros===1)answer=delayed?11:10;
        zeros=0;
      }else if(bit===0){
        if(zeros===2)answer=delayed?10:11;
        else zeros++;
      }else throw Error('Expected a parity bit');
      return answer;
    };
  }
  return {make,ear};
})();
if(typeof module!=='undefined')module.exports=Hoop;
