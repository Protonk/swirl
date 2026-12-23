// The same covered-hand reader serves both journeys.
'use strict';
const QuietEar = (() => {
  const {move} = typeof module !== 'undefined' ? require('../../site/slips.js') : Slips;
  const openings = [[7n,6n],[6n,7n],[8n,5n],[5n,8n]];
  const supply = {spareA:[5n,5n], spareB:[11n,11n]};
  const sum = ([a,b]) => a+b;
  const marks = n => [n%2n===0n,n%3n===0n];

  // An unmarked receipt is an operand. An unoccupied inlet supplies none.
  function compare(readings) {
    if (readings.length>2 || readings.some(card=>
      card.length!==2 || typeof card[0]!=='boolean' || typeof card[1]!=='boolean'))
      throw Error('Each move must supply both tests, for at most two moves');
    if (readings.length===1 && !readings[0].some(Boolean)) return false;
    if (readings.length!==2) return null;
    const [[two,three],[alsoTwo,alsoThree]] = readings;
    return (two && alsoTwo) || (three && alsoThree);
  }

  // The reader owns the slip after pickup. The output of the first move
  // is the only operand of the second. No road action is available here.
  function reader(slip) {
    let readings=[];
    return function take() {
      const next=move(slip);
      if (!next) return null;
      readings.push(marks(sum(slip)));
      slip=next;
      const answer=compare(readings);
      const receipt=readings.slice();
      if (answer!==null) readings=[];
      return {readings:receipt,answer};
    };
  }

  return {openings,supply,sum,marks,compare,reader};
})();
if (typeof module!=='undefined') module.exports=QuietEar;
