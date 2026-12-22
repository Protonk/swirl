// Generated from Lean by formal/Emit.lean. Run python3 formal/check.py --write.
const Slips = (() => {
  'use strict';
  const sub = (a, b) => a < b ? a-a : a-b;
  const move = (s) => ((s[0] < s[1]) ? [(s[0] + s[1]), s[1]] : ((s[1] < s[0]) ? [s[0], (s[0] + s[1])] : null));
  const join = (s, t) => [(s[0] + t[0]), (s[1] + t[1])];
  const admissible = (e, y) => ((y < e) && (e < (y + y)));
  const thirteenGate = (e, y) => ((0 < sub((y + y), e)) && (sub((y + y), e) < sub(e, y)));
  const thirteenPieces = (e, y) => [[sub(e, y), sub((y + y), e)], [y, sub(e, y)], [y, e]];
  const gliderPieces = (e, y) => [[y, sub(e, y)], [sub(e, y), y]];
  const admits = (word, tick, lower, upper, index) => ((lower < word) && ((word < upper) && (((word + word) === (lower + upper)) && ((index % 6) === (tick % 6)))));
  return {move, join, admissible, thirteenGate, thirteenPieces, gliderPieces, admits};
})();
if (typeof module !== 'undefined') module.exports = Slips;
