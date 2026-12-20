// In Passing. An address i stands for e = F(6 + 2i), with y = F(5 + 2i).
// The two possible arrivals are (e,y) and (y,e). Keep just the larger side.
// The renderer never schedules a guest or draws from the timing stream.
const Passage = (() => {
  'use strict';
  const LEFT = -1, RIGHT = 1, OPEN = 0, GONE = 2;
  const HUNDREDTH = 1n << 32n, SECOND = 100n * HUNDREDTH;
  const seconds = date => Number(date) / Number(SECOND);

  function stream(skip) {
    let seed = 787;
    const draw = () => (seed = (Math.imul(seed, 1664525) + 1013904223) >>> 0);
    for (let i = 0; i < skip; i++) draw();
    return draw;
  }

  // Earliest arrival first. Preserve the order of dispatch for equal dates.
  const before = (a,b) => a.end < b.end || (a.end === b.end && a.order < b.order);
  function push(queue, item) {
    let i = queue.length;
    while (i) {
      const parent = (i-1) >> 1;
      if (!before(item, queue[parent])) break;
      queue[i] = queue[parent];
      i = parent;
    }
    queue[i] = item;
  }
  function pop(queue) {
    const first = queue[0], last = queue.pop();
    if (queue.length) {
      let i = 0;
      while (2*i+1 < queue.length) {
        let child = 2*i+1;
        if (child+1 < queue.length && before(queue[child+1], queue[child])) child++;
        if (!before(queue[child], last)) break;
        queue[i] = queue[child];
        i = child;
      }
      queue[i] = last;
    }
    return first;
  }

  class Road {
    constructor() {
      // Retain the opening of the 1,100-table trial. The two cursors can
      // advance separately, so preparing more tables leaves all dates fixed.
      this.seating = stream(1152);
      this.timing = stream(1152 + 1100);
      this.tables = [];
      this.traffic = [];
      this.serial = 0;
      this.front = 2;
      this.send(2, -this.table(2).seat, 0n, 0n);
    }
    table(i) {
      while (i >= this.tables.length) {
        const seat = this.seating()*100 < 84*2**32 ? LEFT : RIGHT;
        this.tables.push({seat, first: Infinity, cut: -Infinity, spent: Infinity});
      }
      return this.tables[i];
    }
    delay(base, range) {
      return BigInt(base)*HUNDREDTH + BigInt(range)*BigInt(this.timing());
    }
    send(i, side, start, duration, source='local', lane=this.serial) {
      const end = start + duration;
      push(this.traffic, {
        i, side, source, lane, end, order: this.serial++,
        start: seconds(start), duration: seconds(duration)
      });
    }
    arrive({i, side, end, lane, source}) {
      const table = this.table(i);
      if (table.first === Infinity) {
        table.first = seconds(end);
        this.front = i;
      }
      switch (table.seat) {
        case GONE:
          // Two additions take a traveller to the next address, same side.
          this.send(i+1, side, end, this.delay(115,78), source==='local' ? 'return' : 'pass', lane);
          return 'pass';
        case OPEN:
          table.seat = side;
          return 'wait';
        case side:
          // The unequal sum exits the sequence of addresses.
          table.seat = GONE;
          table.spent = seconds(end);
          return 'spent';
        default:
          // (e-y,2y-e) takes two moves back. (y,e-y) takes one.
          // The third slip (y,e) passes through e+y on its way to 2e+y.
          table.seat = OPEN;
          table.cut = seconds(end);
          this.send(i, LEFT, end, this.delay(255,340));
          this.send(i, RIGHT, end, this.delay(170,480));
          this.send(i+1, RIGHT, end + 32n*HUNDREDTH, this.delay(115,78), 'cut');
          return 'cut';
      }
    }
    advance(time, report) {
      const until = BigInt(Math.floor(time * Number(SECOND)));
      while (this.traffic[0].end <= until) {
        const visit = pop(this.traffic);
        const action = this.arrive(visit);
        if (report) report(visit, action);
      }
    }
  }
  return {Road, LEFT, RIGHT, OPEN, GONE};
})();
