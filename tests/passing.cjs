// Run with node tests/passing.cjs. Python checks the same receipt using
// swirl.tables.arrive and the full numbers on every slip.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const {createHash} = require('node:crypto');
const assert = require('node:assert/strict');
const expected = require('./passing.json');
const code = ['passage.js','fold.js'].map(name =>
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

const same = (a,b) => assert.ok(Math.hypot(a[0]-b[0], a[1]-b[1]) < 1e-7);
for (let i=0; i<2*Fold.width; i++) {
  same(Fold.crossing(i,1),Fold.crossing(i+1,0));
  for (const t of [1/16,.5,15/16]) {
    same(Fold.crossing(i,t-1e-10),Fold.crossing(i,t+1e-10));
  }
  const [x,y] = Fold.centre(Fold.at(i));
  same(Fold.centre(Fold.at(i+2*Fold.width)),[x+6,y]);
}
console.log('Both browser replays match the twenty-minute slip record. All folds join.');
