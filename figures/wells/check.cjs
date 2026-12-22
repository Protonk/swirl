const assert=require('node:assert/strict');
const Wells=require('./echo.js');
const Paper=require('../../site/freehand/field.js');

// Independent count ledger for the first twelve knocks. This ledger is
// experiment-side only. Every local task in this range takes at most 13
// additions, and the next arrival is at least 192 beats later. Thus each
// earlier task has completed before the next pulse reaches its relay.
function expected([a,b],number,feedback=true){
  const result=[];
  for(let port=0;port<256;port++){
    let work=0;
    for(let h=1;h<=40;h++){
      const left=2n*a*BigInt(port+1)+1n,right=2n*b*BigInt(256-port+2*h);
      const word=left+right;
      const smaller=left<right?left:right,larger=left>right?left:right;
      const initial=word%5n===0n?0:word%3n===0n?2:1;
      const raised=feedback&&3n*smaller>2n*larger;
      work+=initial+(raised?number-1:0);
      const age=2*h+work;
      if(word%7n!==0n&&age<=192)result.push({port,age,work});
    }
  }
  return result.sort((a,b)=>a.age-b.age||a.port-b.port);
}
function exposure(eye,receipts=true,prefix=null){
  assert.equal(eye.knock({receipts}),true);
  assert.equal(eye.read().age,0);
  assert.deepEqual(eye.read().arrivals,[]);
  assert.equal(eye.knock({receipts}),false);
  for(let age=1;age<=Wells.limit;age++){
    assert.equal(eye.step(),true);
    if(prefix){
      const view=eye.read();
      assert.equal(view.age,age);
      assert.deepEqual(view.arrivals,prefix.filter(r=>r.age<=age));
    }
  }
  const view=eye.read();
  assert.equal(eye.step(),false);
  assert.deepEqual(eye.read(),view);
  return view.arrivals;
}
const eye=Wells.make();
assert.deepEqual(Object.keys(eye).sort(),['knock','read','step']);
assert.deepEqual(eye.read(),{age:0,number:0,receipts:false,arrivals:[]});
assert.equal(eye.step(),false);
const first=expected([3n,5n],1),second=expected([3n,5n],2);
assert.deepEqual(exposure(eye,true,first),first);
assert.equal(eye.read().number,1);
assert.equal(first.length,8777);
assert.deepEqual(exposure(eye,true,second),second);
assert.equal(eye.read().number,2);
assert.equal(second.length,8777);
// The observer can keep or edit a returned copy without editing the eye.
const detached=eye.read();
detached.arrivals[0].age=-1;
detached.arrivals.length=0;
assert.deepEqual(eye.read().arrivals,second);
const last=(rows,port)=>rows.filter(r=>r.port===port).at(-1);
assert.deepEqual(last(first,128),{port:128,age:80,work:0});
assert.deepEqual(last(first,192),{port:192,age:133,work:53});
assert.deepEqual(last(second,192),{port:192,age:167,work:87});
assert.deepEqual(last(first,0),last(second,0));
const third=expected([3n,5n],3);
assert.deepEqual(exposure(eye),third);
assert.equal(third.length,8714);
assert.deepEqual(last(third,192),{port:192,age:191,work:115});
assert.deepEqual(last(second,128),{port:128,age:80,work:0});
assert.deepEqual(second.find(a=>a.port===192&&a.age===102),{port:192,age:102,work:52});
const short=[first,second,third,expected([3n,5n],4)].map(rows=>{
  const {age,work}=last(rows.filter(r=>r.age<=96),192);
  return [age,work,(age-work)/2];
});
assert.deepEqual(short,[[90,36,27],[94,48,23],[95,55,20],[96,60,18]]);

// The outbound pulse at the fourth knock can still be travelling at
// the next knock. Compare current serials with the independent ledger,
// alternating whether they request receipts. Old mail has no place in
// these prefixes, even if an earlier serial requested a different mode.
for(let number=4;number<=12;number++){
  const ledger=expected([3n,5n],number);
  const receipt=number%2===0;
  const want=receipt?ledger:ledger.map(({port,age})=>({port,age}));
  const got=exposure(eye,receipt);
  assert.deepEqual(got,want);
  if(number===4)assert.deepEqual(last(got,192),{port:192,age:191,work:125});
  assert.equal(eye.read().number,number);
  if(receipt)for(const r of got){
    const h=(r.age-r.work)/2;
    assert.ok(Number.isInteger(h)&&h>=1&&h<=40);
  }
}
const control=Wells.make({feedback:false});
assert.deepEqual(exposure(control),first);
assert.deepEqual(exposure(control),first);
assert.deepEqual(exposure(Wells.make()),first); // No shared world state.

function seated(a,b){
  const n=a+b;
  return Paper.call(Paper.write(Paper.place(Paper.blank(),n,500),[a,b],500)).field;
}
const guestA=seated(3n,2n),guestB=seated(2n,3n);
assert.deepEqual(guestA.tables[0].guest,[3n,5n]);
assert.deepEqual(guestB.tables[0].guest,[5n,3n]);
function localPrefix(field,receipts){
  const e=Wells.make({field});
  e.knock({receipts});
  for(let k=0;k<4;k++)e.step();
  return e.read().arrivals.filter(r=>r.port===43);
}
assert.deepEqual(localPrefix(guestA,false),[{port:43,age:4}]);
assert.deepEqual(localPrefix(guestB,false),[{port:43,age:4}]);
assert.deepEqual(localPrefix(guestA,true),[{port:43,age:4,work:0}]);
assert.deepEqual(localPrefix(guestB,true),[{port:43,age:4,work:2}]);
assert.deepEqual(exposure(Wells.make({field:guestB})),expected([5n,3n],1));
// A fresh traveller goes through one genuine Swirl move at installation.
const fresh=Paper.write(Paper.blank(),[2n,3n],500);
assert.deepEqual(exposure(Wells.make({field:fresh})),expected([5n,3n],1));
const big=10n**100n;
assert.deepEqual(exposure(Wells.make({field:Paper.write(Paper.blank(),[big,big+1n],500)})),
  expected([2n*big+1n,big+1n],1));
assert.throws(()=>Wells.make({field:Paper.blank()}),/Choose an unequal/);
assert.throws(()=>Wells.make({field:{queue:[{pair:[3n,3n]}],tables:[]}}),/Choose an unequal/);
assert.throws(()=>Wells.make({field:{queue:[{pair:[10n**1024n,1n]}],tables:[]}}),/1,024/);
console.log('Local echo prefixes, shutters, receipts, feedback, stale mail and Freehand setup checked.');
