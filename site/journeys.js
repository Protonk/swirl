// A lift of the seating game in When, Again? One unit is one change of seat.
// All returns and erasures are decided here, before projecting to the page.
const Journeys = (() => {
  'use strict';
  const {PI, sin, cos, floor} = Math;
  const mod = (x,n) => x - n*floor(x/n);

  // Follow the nib across the right seam until it finds its own row.
  // One strip is three columns wide, two rows high.
  function period(bottle) {
    let row = .5, columns = 0;
    do {
      row = mod(bottle ? 1-row : row-1, 2);
      columns += 3;
    } while (row!==.5);
    return columns;
  }

  function seat(move) {
    const n = floor(move), f = move-n, pair = 2*floor(n/2);
    // One end stays put. The other moves two columns, carrying the middle one.
    return n%2 ? [pair+2, pair+1+2*f] : [pair+2*f, pair+1];
  }

  function mark(bottle, move) {
    const p = period(bottle);
    return {distance:mod(move,p), rubbing:mod(move,2*p)>=p};
  }

  // x is the column and y is the row. Horizontal travel by three columns
  // shifts a row on the torus and reverses the rows on the Klein bottle.
  function torus(x,y) {
    const t = (x-.5)/3;
    const u = 2*PI*t - 1.16, v = PI*(y-.5-t)+2.14;
    const r = 1.48+.61*cos(v);
    return [r*cos(u),r*sin(u),.61*sin(v)];
  }

  // Cross-sections of the immersion. Follow the outside up, around the
  // crook, through the wall, down the inside and back over the bottom lip.
  // The radial frame has made HALF a turn when it reaches the first ring.
  function tube(t) {
    let cx, cy, r, dx, dy;
    if (t < .265) {
      const s = t/.265;
      cx = -.38*s*s*(3-2*s);
      cy = -1.28+2.75*s;
      r = .36 + 1.24*(1-s*s*(3-2*s));
      dx = -2.28*s*(1-s);
      dy = 2.75;
    } else if (t < .54) {
      const a = PI*(t-.265)/.275;
      cx = .62-cos(a);
      cy = 1.47+sin(a);
      r = .36;
      dx = sin(a);
      dy = cos(a);
    } else if (t < .82) {
      const s = (t-.54)/.28;
      cx = 1.62*(1-s*s*(3-2*s));
      cy = 1.47-2.75*s;
      r = .36+.07*s*s*(3-2*s);
      dx = -9.72*s*(1-s);
      dy = -2.75;
    } else {
      const a = PI*(t-.82)/.18;
      cx = 0;
      cy = -1.28-.585*sin(a);
      r = 1.015-.585*cos(a);
      dx = 0;
      dy = -1;
    }
    const d = Math.hypot(dx,dy);
    return [cx,cy,r,dy/d,-dx/d];
  }

  function klein(x,y) {
    const t = (x-.5)/3 + .085;
    const [cx,cy,r,nx,ny] = tube(mod(t,1));
    const v = PI*(y-.5);
    const across = (floor(t)%2 ? -1 : 1)*r*sin(v);
    return [cx+nx*across,cy+ny*across,r*cos(v)];
  }

  // The parameter passes right through the seam, even halfway along a
  // pencil. Taking a chord between the projected dots would cut the surface.
  function pencil(move, fraction) {
    const [a,d] = seat(move);
    return [a+(d-a)*fraction, fraction];
  }

  return {seat, pencil, mark, period, torus, klein};
})();
