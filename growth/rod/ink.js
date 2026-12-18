/* Six incoming and six outgoing lanes, one six-bit routing mark. */
"use strict";
const Ink = (() => {
  const side = 401, size = side*side, centre = size >> 1, steps = 180;
  const A = centre - 59 + side*44, B = centre + 4 - side*37, other = B+2-2*side;
  const dx = [1,0,-1,-1,0,1], dy = [0,1,1,0,-1,-1];
  const span = dx.map((x,d) => x+dy[d]*side);
  const last=221;
  const opening = (v,k) => Math.floor((v+1+k)*64*6083727/10400200) & 63;
  const count = Uint8Array.from({length:64}, (_,i) => i.toString(2).split("1").length-1);
  const rules = new Uint8Array(4096);

  // Indexed by (mark, incoming word).
  for (let mark=0; mark<64; mark++) for (let input=0; input<64; input++) {
    let mail = input;
    if (count[mark] === 1) {
      mail = ((input << 1) | (input >> 5)) & 63;
      mail ^= input & mark;
    } else if (count[mark] === 5) {
      mail = ((input >> 1) | (input << 5)) & 63;
      mail ^= input & ~mark;
    }
    rules[mark*64+input] = mail;
  }

  function run(k, delay, live=true, change=null, receiptsOnly=false, limit=steps) {
    if (!(Number.isInteger(k) && k>=0 && k<256 && Number.isInteger(delay) && delay>=0 && delay<512 &&
          Number.isInteger(limit) && limit>0 && limit<=512))
      throw Error("Opening out of range");
    const marks = new Uint8Array(size).fill(64); // untouched
    if (change) marks[change.site] = opening(change.site,k)^change.bits;
    let now = new Uint8Array(size), next = new Uint8Array(size), active = [];
    const frames = [], log = [];
    let met = false;
    for (let t=0; t<limit; t++) {
      // One pass or less of the belt. Delay zero denotes a single call.
      if (t === 0 || t === delay) {
        if (!now[centre]) active.push(centre);
        now[centre] ^= 1;
      }
      const a = now[A], b = now[B], touched = now[other];
      met = met || count[b]>=2;
      const word = [], upcoming = [];
      let aOut = 0;
      for (let i=0; i<active.length; i++) {
        const v = active[i], input = now[v];
        now[v] = 0;
        if (!input) continue;
        const mark = marks[v]===64 ? opening(v,k) : marks[v];
        const output = rules[(mark<<6)|input];
        if (live) marks[v] = mark^output;
        if (!receiptsOnly) word.push((v<<6)|output);
        if (v===A) aOut = output;
        for (let bits=output; bits; bits&=bits-1) {
          const one = bits & -bits;
          const d=31-Math.clz32(one);
          let w=v+span[d];
          if(t>=200) {
            const col=v%side+dx[d];
            if(col<0) w+=side;
            if(col===side) w-=side;
            if(w<0) w+=size;
            if(w>=size) w-=size;
          }
          if (!next[w]) upcoming.push(w);
          next[w] |= one;
        }
      }
      const ink = marks[A]===64 ? opening(A,k) : marks[A];
      log.push({a,aOut,ink,b,met,read:!(ink & 8),touched});
      if (!receiptsOnly) frames.push(Int32Array.from(word));
      active = upcoming;
      [now,next] = [next,now];
    }
    return {frames,log};
  }

  function xor(f,g) {
    const result = new Map();
    for (const u of f) result.set(u>>6, u & 63);
    for (const u of g) {
      const v = u>>6, combined = (result.get(v)||0) ^ (u&63);
      if (combined) result.set(v,combined);
      else result.delete(v);
    }
    return Int32Array.from(result, ([v,m]) => v*64 + m);
  }

  function compare(k,delay,live,change=null) {
    const blue = run(k,0,live,change).frames, joint = run(k,delay,live,change).frames;
    const gold = joint.map((w,i)=>xor(blue[i],w));
    const residual = gold.map((w,i)=>delay && i>=delay ? xor(w,blue[i-delay]) : w);
    return {blue,gold,residual,joint,first:residual.findIndex(w=>w.length)};
  }

  function tally(frames) {
    const prefix = [0];
    for (const row of frames) {
      let n = prefix[prefix.length-1];
      for (const u of row) n += count[u&63];
      prefix.push(n);
    }
    return prefix;
  }

  return {side,centre,steps,last,A,B,other,dx,dy,count,rules,opening,run,compare,tally,xor};
})();
if (typeof module === "object") module.exports = Ink;
