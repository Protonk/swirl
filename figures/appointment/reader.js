// A covered hand. The route and its name stay with the dealer.
const Appointment = (() => {
  'use strict';
  const rules = typeof module === 'undefined' ? Slips : require('../../site/slips.js');
  function take(delivery) {
    let slip = delivery.map(BigInt);
    let held = false;
    return function step() {
      const next = rules.move(slip);
      if (!next) return null;
      const mark = (slip[0] + slip[1]) % 3n === 0n;
      slip = next;
      const report = held && mark;
      held = mark;
      return [mark, report];
    };
  }
  return {take};
})();
if (typeof module !== 'undefined') module.exports = Appointment;
