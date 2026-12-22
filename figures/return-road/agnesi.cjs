'use strict';
const assert=require('node:assert/strict');
const {execFileSync}=require('node:child_process');
const path=require('node:path');
const Agnesi=require('./agnesi.js');
const trials=JSON.parse(execFileSync('python3',['-c',`
from itertools import permutations, product
import json, runpy
from swirl import dido
replay=runpy.run_path("notes/return-road/agnesi.py")["replay"]
def trial(a,b):
    words=replay(a,b)
    return a,b,words,dido.agnesi_aligned(words)
print(json.dumps([trial(a,b) for a,b in product(permutations(range(1,9),2),repeat=2)]))
`],{cwd:path.resolve(__dirname,'../..'),encoding:'utf8'}));
for(const [a,b,expected,same] of trials){
  const call=Agnesi.start(a,b);
  const words=Array.from({length:5},call);
  assert.deepEqual(words,expected);
  for(let j=0;j<5;j++)assert.equal(Agnesi.aligned(words.slice(0,j)),null);
  assert.equal(Agnesi.aligned(words),same);
  // Three moves before the join reverse the opening relation.
  assert.equal(same,(a[0]>a[1])!==(b[0]>b[1]));
  assert.throws(call,/spent/);
}
assert.equal(trials.length,3136);
console.log('Agnesi: all 3,136 covered hands agree in Python and JavaScript.');
