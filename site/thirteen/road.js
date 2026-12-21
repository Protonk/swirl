// A table is absent, empty (null), or holding the first guest's two entries.
// Geometry, elapsed seconds and the visitor's gestures have no vote here.
const Thirteen = (() => {
  'use strict';
  const addresses = [5, 8];
  while (addresses[addresses.length-1] < 6765) {
    const n = addresses.length;
    addresses.push(addresses[n-2] + addresses[n-1]);
  }
  const edge = addresses[addresses.length-1];
  const sum = ([a, b]) => a + b;
  const add = ([a, b], [c, d]) => [a + c, b + d];

  function move([a, b]) {
    if (a === b) throw new Error('A table cannot move.');
    return a < b ? [a + b, b] : [a, a + b];
  }

  // swirl.tables.arrive with the cut enabled. Order of release matters.
  function arrive(tables, slip) {
    const e = sum(slip), guest = move(slip);
    const seated = tables.get(e);
    if (seated === undefined) return [guest];
    if (seated === null) {
      tables.set(e, guest);
      return [];
    }
    const [a, b] = add(add(guest, seated), [e, e]);
    if (a !== b) {
      tables.delete(e);
      return [[a, b]];
    }
    const y = Math.min(...guest);
    if (!(0 < 2*y-e && 2*y-e < e-y)) throw new Error('Outside the cut rule.');
    tables.set(e, null);
    return [[e-y, 2*y-e], [y, e-y], [y, e]];
  }

  class Road {
    constructor(exchange) {
      this.exchange = exchange;
      this.turn = 0;
      this.tables = new Map([[edge, null]]);
      this.queue = [];
      // A single service at 6765. Spend the restored table off the road.
      for (const guest of [[2584, 4181], [4181, 2584]]) {
        this.release(edge, arrive(this.tables, guest));
      }
      this.tables.delete(edge);
      for (let i = 1; i < addresses.length - 1; i++) {
        const e = addresses[i];
        this.tables.set(e, [e, addresses[i-1]]);
      }
    }

    release(from, slips) {
      // Once past the upper edge, every future word of this traveller
      // exceeds every address. Keep the full queues through the decision.
      if (this.turn > 17 && from > edge) return;
      for (const slip of slips) this.queue.push({from, slip});
    }

    sweep() {
      this.turn++;
      const waiting = this.queue;
      this.queue = [];
      if (this.exchange && this.turn === 15) {
        const i = waiting.findIndex(({slip}) => sum(slip) === 13);
        if (i < 0 || sum(waiting[i + 1].slip) !== 13) throw new Error('Missing the two callers.');
        [waiting[i], waiting[i + 1]] = [waiting[i + 1], waiting[i]];
      }
      const before = new Map(this.tables);
      const events = [];
      for (const {from, slip} of waiting) {
        const word = sum(slip);
        const present = this.tables.has(word);
        const returns = arrive(this.tables, slip);
        const seat = this.tables.get(word);
        events.push({from, slip, word, seat, returns, spent:present && seat===undefined});
        this.release(word, returns);
      }
      return {number: this.turn, before, events};
    }
  }

  return {Road, addresses, edge};
})();
if (typeof module !== 'undefined') module.exports = Thirteen;
