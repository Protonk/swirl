// Compare browser machines with the Lean replay. Uncut runs in Python.
// The Thirteen drawing has a narrower domain than the general table.
'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const rules = require('../site/slips.js');
const Busy = require('../figures/busy/paper.js');
const Nine = require('../figures/nine/paper.js');
const Listener = require('../figures/return-road/listen.js');
const Occasion = require('../figures/occasion/press.js');
const Fourth = require('../figures/fourth/walk.js');
const Appointment = require('../figures/appointment/reader.js');
const Corners = require('../figures/return-road/corners.js');
const rings = require('../figures/five-returns/roads.js').nineRings();
const road = Corners.opposite(rings,0,1);
const Flight = require('../site/glider/flight.js');
const Paper = require('../site/freehand/field.js');
const Bottle = require('../figures/ant-sky/freehand/bottle.js');
const Thirteen = require('../site/thirteen/road.js');
const pair = a => a.map(BigInt);
const numbers = value => JSON.parse(JSON.stringify(value, (_,x) => typeof x==='bigint' ? Number(x) : x));
const project = f => [f.table, f.seated, f.queue];
function checkPaper([tables,queue],expected) {
  let field = {
    tables:tables.map(([n,g])=>({n:BigInt(n),guest:g && pair(g),lane:500})),
    queue:queue.map(p=>({pair:pair(p),lane:500}))
  };
  const film=Bottle.record(field,{alignment:'meeting'}), steps=[];
  assert.equal(film.frame(0).note,false);
  for(let k=1;k<=8;k++){
    const next=Paper.call(field);
    if(!next)break;
    field=next.field;
    const state=[field.tables.map(t=>[t.n,t.guest]),field.queue.map(p=>p.pair)];
    steps.push([[next.word,Boolean(next.seat),state],film.frame(k*film.stride).note]);
  }
  assert.deepEqual(numbers(steps),expected);
}
function checkTrace(rule,turned,expected) {
  if (rule === 'uncut') return;
  let state = Flight.opening(turned);
  const output = [];
  const tables = new Map([[13,null]]),queue = numbers(state.queue);
  for (let n=0;n<8;n++) {
    if (rule === 'glider') {
      if (!state.queue.length) break;
      const {word,after} = Flight.move(state);
      state = after;
      output.push([word,project(after)]);
    } else {
      if (!queue.length) break;
      const s = queue.shift();
      queue.push(...Thirteen.arrive(tables,s));
      const [table,seated] = tables.entries().next().value || [null,null];
      output.push([s[0]+s[1],[table,seated,queue.slice()]]);
    }
  }
  assert.deepEqual(numbers(output),expected);
}

for (const line of fs.readFileSync(0,'utf8').trim().split('\n')) {
  const [kind,...args] = JSON.parse(line);
  if (kind==='nine') {
    const [stock,stepped,...expected]=args;
    const d=Nine.trio([0,1],stepped,stock);
    assert.deepEqual([d.intermediate,d.afterFirst,d.final,rules.move(d.final)],expected);
  } else if (kind==='spare') {
    const [slip,order,...expected]=args;
    const {final}=Nine.spare(slip,order);
    assert.deepEqual([final,Nine.listen(final,2)],expected);
  } else if (kind==='paper') checkPaper(...args);
  else if (kind==='move') {
    const [s,after,joined] = args;
    assert.deepEqual(Busy.move(s)?.pair ?? null,after);
    assert.deepEqual(Busy.join(s,s.slice().reverse()).pair,joined);
    assert.deepEqual(numbers(rules.move(pair(s))),after);
  } else if (kind==='underway') {
    // Replay the arithmetic along the supplied path. The complete
    // asynchronous machine, including admission, is checked in Python.
    const [inputs,firstStays,stock]=args;
    const [one,two,worker,start,seed,lead,helper]=inputs.map(pair);
    const a=rules.move(one), b=rules.move(two), u=rules.move(worker);
    const walking=rules.move(start), bridge=rules.move(seed);
    if (stock.length===7) {
      assert.deepEqual(numbers([a,b,u,walking,bridge,lead,helper]),stock);
    } else {
      const resident=rules.move(rules.join(u,bridge));
      const traveller=rules.join(rules.join(a,b),walking);
      const first=rules.move(lead);
      const seated=firstStays ? first : rules.move(first);
      const sent=firstStays ? rules.move(helper) : helper;
      assert.deepEqual(numbers([rules.join(resident,seated),
        rules.move(rules.join(traveller,sent))]),stock);
    }
  } else if (kind==='together') {
    const [a,b,i,j,joined,after]=args;
    let u=pair(a), v=pair(b);
    for (let k=0;k<i;k++) u=rules.move(u);
    for (let k=0;k<j;k++) v=rules.move(v);
    const result=rules.join(u,v);
    assert.deepEqual(numbers(result),joined);
    assert.deepEqual(numbers(rules.move(result)),after);
  } else if (kind==='back') {
    const [,,left,right]=args;
    assert.ok(rules.move(rules.join(pair(left),pair(right))));
  } else if (kind==='mirrors') {
    const [j,t,agree,result]=args;
    const u=rules.move(pair(j));
    assert.deepEqual(agree && u ? [[numbers(u),null],t] : null,result);
  } else if (kind==='room' || kind==='side') {
    const [[left,right],visitor,offer,across]=args;
    if (offer) {
      assert.deepEqual(numbers(rules.move(pair(visitor))),offer[1] || offer[0][1]);
      if (!offer[0][0]) assert.deepEqual(numbers(rules.join(pair(left),pair(right))),offer[0][1]);
    }
    if (across) assert.deepEqual(numbers(rules.move(pair(right))),across[1][0]);
  } else if (kind==='grip') {
    // The fitting runs in Python. Check each actual addition here.
    const [,inputs,history]=args;
    inputs.forEach((s,i)=>{
      const delivery=history[i][1];
      assert.deepEqual(numbers(rules.move(pair(s))),delivery && delivery[1]);
    });
  } else if (kind==='carry') {
    const [home,away,crossed,delivery,calls,answer]=args;
    const carry=s=>Corners.carry(rings,road,s,crossed?null:1);
    assert.deepEqual(rules.join(home,carry(rules.move(away))),delivery);
    const ear=Listener.start(home,away,carry);
    const x=ear.move();
    ear.join();
    const y=ear.move();
    const words=y===null?[x]:[x,y,ear.move()];
    assert.deepEqual(words.length===3?words:null,calls);
    assert.equal(Listener.read(words,home[0]===away[0]),answer);
  } else if (kind==='reader') {
    // The receiver lives in swirl/dido.py, compared in check.py.
    continue;
  } else if (kind==='receipt') {
    // Only the arithmetic runs in JS. The local custody test is in Python.
    const [right,joint,...expected]=args;
    const payment=rules.join([34,21],right?[12,6]:[60,6]);
    const s=rules.join(joint?[51,89]:[30,55],payment);
    const t=rules.move(s), u=rules.move(t);
    const odd=slip=>(slip[0]+slip[1])%2===1;
    assert.deepEqual([s,odd(s),t,odd(t),u],expected);
  } else if (kind==='discovery') {
    const [offer,ready,spare,returned,answers,joined]=args;
    const p=[34,21], q=[55,30];
    const odd=s=>Math.max(...s)%2===1;
    const first=odd(offer);
    assert.deepEqual(rules.join(offer,first?p:rules.join(p,q)),ready);
    assert.deepEqual(first?q:null,spare);
    assert.deepEqual(rules.move(ready),returned);
    assert.deepEqual([first,odd(returned)],answers);
    assert.equal(first && odd(returned),joined);
  } else if (kind==='hand') {
    const [name,,slip,expected]=args;
    const page=fs.readFileSync(__dirname+'/../site/appointment/index.html','utf8');
    const packets=JSON.parse(page.match(/id="deliveries">([^<]+)<\/script>/)[1]);
    assert.deepEqual(packets[name],slip);
    const step=Appointment.take(packets[name]);
    assert.deepEqual(Array.from({length:24},step),expected);
  } else if (kind==='renew') {
    const [opening,expected]=args;
    const hand=Fourth.traveller(pair(opening));
    const actual=Array.from({length:53},()=>{
      assert.ok(hand.step());
      const {offered,turned}=hand.see();
      return [offered,turned];
    });
    assert.deepEqual(actual,expected);
  } else if (kind==='occasion') {
    const [a,b,x,y,,,expected]=args;
    const machine=Occasion.press();
    machine.offer('a',pair(a));
    machine.offer('spareB',Occasion.supply.spareB);
    machine.offer('b',pair(b));
    machine.send('bOut');
    machine.offer('spareA',Occasion.supply.spareA);
    machine.send('aOut');
    const road=machine.take();
    assert.deepEqual(numbers(road),expected);
    const hear=Occasion.reader(road);
    const first=hear();
    assert.equal(first.answer ?? hear().answer,x===y);
  } else if (kind==='cuts') {
    const [e,y,legal,gate,three,two] = args;
    const n=BigInt(e),m=BigInt(y);
    assert.equal(rules.admissible(n,m),legal);
    assert.equal(rules.thirteenGate(e,y),gate);
    assert.deepEqual(rules.thirteenPieces(e,y),three);
    assert.deepEqual(numbers(rules.gliderPieces(n,m)),two);
    for(const s of [[e,y],[y,e]]) {
      const read=()=>Paper.unpack('#1/'+e+'.500.'+s.join('.')+'//6,1').field.tables[0].guest;
      if(legal)assert.deepEqual(read(),pair(s));
      else assert.throws(read,/unreadable/);
    }
  } else if (kind==='meet') {
    const [e,first,slip,[uncut,three,two]] = args;
    const field={table:BigInt(e),seated:pair(first),queue:[pair(slip)]};
    assert.deepEqual(numbers(project(Flight.move(field).after)),two);
    const map = new Map([[e,first]]);
    const arrival = ()=>Thirteen.arrive(map,slip);
    if (uncut[0]!==null && three[0]!==e) {
      assert.throws(arrival,/Outside the cut rule/);
    } else {
      const out = arrival();
      const [address,guest] = map.entries().next().value || [null,null];
      assert.deepEqual([address,guest,out],three);
    }
  } else if (kind==='trace') checkTrace(...args);
  else if (kind==='note') {
    const [w,k,i,result]=args;
    assert.equal(rules.admits(BigInt(w),k,13n,21n,i),result);
  } else throw Error(kind);
}
