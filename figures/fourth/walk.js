'use strict';
const Fourth = (() => {
  const node = typeof module!=='undefined';
  const {move,join}=node ? require('../../site/slips.js') : Slips;
  const {reader,marks,openings,supply,sum}=node ? require('../occasion/ear.js') : QuietEar;
  const rules=node ? require('../../notes/fourth/receipts.json') :
    JSON.parse(document.getElementById('receipts').textContent);

  function traveller(opening) {
    if(!opening || !openings.some(([x,y])=>opening[0]===x && opening[1]===y))
      throw Error('The reader requires one of the four openings');
    let hand=opening, memory='fresh', offered=false;
    // The player can keep three cards on the desk. The Lean reader
    // gets only its own memory and the card the move just issued.
    const recent=[];
    let first=null;
    function matches() {
      return recent.length===3 && recent[0]===first && recent[1]===3-first && recent[2]===0;
    }
    function step() {
      if(!hand) return false;
      const next=move(hand);
      if(!next) return false;
      const [two,three]=marks(sum(hand));
      hand=next;
      const key=Number(two)+2*Number(three);
      [memory,offered]=rules[memory][key];
      if(!first && (key===1 || key===2)) first=key;
      recent.push(key);
      if(recent.length>3) recent.shift();
      return true;
    }
    function untilMatch() {
      do { if(!step()) return false; } while(!matches());
      return true;
    }
    function take(quiet,override=false) {
      if(!hand || !quiet || !(offered || (override && matches()))) return null;
      const out=join(hand,quiet);
      hand=null;
      offered=false;
      return out;
    }
    function see() {
      return {first,cards:recent.slice(),turned:memory==='turned',offered,
              match:matches(),spent:!hand};
    }
    return {step,untilMatch,see,take};
  }

  // The other traveller takes its own first offer. The common join
  // spends the two actual results. Only the resulting slip enters the ear.
  function deal(left,right) {
    const other=traveller(openings[left]);
    while(!other.see().offered) {
      if(!other.step()) throw Error('The other traveller could not reach an offer');
    }
    const waiting=move(other.take(supply.spareA));
    const here=traveller(openings[right]);
    let delivery=null, listen=null;
    function accept(override=false) {
      const operand=here.take(supply.spareB,override);
      if(!operand) return false;
      delivery=join(waiting,operand);
      return true;
    }
    function wander() {
      if(!delivery) return false;
      const next=move(delivery);
      if(!next) return false;
      delivery=next;
      return true;
    }
    function hear() {
      if(delivery) {
        listen=reader(delivery);
        delivery=null;
      }
      return listen ? listen() : null;
    }
    return {step:here.step,untilMatch:here.untilMatch,see:here.see,accept,wander,hear};
  }
  return {traveller,deal};
})();
if(typeof module!=='undefined') module.exports=Fourth;
