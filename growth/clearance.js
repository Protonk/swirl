/* Room for a witness. Use occupied links to check the switch calculation. */
"use strict";
const Clearance = (() => {
  const bit = i => 1 << i;
  const busy = (row, i) => row[i] !== row[(i+1)%row.length];
  const view = (row, i) => row[(i+row.length-1)%row.length]+row[i]+row[(i+1)%row.length];
  function copy(row, i) {
    if (!busy(row, (i+row.length-1)%row.length) || busy(row, i))
      throw Error("Closed switch "+i);
    return row.slice(0,i)+(row[i]==="0" ? "1" : "0")+row.slice(i+1);
  }

  // Nine switches. A request and an outstanding offer each name the recipient.
  function actions(row, requests, offers) {
    const choices = [];
    for (let i=0; i<9; i++) {
      if (busy(row,i)) continue;
      if (requests & bit(i) && !(offers & bit(i))) {
        if (!busy(row,(i+1)%9)) choices.push("+"+i);
      } else if (busy(row,(i+8)%9)) choices.push(String(i));
    }
    return choices;
  }
  function take(row, offers, action) {
    const i = Number(action.slice(-1));
    if (action.startsWith("+")) return [row, offers | bit(i)];
    return [copy(row,i), offers & ~bit(i)];
  }

  // The referee tries one order, immediately honouring available offers.
  // A repeated row witnesses a cycle. Python instead bounds the work by area.
  function forecast(row, requests) {
    const seen = new Set(), work = Array(9).fill(0);
    while (!seen.has(row)) {
      seen.add(row);
      let i = 0;
      while (i<9 && (!busy(row,(i+8)%9) || busy(row,i) ||
             ((requests & bit(i)) && busy(row,(i+1)%9)))) i++;
      if (i===9) return work;
      work[i]++;
      row = copy(row,i);
    }
    return null;
  }

  function films(groups,sharp=false) {
    const n = 3*groups, block = [];
    for (let i=3; i<n-3; i+=3) block.push(i+2,i+1,i);
    const orders = sharp ?
      [[2,n-1,1,n-2,0,...block,n-3], [n-1,2,1,n-2,...block,n-3,0]] :
      [[n-1,2,1,0,...block,n-2,n-3], [n-1,2,1,...block,0,n-2,n-3]];
    return orders.map(order => {
      const rows = ["101".repeat(groups)];
      for (const i of order) rows.push(copy(rows[rows.length-1],i));
      return {order, rows};
    });
  }
  function observe(rows,i) {
    const record = rows.map(w => view(w,i));
    const journal = record.filter((w,j) => !j || w !== record[j-1]);
    const lamp = words => words.slice(1).map(w => Number(w[0] !== w[1]));
    return {journal, local:lamp(journal), all:lamp(record)};
  }
  // Keep the referee's two lists of attempted copies fixed across the intervention.
  // Switch 2 sees only the changing triple in observe(). No idle entries are sent.
  function atTwo(pin) {
    return ["101101101","101101010"].map((start,j) => {
      const attempts = j ? "210876543".repeat(3) : "218708543"+"210678543".repeat(2);
      const rows = [start];
      let row = start;
      for (const digit of attempts) {
        const i = Number(digit);
        if (pin && i===0 && start[8]===start[0]) continue;
        if (busy(row,(i+8)%9) && !busy(row,i)) {
          row = copy(row,i);
          rows.push(row);
        }
      }
      return observe(rows,2).journal;
    });
  }
  return {actions, take, forecast, films, observe, busy, view, atTwo};
})();
if (typeof module !== "undefined") module.exports = Clearance;
