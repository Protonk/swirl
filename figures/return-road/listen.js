const ReturnListener = (() => {
  'use strict';
  const rules = typeof module === 'undefined'
    ? Slips
    : require('../../site/slips.js');

  function positiveSlip(value, name) {
    if (!Array.isArray(value) || value.length !== 2 ||
        value.some(n => !Number.isSafeInteger(n) || n <= 0)) {
      throw new TypeError(name + ' must be two positive integers');
    }
    return value.slice();
  }

  function total(slip) {
    const value = slip[0] + slip[1];
    if (!Number.isSafeInteger(value)) throw new RangeError('slip total is not safe');
    return value;
  }

  function start(homeInput, awayInput, carry) {
    if (typeof carry !== 'function') throw new TypeError('carry must be a function');
    let home = positiveSlip(homeInput, 'home');
    let away = positiveSlip(awayInput, 'away');
    let phase = 'sendoff';
    let joined = null;
    let listenerMoves = 0;

    function move() {
      if (phase === 'sendoff') {
        const before = away;
        const spoken = total(before);
        const after = rules.move(before);
        if (after === null) {
          home = null;
          away = null;
          phase = 'retired';
          return null;
        }
        let carried;
        try {
          carried = positiveSlip(carry(after.slice()), 'carried away slip');
          const same = carried[0] === after[0] && carried[1] === after[1];
          const reversed = carried[0] === after[1] && carried[1] === after[0];
          if (!same && !reversed) throw new TypeError('carry must preserve or reverse the moved slip');
        } catch (error) {
          home = null;
          away = null;
          phase = 'retired';
          throw error;
        }
        away = carried;
        phase = 'returned';
        return spoken;
      }
      if (phase !== 'joined' || listenerMoves >= 2) {
        throw new Error('move is out of order or the two listener moves are spent');
      }
      const before = joined;
      const spoken = total(before);
      const after = rules.move(before);
      listenerMoves += 1;
      if (listenerMoves === 2) phase = 'done';
      if (after === null) return null;
      joined = after;
      return spoken;
    }

    function join() {
      if (phase !== 'returned') throw new Error('join requires the returned traveler');
      joined = rules.join(home, away);
      total(joined);
      home = null;
      away = null;
      phase = 'joined';
    }

    return {move, join};
  }

  function read(words, matched) {
    if (matched !== true || !Array.isArray(words) || words.length !== 3 ||
        words.some(n => !Number.isSafeInteger(n) || n <= 0)) return null;
    const firstGap = words[1] - words[0];
    const secondGap = words[2] - words[1];
    if (firstGap <= 0 || secondGap <= 0) return null;
    return firstGap === secondGap;
  }

  return {start, read};
})();
if (typeof module !== 'undefined') module.exports = ReturnListener;
