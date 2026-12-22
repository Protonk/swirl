// The whole field. No address list, clock, or knowledge of the drawing.
const Flight = (() => {
  'use strict';
  const rules=typeof module==='undefined' ? Slips : require('../slips.js');
  function opening(turned=false) {
    return {table:13n, seated:null, queue:[[5n,3n], turned ? [5n,3n] : [3n,5n]]};
  }
  function move(field) {
    const {table,seated,queue} = field;
    const [[a,b], ...rest] = queue;
    const guest = rules.move(queue[0]);
    if (!guest) throw new Error('An equal pair cannot move.');
    const word = a+b;
    let after;
    if (word !== table) {
      after = {table,seated,queue:[...rest,guest]};
    } else if (!seated) {
      after = {table,seated:guest,queue:rest};
    } else {
      const [left,right] = rules.join(seated,guest);
      if (left === right) {
        const y = a>b ? a : b;
        after = {table:left,seated:null,queue:rest.concat(rules.gliderPieces(table,y))};
      } else {
        after = {table:null,seated:null,queue:[...rest,rules.join([left,right],[table,table])]};
      }
    }
    return {word,guest,after};
  }
  return {opening,move};
})();
if (typeof module !== 'undefined') module.exports = Flight;
