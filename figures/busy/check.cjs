// Independent small arithmetic and action-history checks.
'use strict';
const assert=require('node:assert/strict');
const Busy=require('./paper.js');

function reference(actions){
  const slips={you:{pair:[3,5],words:[]},me:{pair:[5,3],words:[]}};
  for(const action of actions){
    const slip=action==='y'?slips.you:slips.me;
    if(action==='f'){slip.pair.reverse();continue}
    if(!['y','m'].includes(action))continue;
    const [a,b]=slip.pair,n=a+b;
    slip.pair=a<b?[n,b]:[a,n];slip.words.push(n);
  }
  return slips;
}
function verify(actions){
  const record={actions,at:actions.length};
  assert.deepEqual(Busy.decode(Busy.encode(record)),record);
  for(let at=0;at<=actions.length;at++){
    const cursor=Busy.jump(record,at),state=Busy.snapshot(cursor);
    assert.deepEqual(Busy.decode(Busy.encode(cursor)),cursor);
    const expected=reference(actions.slice(0,at));
    for(const who of ['you','me']){
      assert.deepEqual(state[who].pair,expected[who].pair);
      assert.deepEqual(state[who].words,expected[who].words);
      const p=state[who];
      if(p.operation?.kind==='move'){
        assert.equal(p.operation.sum,p.before[0]+p.before[1]);
        assert.equal(p.pair[p.operation.side],p.operation.sum);
        assert.equal(p.pair[1-p.operation.side],p.before[1-p.operation.side]);
      }else if(p.operation?.kind==='flip'){
        assert.deepEqual(p.pair,[p.before[1],p.before[0]]);
      }
    }
    const {now,later,extra,wait}=Busy.compare(state);
    assert.deepEqual(now.pair,[expected.you.pair[0]+expected.me.pair[0],expected.you.pair[1]+expected.me.pair[1]]);
    const [a,b]=expected[wait].pair;
    assert.deepEqual(extra.pair,a<b?[a+b,b]:[a,a+b]);
    const other=expected[wait==='you'?'me':'you'].pair;
    assert.deepEqual(later.pair,[extra.pair[0]+other[0],extra.pair[1]+other[1]]);
    for(const joined of [now,later]){
      const [u,v]=joined.pair;
      if(u===v)assert.equal(joined.next,null);
      else{
        assert.equal(joined.next.sum,u+v);
        assert.deepEqual(joined.next.pair,u<v?[u+v,v]:[u,u+v]);
      }
      assert.ok(u<100&&v<100);
    }
  }
}
let cases=0;
function enumerate(word='',y=0,m=0){
  // Try no turn, or a turn at any position in each interleaving.
  for(let i=-1;i<=word.length;i++){
    const action=i===-1?word:word.slice(0,i)+'f'+word.slice(i);
    for(const wait of ['','M']){verify(action+wait);cases++}
  }
  if(y<Busy.maxMoves)enumerate(word+'y',y+1,m);
  if(m<Busy.maxMoves)enumerate(word+'m',y,m+1);
}
enumerate();
const opening=Busy.snapshot(Busy.fresh());
assert.deepEqual(opening.you.pair,[3,5]);assert.deepEqual(opening.me.pair,[5,3]);
const sample=Busy.compare(Busy.snapshot(Busy.example()));
assert.deepEqual(sample.now.pair,[13,13]);assert.equal(sample.now.next,null);
assert.deepEqual(sample.later.pair,[13,21]);assert.deepEqual(sample.later.next.pair,[34,21]);
let record=Busy.append(Busy.example(),'f');
assert.deepEqual(Busy.snapshot(record).me.words,[8]);
assert.deepEqual(Busy.compare(Busy.snapshot(record)).now.pair,[16,10]);
record=Busy.jump(record,2);
assert.deepEqual(Busy.compare(Busy.snapshot(record)).now.pair,[13,13]);
assert.equal(Busy.append(record,'f').actions,'ymf');
assert.equal(Busy.append(record,'M').actions,'ymM');
assert.deepEqual(Busy.decode('#busy=yyyy&at=1'),Busy.fresh());
assert.deepEqual(Busy.decode('#busy=ym&at=5'),Busy.fresh());
assert.deepEqual(Busy.decode('#busy=&at=0'),{actions:'',at:0});
console.log(cases,'small papers checked at every cursor, including turns, joins, waits and address restoration.');
