/* The browser follows the travellers around the rim. A computation keeps
   the images of 0 and 1 as adjacent integers in units of 2^(-cost). */
"use strict";
const Returns = (() => {
  const empty = {cost:0, zero:0n, one:1n};
  const digit = cost => ({cost, zero:2n, one:1n});
  const job = eve => eve ? digit(2) : join(digit(1),digit(1));

  function join(l,r) {
    const unit = 1n << BigInt(r.cost);
    const at = n => (unit-n)*l.zero + n*l.one;
    return {cost:l.cost+r.cost, zero:at(r.zero), one:at(r.one)};
  }

  function trial(action, counts, rebuild=false) {
    const head = rebuild ? {...action, one:action.zero+1n} : action;
    const tail = counts.map(digit).reduce(join,empty);
    const result = join(head,tail);
    const unit = 1n << BigInt(tail.cost);
    return {value:result.zero, change:result.zero-action.zero*unit, unit};
  }

  function advance([p,q]) {
    return 3n*p < 4n*q ? [3n*p,2n*q] : [3n*p,4n*q];
  }

  function passes([p,q],[r,s],[x,y]) {
    const after = p*y < x*q, before = x*s < r*y;
    return p*s < r*q ? after && before : after || before;
  }

  // A keeper hears only the visitor and the last reply, in that order of visits.
  function keeper(isDido) {
    let face = false, pending;
    return (eve,reply) => {
      const verdict = pending ? [pending.end, pending.eve === reply] : null;
      const first = isDido === reply, old = face;
      face = face !== eve;
      pending = {end:first ? "departure" : "arrival", eve};
      return {eve, sent:first ? face : old, verdict};
    };
  }

  function play(moved, length) {
    const doors = [[5n,4n], moved ? [1751n,1000n] : [7n,4n]];
    const keepers = [keeper(false),keeper(true)];
    let start = [1n,1n], action = empty, order = false, reply = false;
    const film = [];
    for (let n=1; n<=length; ++n) {
      const end = advance(start);
      const visitors = doors.map(door => passes(start,end,door));
      const houses = keepers.map((visit,i) => visit(visitors[i],reply));
      const [a,d] = visitors.map(job);
      action = join(action,order ? join(d,a) : join(a,d));
      const next = houses[0].sent === houses[1].sent;
      order = action.zero % 16n === 10n;
      if (order !== next) throw Error("Disagreement at meeting "+n);
      film.push({n,start,end,action,houses,reply,next});
      start = end;
      reply = next;
    }
    return film;
  }

  return {play,trial};
})();
if (typeof module !== "undefined") module.exports = Returns;
