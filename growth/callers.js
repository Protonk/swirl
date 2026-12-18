/* Four letters home. The scorekeeper can trace seals. The desk sees bits. */
"use strict";
const Callers = (() => {
  const joint = "+";
  const approach = "A016789 B012346789012356789";
  const old = "A06 B06 A17 B17 A28 B28 A39 B39";
  const start = () => ({
    rows: ["0000001111","1111110000"], free: [true,true], joined: false
  });
  const code = (r,i) => "AB"[r]+i;
  function present(s,r,i) {
    const from = s.joined && i===1 ? 1-r : r;
    return s.rows[r][i] !== s.rows[from][(i+9)%10];
  }
  function options(s, seats) {
    if (!seats && s.joined) return [];
    const out = [], waiting = [];
    for (const r of [0,1]) for (let i=0;i<10;i++) {
      if (s.joined && i<2) continue;
      if (!present(s,r,i) || present(s,r,(i+1)%10)) continue;
      if (i===5 && seats && !present(s,r,4)) continue;
      (i===0 && !s.free[r] ? waiting : out).push(code(r,i));
    }
    if (waiting.length===2) {
      if (s.rows[0][0]===s.rows[1][0]) out.push(joint);
      else out.push(...waiting);
    }
    return out.sort();
  }
  const parts = event => event===joint ? ["A0","B0"] : [event];
  function take(s,event) {
    const rows = s.rows.slice(), free = s.free.slice();
    for (const key of parts(event)) {
      const r = "AB".indexOf(key[0]), i = Number(key[1]), w = rows[r];
      rows[r] = w.slice(0,i)+w[(i+9)%10]+w.slice(i+1);
      if (i===0) free[r] = false;
    }
    return {rows,free,joined:s.joined || event===joint};
  }
  function events(text) {
    return text.split(" ").flatMap(token => token===joint ? [joint] :
      [...token.slice(1)].map(i=>token[0]+i));
  }
  return {start,present,options,parts,take,events,approach,old,code};
})();
if (typeof module!=="undefined") module.exports=Callers;
