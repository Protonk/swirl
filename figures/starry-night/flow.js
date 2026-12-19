// Toromi's two-frequency shear. Lengths below are in 2^-30 turns.
// The entire table is finite. See certificate.py and README.md for the bounds.
const Night = (function prepare(record,continueWith) {
  'use strict';
  const N = 65536, UNIT = 2 ** 30, PITCH = UNIT / N;
  const PHASE = 10880, END = 2048, LAST = 255;
  const {count:THREADS, joint, rows}=record;
  const round = Math.round;

  function isqrt(a) {
    let x = 1n << 112n;
    for (;;) {
      const y = (x + a / x) >> 1n;
      if (y >= x) return x;
      x = y;
    }
  }

  // Enclose the first quadrant by repeated half angles. Only accept an entry
  // if *both* ends give the same integer after conversion from radians.
  function sineTable() {
    const one = 1n << 112n, scale = BigInt(UNIT) * 10n ** 30n;
    const tau = 6283185307179586476925286766559n; // 10^30 times 2π, rounded down
    const nearest = (x, p) => (x * scale + (p * one >> 1n)) / (p * one);
    const Q = N / 4, table = new Int32Array(N);
    const lo = [], hi = [];
    lo[0] = hi[0] = one;
    lo[Q] = hi[Q] = 0n;
    for (let step = Q / 2; step >= 1; step /= 2) {
      for (let i = step; i < Q; i += 2 * step) {
        const j = 2 * i;
        const l = j <= Q ? lo[j] : -hi[2 * Q - j];
        const h = j <= Q ? hi[j] : -lo[2 * Q - j];
        lo[i] = isqrt((one + l) << 111n);
        hi[i] = isqrt((one + h) << 111n) + 1n;
      }
    }
    for (let i = 0; i < Q; i++) {
      const s = nearest(lo[i], tau + 1n);
      if (s !== nearest(hi[i], tau)) throw Error('Ambiguous sine at ' + (Q - i));
      table[Q - i] = table[Q + i] = Number(s);
      table[3 * Q - i] = table[3 * Q + i] = -Number(s);
    }
    return table;
  }

  const sine = sineTable();
  function strand(i) {
    const k = i % 17, u = i * 7 % 31 - 15, v = i * 3 % 29 - 14;
    const x = (k + 5) * 11 % 17 - 8, y = (k + 1) ** 2 % 17 - 8;
    const stride = round((8 + 768 * (i * 13 % 32 / 32) ** 3) * (3 + (k + 4) ** 2 % 17) / 16);
    // Each of the two initial slopes is an integer multiple of 1/16384.
    const sx = round(PITCH * (3 * x * 25000 + 34 * u ** 3) / (34 * 25000));
    const sy = round(PITCH * (3 * y * 1097600 + 44 * 51 * v ** 3) / (44 * 1097600));
    return {stride, sx, sy};
  }
  const threads = Array.from({length: THREADS}, (_,i)=>strand(i));

  const COEF = 2 ** 24;
  // Instrument calibration. The two legs at the ends of this path span
  // the same two layers. We are given their height difference and the
  // change of one sight since preparation, before projection onto pixels.
  const anchor={thread:198,j:288};
  const layer=p=>PHASE+threads[p.thread].stride*p.j;
  const start=layer(anchor), stop=(start+layer(joint))/2;
  function column(k) {
    return [0,N/4].map(o=>BigInt(sine[(stop*k+o)&65535]-sine[(start*k+o)&65535]));
  }
  const [a,b]=column(1), [c,d]=column(2);
  const det=a*d-b*c, scale=BigInt(COEF);
  const abs=t=>t<0n?-t:t;
  // Two rounded positions differ by less than one unit of rounding
  // error per coordinate. Both rows of the scaled inverse have norm < 1
  // in the sum of absolute values. Check the neighbours of the quotient.
  if ((abs(a)+abs(b))*scale>=abs(det) || (abs(c)+abs(d))*scale>=abs(det))
    throw Error('Calibration cannot isolate the neighbouring coefficients');

  function recover([x,y]) {
    const u=BigInt(x)*scale, v=BigInt(y)*scale;
    const p=Number((u*d-v*c)/det), q=Number((a*v-b*u)/det);
    let answer;
    for (let i=p-1;i<=p+1;i++) for(let j=q-1;j<=q+1;j++) {
      // Keep the two original stores separate. Rounding their difference
      // instead would select the wrong sky on some of these readings.
      if (shift(stop,i,j,0)-shift(start,i,j,0)!==x ||
          shift(stop,i,j,N/4)-shift(start,i,j,N/4)!==y) continue;
      if (answer) throw Error('Ambiguous sight');
      answer=[i,j];
    }
    if (!answer) throw Error('Unrecognised sight');
    return answer;
  }
  const decoded=rows.map(recover);
  // LAST always names the last measured row. Only the moving viewer
  // supplies a law for what happens after the measured passage.
  const current=continueWith?.(N,sine,decoded[LAST-1],decoded[LAST]);
  function weights(n) {
    if (!Number.isSafeInteger(n) || n < 0) throw Error('No such exposure');
    if (n>LAST) {
      if (!current) throw Error('No such exposure');
      return current.weights(n-LAST);
    }
    return decoded[n];
  }

  function shift(i, a, b, offset, c=0) {
    // The integer store in plate() identifies ±0. Make that same decision
    // on the single-address route, before handing the displacement on.
    return round((a*sine[(i+offset) & 65535] + b*sine[(2*i+offset) & 65535]
      + c*sine[(i+offset+N/4) & 65535]) / COEF) + 0;
  }

  function at(n, address) {
    const [a, b, c] = weights(n), {thread, j} = address;
    if (!Number.isInteger(thread) || !threads[thread] ||
        !Number.isInteger(j) || !j || Math.abs(j) > END) throw Error('No such mark');
    const {stride, sx, sy} = threads[thread], h = j * stride, l = (PHASE + h) & 65535;
    const dx = shift(l, a, b, 0, c);
    const dy = shift(l, a, b, N/4, c);
    return [sx * h + dx, sy * h + dy, (PHASE + h) * PITCH];
  }
  // Cache just one plate, including the displacement of the eye itself.
  const dx = new Int32Array(N), dy = new Int32Array(N);
  let last = -1;
  function plate(n) {
    if (last !== n) {
      const [a,b,c] = weights(n);
      for (let l = 0; l < N; l++) {
        dx[l] = shift(l, a, b, 0, c);
        dy[l] = shift(l, a, b, N/4, c);
      }
      last = n;
    }
    return {dx, dy};
  }

  const sub = (x,y) => x.map((v,i) => v-y[i]);
  const dot = (x,y) => x[0]*y[0] + x[1]*y[1] + x[2]*y[2];
  const unit = x => {const f = Math.hypot(...x); return x.map(v => v/f);};
  const cross = (a,b) => [a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2], a[0]*b[1]-a[1]*b[0]];
  const add = (x,y,s=1) => x.map((v,i) => v+s*y[i]);
  const seats = [anchor, {thread:239,j:1536}, {thread:198,j:-1760}];
  function triad(n) {
    const [eye, across, behind] = seats.map(s => at(n,s));
    const forward = unit(sub(eye,behind));
    const up = unit(cross(forward, sub(across,eye)));
    return [unit(cross(up,forward)), up, forward];
  }

  // Each mark is half a vertical period ahead of its own seat. The
  // second harmonic cancels against the eye. The first is doubled.
  const hands = [{thread:198,j:1312}, null, {thread:198,j:-736}];
  function tick(ray) {
    const [right,,forward] = triad(0);
    return round(-512 * dot(right,ray) / dot(forward,ray)) + 0;
  }
  function face(ray,back=false) {
    const [right,up,forward] = triad(0);
    // Looking back turns the right and forward axes together.
    const depth = dot(forward,ray);
    return [round(-512*dot(right,ray)/depth)+0, round((back?512:-512)*dot(up,ray)/depth)+0];
  }

  // Rotate the camera so the image of 'from' is occupied by 'to'. The
  // observer chooses the sight, independently of the motion of the ink.
  function turn(axes, from, to) {
    const v = cross(from,to), k = 1 + dot(from,to);
    if (k < 1e-10) {
      const a = unit(cross(from, Math.abs(from[0]) < .9 ? [1,0,0] : [0,1,0]));
      return axes.map(x => sub(a.map(t=>2*t*dot(a,x)),x));
    }
    return axes.map(x => {
      const c = cross(v,x);
      return add(add(x,c), cross(v,c), 1/k);
    });
  }

  function camera(view,n) {
    const eye = at(n,view.eye);
    let axes = view.axes;
    if (view.track) {
      const {address,relay,bearing} = view.track;
      axes = turn(axes,bearing,unit(sub(at(n,relay || address),eye)));
    }
    return {eye, axes};
  }

  // The visitor chooses a sight in the frame carried by the seats.
  function opening(portrait=false) {
    const frame=triad(0);
    const [x,y,zoom]=portrait ? [-.4,-.1,.56] : [-.53,.17,1];
    const ray=unit(add(add(frame[2],frame[0],x),frame[1],y));
    const [r,u,f]=turn(frame,frame[2],ray);
    const c=Math.cos(-.38),s=Math.sin(-.38);
    const axes=[add(r.map(t=>t*c),u,s),add(u.map(t=>t*c),r,-s),f];
    return {eye:seats[2],axes,track:null,zoom,road:'relay'};
  }

  return {N, PHASE, UNIT, PITCH, THREADS, END, LAST, COEF, current, sine, threads, prepare, weights, recover, joint,
    plate, at, sub, dot, unit, cross, add, seats, hands, tick, face, triad, turn, camera, opening};
})(typeof module !== 'undefined' ? require('./passage.js') : Passage,
   typeof module !== 'undefined' ? undefined : Circuits);
if (typeof module !== 'undefined') module.exports = Night;
