// Run with node tests/passing.cjs. Python checks the same receipt using
// swirl.tables.arrive and the full numbers on every slip.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {createHash} = require('node:crypto');
const assert = require('node:assert/strict');
const expected = require('./passing.json');
const slips = require('../site/slips.js');
const code = ['slips.js','passage.js','fold.js'].map(name =>
  fs.readFileSync(path.join(__dirname,'..','site',name),'utf8')).join('\n');
const {Passage,Fold} = vm.runInNewContext(code + '\n;({Passage,Fold})');

function replay(batch, lookAhead) {
  const road = new Passage.Road(), log = createHash('sha256'), actions = {};
  function record({end,i,side},action) {
    log.update(end+' '+i+' '+side+' '+action+'\n');
    actions[action] = (actions[action] || 0)+1;
  }
  for (let t=0; t<1200; t+=batch) {
    if (lookAhead) road.table(road.front+400);
    road.advance(t,record);
  }
  road.advance(1200,record);
  assert.deepEqual({addresses:road.front-1,actions,digest:log.digest('hex')},expected);
  assert.equal(road.table(0).first,Infinity);
  assert.equal(road.table(1).first,Infinity);
  assert.equal(road.table(2).spent,Infinity);
  return road;
}

replay(1200,false);
const road = replay(.125,true);
road.advance(2000);
assert.ok(road.front>1100,'the trial length must not limit the table supply');

// Check the compressed address and side transitions independently of time.
// The intermediate words at odd Fibonacci indices have no table on this road.
const branchRoad = new Passage.Road();
const {LEFT, RIGHT, OPEN, GONE} = Passage;
const lastAddress = 1100;
const fib = [0n, 1n];
for (let k=2; k<=6+2*lastAddress+5; k++) fib.push(fib[k-1]+fib[k-2]);

function project(slip, address, e, y) {
  const side = slip[0]>slip[1] ? LEFT : RIGHT;
  assert.deepEqual(slip, side===LEFT ? [e,y] : [y,e]);
  return [address,side];
}

function twice(slip) {
  return slips.move(slips.move(slip));
}

function checkArrival(i, side, seat, expectedAction, expectedSeat, expectedDispatch) {
  branchRoad.traffic = [];
  const table = branchRoad.table(i);
  Object.assign(table, {seat, first:Infinity, cut:-Infinity, spent:Infinity});
  const action = branchRoad.arrive({i,side,end:0n,lane:0,source:'local'});
  // The traffic heap is in arrival-time order. Recover its dispatch order.
  const dispatch = Array.from(branchRoad.traffic)
    .sort((a,b)=>a.order-b.order).map(visit=>[visit.i,visit.side]);
  assert.equal(action,expectedAction);
  assert.equal(table.seat,expectedSeat);
  assert.deepEqual(dispatch,expectedDispatch);
}

for (let i=0; i<=lastAddress; i++) {
  const k = 6+2*i, e = fib[k], y = fib[k-1];
  const next = fib[k+2], retained = fib[k+1];
  assert.equal(slips.admissible(e,y),true);
  assert.equal(slips.thirteenGate(e,y),true);
  const [a,b,c] = slips.thirteenPieces(e,y);
  assert.equal(a[0]+a[1],y);
  assert.equal(c[0]+c[1],retained);
  const cutDispatch = [
    project(twice(a),i,e,y),
    project(slips.move(b),i,e,y),
    project(twice(c),i+1,next,retained)
  ];
  for (const side of [LEFT,RIGHT]) {
    const guest = side===LEFT ? [e,y] : [y,e];
    assert.equal(guest[0]+guest[1],retained);
    checkArrival(i,side,-side,'cut',OPEN,cutDispatch);
    checkArrival(i,side,GONE,'pass',GONE,
      [project(twice(guest),i+1,next,retained)]);
    checkArrival(i,side,OPEN,'wait',side,[]);
    checkArrival(i,side,side,'spent',GONE,[]);

    // An unequal meeting retires the joined traveller. Its first two
    // words lie strictly between successive Fibonacci numbers; both
    // bounds and words then obey the same additive recurrence.
    const joined = slips.join(slips.join(guest,guest),[e,e]);
    const first = joined[0]+joined[1];
    const moved = slips.move(joined);
    const second = moved[0]+moved[1];
    assert.ok(fib[k+3]<first && first<fib[k+4]);
    assert.ok(fib[k+4]<second && second<fib[k+5]);
  }
}

const same = (a,b) => assert.ok(Math.hypot(a[0]-b[0], a[1]-b[1]) < 1e-7);
for (let i=0; i<2*Fold.width; i++) {
  same(Fold.crossing(i,1),Fold.crossing(i+1,0));
  for (const t of [1/16,.5,15/16]) {
    same(Fold.crossing(i,t-1e-10),Fold.crossing(i,t+1e-10));
  }
  const [x,y] = Fold.centre(Fold.at(i));
  same(Fold.centre(Fold.at(i+2*Fold.width)),[x+6,y]);
}
console.log('Both browser replays match the twenty-minute slip record. All four branches match through address 1100 in both orientations. All folds join.');
