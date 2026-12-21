// node tests/trace.cjs. The quotient test uses just the two joins in
// notes/IN-PASSING.md. The display must keep them even inside a single stroke.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const code = fs.readFileSync(path.join(__dirname,'..','site','journeys.js'),'utf8');
const {seat, pencil, mark, period, torus, klein} = vm.runInNewContext(code+'\n;Journeys');

const mod = (x,n) => x-Math.floor(x/n)*n;
function reduce([x,y], bottle) {
  const n = Math.floor(x/3);
  if (bottle) y = n%2 ? 1-y : y;
  else y -= n;
  return [mod(x,3),mod(y,2)];
}

const letters = n => Array.from(seat(n), x => 'ABC'[mod(x,3)]).join('');
const same = (p,q) => p.every((v,i) => Math.abs(v-q[i])<1e-9);
const cycle = ['AB','CB','CA','BA','BC','AC'];
for (const [bottle,place,steps] of [[false,torus,6],[true,klein,3]]) {
  assert.equal(period(bottle),steps);
  const spot = n => reduce(pencil(n,.5),bottle);
  for (const direction of [-1,1]) for (let start=0; start<6; start++) {
    for (let j=0; j<=6; j++) {
      const n = start+j*direction;
      assert.equal(letters(n),cycle[mod(n,6)]);
      assert.equal(same(spot(start),spot(n)),j%steps===0);
      const [a,b] = seat(n), [c,d] = seat(n+direction);
      assert.equal(Math.abs(a-c)+Math.abs(b-d),2);
      assert.ok(a===c || b===d);
    }
  }

  for (let j=-96;j<=192;j++) {
    const m=j/32;
    const middle=pencil(m,.5);
    assert.ok(same(middle,[.5+m,.5]));
    const [x,y] = middle;
    assert.ok(same(place(x,y),place(x+steps,y)));
    assert.equal(same(place(x,y),place(x+3,y)),bottle);
    assert.equal(mark(bottle,m).distance,mod(m,steps));
    assert.equal(mark(bottle,m).rubbing,!mark(bottle,m+steps).rubbing);
    assert.deepEqual(mark(bottle,m),mark(bottle,m+2*steps));
    for (let k=0;k<=16;k++) {
      const f=k/16, xy=pencil(m,f);
      const point=place(...xy);
      assert.ok(same(point,place(...reduce(xy,bottle))));
      assert.ok(same(point,place(xy[0],xy[1]+2)));
      assert.ok(same(point,place(...pencil(m+6,f))));
      if (bottle) assert.ok(same(point,place(...pencil(m+3,1-f))));
    }
    // After the exchange of places both surfaces agree on the endpoints.
    for (const f of [0,1]) assert.ok(same(place(...pencil(m,f)),place(...pencil(m+3,1-f))));
  }
}

// Only the two roads agree when comparing copies three columns apart.
for (let j=0;j<24;j++) {
  const y=j/12;
  assert.equal(same(reduce([3,y],true),reduce([3,y],false)),j===0 || j===12);
}
console.log('Both joins, six starts in both directions, pencil and erasure checked.');
