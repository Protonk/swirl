// Fold consecutive addresses onto a ribbon of equilateral triangles.
// The ribbon goes back and forth in strips. No drawn line marks its route.
const Fold = (() => {
  'use strict';
  const half = Math.PI/6, turn = 2*half, h = Math.sqrt(3)/2;
  const pairs = 5, width = pairs*12, middle = (pairs-.5)*h;
  const strips = [[], []];

  function tile(p, a, b) {
    const [x,y] = p;
    const r = Math.atan2(a[1]+b[1]-2*y, a[0]+b[0]-2*x) - Math.PI/2;
    const f = Math.sign((a[0]-x)*(b[1]-y)-(a[1]-y)*(b[0]-x));
    return {x:y, y:middle-x, c:Math.cos(r), s:Math.sin(r), f};
  }
  // The entrance and exit share the vertex p. Reverse alternate strips.
  for (let j=0; j<pairs; j++) for (const lower of [0,1]) {
    const x = 2*h*(j+lower/2), y = 1.5*lower, p = [x,y];
    const corner = k => [x+Math.cos(k*turn-half), y+Math.sin(k*turn-half)];
    const sides = lower ? [4,3,2,1,0,5] : [2,3,4,5,0,1];
    sides.forEach((k,i) => {
      const u = corner(k), v = corner(k+1);
      let points;
      if (i===0) points = lower ? [u,v,p] : [v,u,p];
      else if (i===5) points = lower ? [v,p,u] : [u,p,v];
      else points = lower ? [p,v,u] : [p,u,v];
      const [o,a,b] = points;
      strips[0].push(tile(o,a,b));
      strips[1].unshift(tile(o,b,a));
    });
  }

  function at(i) {
    const band = Math.floor(i/width);
    const tile = strips[band%2][i%width];
    return {...tile, x:tile.x + 3*band};
  }
  function point(v, x, y) {
    return [v.x+x*v.c-y*v.s*v.f, v.y+x*v.s+y*v.c*v.f];
  }
  const centre = v => point(v, 2*h/3, 0);
  const arc = (v,t) => point(v, .5*Math.cos(turn*t), .5*Math.sin(turn*t));

  function cubic(t,a,b,c,d) {
    const s = 1-t;
    return s*s*s*a+3*s*s*t*b+3*s*t*t*c+t*t*t*d;
  }
  // At a fold the two half arcs meet a pair of tangent cubic curves.
  function crossing(i,t) {
    if ((i+1)%width) return t<.5 ? arc(at(i),t) : arc(at(i+1),t-1);
    if (t<1/16) return arc(at(i),8*t);
    if (t>15/16) return arc(at(i+1),8*(t-1));
    const [x,y] = arc(at(i),.5), side = y<0 ? 1 : -1;
    const k = ((side>0 ? t : 1-t)*16-1)/7;
    const dx = k<=1 ? cubic(k,0,.5,1.8,1.8) : cubic(k-1,1.8,1.8,.5,0);
    const dy = k<=1 ? cubic(k,0,-h,-.75,.75) : cubic(k-1,.75,2.25,3-h,3);
    return [x+(side>0 ? dy : 3-dy), y-side*dx];
  }
  return {width, h, at, point, centre, crossing};
})();
