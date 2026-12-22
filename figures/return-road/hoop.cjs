'use strict';
const assert=require('node:assert/strict');
const path=require('node:path');
const {execFileSync}=require('node:child_process');
const Hoop=require('./hoop.js');
const root=path.resolve(__dirname,'../..');
const python=JSON.parse(execFileSync('python3',['-c',`
import json, runpy
ring = runpy.run_path('notes/return-road/hoop.py')['ring']
policies = [(1,2,2),(1,1,2),(1,1,1)]
print(json.dumps({
    'traces': [[ring([stock]*size,30) for size in (10,11)] for stock in policies],
    'counterfeit': ring([(1,2,2)]*10 + [(2,2)],30)
}))
`],{cwd:root,encoding:'utf8'}));
const policies=[[1,2,2],[1,1,2],[1,1,1]];
const expected=[[12,13],[22,24],[null,null]];
for(const [p,stock] of policies.entries()){
  for(const [i,size] of [10,11].entries()){
    const next=Hoop.make(size,stock);
    const words=Array.from({length:30},()=>next());
    assert.deepEqual(words,python.traces[p][i]);
    const ear=Hoop.ear(p===1);
    const bits=words.map(w=>w%2);
    let first=null;
    for(const [j,bit] of bits.entries()){
      const answer=ear(bit);
      if(answer!==null){
        if(first===null)first=j+1;
        assert.equal(answer,size);
      }
    }
    assert.equal(first,expected[p][i]);
    console.log(stock.join(','),size,'first answer',first);
  }
}
assert.deepEqual(python.traces[2][0],python.traces[2][1]);
assert.deepEqual(python.counterfeit,python.traces[0][0]);
const afterVisitor=Hoop.make(11,policies[0],true);
assert.deepEqual(Array.from({length:30},afterVisitor),python.counterfeit);
const ear=Hoop.ear(false);
assert.equal(python.counterfeit.map(w=>ear(w%2)).at(-1),10);
console.log('180 exact word comparisons and parity, uniform stock, counterfeit checks passed.');
