// The whole field. No address list, clock, or knowledge of the drawing.
const Flight = (() => {
  'use strict';
  function opening(turned=false) {
    return {table:13n, seated:null, queue:[[5n,3n], turned ? [5n,3n] : [3n,5n]]};
  }
  function move(field) {
    const {table,seated,queue} = field;
    const [[a,b], ...rest] = queue;
    if (a === b) throw new Error('An equal pair cannot move.');
    const word = a+b;
    const guest = a < b ? [word,b] : [a,word];
    let after;
    if (word !== table) {
      after = {table,seated,queue:[...rest,guest]};
    } else if (!seated) {
      after = {table,seated:guest,queue:rest};
    } else {
      const left = seated[0]+guest[0], right = seated[1]+guest[1];
      if (left === right) {
        const y = a>b ? a : b;
        after = {table:left,seated:null,queue:[...rest,[y,table-y],[table-y,y]]};
      } else {
        after = {table:null,seated:null,queue:[...rest,[left+table,right+table]]};
      }
    }
    return {word,guest,after};
  }
  return {opening,move};
})();
if (typeof module !== 'undefined') module.exports = Flight;
