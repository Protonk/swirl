// One closed walk. Every phase is occupied, including the one we look out of.
const AntSky = (() => {
  'use strict';
  const size = 2048, mask = size - 1, quarter = size / 4;
  const directions = 256;
  function swing(u) {
    u &= mask;
    return u < size/2 ? u*(size/2-u) : (size/2-u)*(size-u);
  }
  const x = new Int32Array(size), y = new Int32Array(size);
  for (let k=0; k<size; k++) {
    x[k] = swing(quarter+3*k);
    y[k] = swing(5*k);
  }

  // Project onto the diamond. A tie belongs to the next counterclockwise slot.
  function bearing(side,r) {
    return Math.floor((2*side*(directions/4)+r)/(2*r)) % directions;
  }

  // Try all equally spaced appointments backwards from the eye. Each ant
  // can offer its sight to the next one only at a strictly forward turn.
  function look(eye, report) {
    const row = new Uint16Array(directions);
    for (let d=1; d<size; d++) {
      const a = (eye+d)&mask, b = (a+d)&mask, c = (b+d)&mask, source = (c+d)&mask;
      const dx = x[a]-x[eye], dy = y[a]-y[eye];
      const bx = x[b]-x[a], by = y[b]-y[a];
      if (dx*bx + dy*by <= 0) continue;
      const cx = x[c]-x[b], cy = y[c]-y[b];
      if (bx*cx + by*cy <= 0) continue;
      if (cx*(x[source]-x[c]) + cy*(y[source]-y[c]) <= 0) continue;
      const r = Math.abs(dx)+Math.abs(dy);
      const side = dx < 0 ? 2*r-dy : dy < 0 ? 4*r+dy : dy;
      const slot = bearing(side,r);
      row[slot]++;
      if (report) report(slot, d, side, r);
    }
    return row;
  }
  return {size, mask, directions, swing, x, y, bearing, look};
})();
if (typeof module !== 'undefined') module.exports = AntSky;
