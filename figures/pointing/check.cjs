const assert=require('node:assert/strict');
const AntSky=require('../ant-sky/road.js');
const Pointing=require('./post.js');

const sorted=pair=>pair.slice().sort((a,b)=>a-b);
const category=([a,b])=>a&&b?'both':a||b?'one':'dark';
const wrap=k=>((k%2048)+2048)%2048;
function floor(n,d){
  const q=n/d;
  return n<0n&&n%d!==0n?q-1n:q;
}
// Independent rational calculation. Form the unrounded compass reading
// first, then its nearest detector and position between the detector edges.
function sight(side,r,dido){
  const s=BigInt(side),radius=BigInt(r);
  const n=dido?149n*radius-256n*s:64n*s,d=dido?4n*radius:radius;
  const slot=floor(2n*n+d,2n*d);
  const remainder=2n*n-(2n*slot-1n)*d;
  return {mark:Number((slot%256n+256n)%256n),remainder,denominator:2n*d};
}
function instrument(){
  return {counts:new Uint16Array(256),
    sections:Array.from({length:3},()=>Array.from({length:256},()=>[0,0]))};
}
const cuts=[[1n,3n],[2n,3n],[1n,2n]];
const book=Array.from({length:2048},(_,k)=>{
  const alice=instrument(),dido=instrument();
  const row=AntSky.look(k,(m,id,side,r)=>{
    for(const [eye,reflected] of [[alice,false],[dido,true]]){
      const {mark,remainder,denominator}=sight(side,r,reflected);
      if(!reflected)assert.equal(mark,m);
      assert.ok(remainder>=0n&&remainder<denominator);
      eye.counts[mark]++;
      cuts.forEach(([n,d],i)=>eye.sections[i][mark][+(remainder*d>=denominator*n)]++);
    }
  });
  assert.deepEqual(alice.counts,row);
  assert.equal(alice.counts.reduce((a,b)=>a+b),dido.counts.reduce((a,b)=>a+b));
  return {alice,dido};
});
function key(row,mark,neighbours){
  return row[mark]+(neighbours?'|'+sorted([row[(mark+255)%256],row[(mark+1)%256]]).join(','):'');
}
function matches(start,mark,neighbours){
  const alice=book[start].alice.counts,dido=book[wrap(start+2)].dido.counts;
  const description=key(alice,mark,neighbours);
  return Array.from({length:256},(_,j)=>j).filter(j=>key(dido,j,neighbours)===description);
}
const tally={unique:0,lost:0,which:0,agree:0,error:0};
const forecasts={letter:0,local:0,letterOnly:0,lateLetter:0,kept:0,refreshed:0,repairs:0,spoils:0};
for(let start=0;start<2048;start++){
  const alice=book[start].alice.counts;
  const dido=book[wrap(start+2)].dido;
  const later=book[wrap(start+3)].alice;
  for(const neighbours of [false,true]){
    const lookup=new Map();
    for(let j=0;j<256;j++){
      if(!dido.counts[j])continue;
      const description=key(dido.counts,j,neighbours);
      const list=lookup.get(description)??[];
      list.push(j);lookup.set(description,list);
    }
    for(let mark=0;mark<256;mark++){
      if(!alice[mark])continue;
      const candidates=lookup.get(key(alice,mark,neighbours))??[];
      if(candidates.length!==1){
        tally[candidates.length?'which':'lost']++;
        continue;
      }
      tally.unique++;
      for(let blade=0;blade<2;blade++){
        const from=dido.sections[blade][candidates[0]],to=later.sections[blade][mark];
        tally[category(from)===category(to)?'agree':'error']++;
        const now=Pointing.forecasts(sorted(from),book[wrap(start+2)].alice.counts[mark]);
        const delayed=Pointing.forecasts(sorted(from),later.counts[mark]);
        const observed=category(to),late=category(book[wrap(start+4)].alice.sections[blade][mark]);
        forecasts.letter+=now.letter===observed;
        forecasts.local+=now.local===observed;
        forecasts.letterOnly+=now.letter===observed&&now.local!==observed;
        forecasts.lateLetter+=delayed.letter===late;
        forecasts.kept+=now.local===late;
        forecasts.refreshed+=delayed.local===late;
        forecasts.repairs+=delayed.local===late&&now.local!==late;
        forecasts.spoils+=delayed.local!==late&&now.local===late;
      }
    }
  }
}
assert.deepEqual(tally,{unique:25224,lost:42410,which:192758,agree:34936,error:15512});
assert.deepEqual(forecasts,{letter:34936,local:41546,letterOnly:2628,lateLetter:33394,
  kept:39818,refreshed:41800,repairs:3292,spoils:1310});

function publicQuestion(start,mark,neighbours,blade){
  const eye=Pointing.make({start,blade});
  const first=eye.read();
  assert.deepEqual(first.counts,Array.from(book[start].alice.counts));
  assert.equal(eye.ask(mark,{neighbours}),true);
  const sent=eye.read();
  assert.equal(sent.stage,'waiting');
  assert.equal(sent.custody,'away');
  assert.equal(sent.reply,null);
  assert.equal(eye.ask(mark),false);
  assert.equal(eye.fit(),false);
  assert.equal(eye.predictWithRules(),false);
  assert.equal(eye.returnSplitter(),false);
  eye.step();
  const transit=eye.read();
  assert.equal(transit.age,1);
  assert.equal(transit.stage,'waiting');
  assert.equal(transit.custody,'away');
  assert.equal(transit.reply,null);
  assert.deepEqual(transit.record,sent.record);
  assert.deepEqual(transit.counts,Array.from(book[wrap(start+1)].alice.counts));
  eye.step();
  const delivered=eye.read();
  assert.equal(delivered.age,2);
  assert.deepEqual(delivered.counts,Array.from(book[wrap(start+2)].alice.counts));
  return {eye,first,sent,transit,delivered};
}
function verify(start,mark,neighbours,blade){
  const index=['third','two-thirds','half'].indexOf(blade);
  const {eye,delivered}=publicQuestion(start,mark,neighbours,blade);
  const candidates=matches(start,mark,neighbours);
  if(candidates.length!==1){
    assert.deepEqual(delivered.reply,{kind:candidates.length?'which':'lost',matches:candidates.length,age:2});
    assert.equal(delivered.stage,'ready');
    assert.equal(delivered.custody,'dido');
    return;
  }
  const reply=sorted(book[wrap(start+2)].dido.sections[index][candidates[0]]);
  assert.deepEqual(delivered.reply,{kind:'unique',sections:reply,age:2});
  assert.equal(delivered.stage,'borrowed');
  assert.equal(delivered.custody,'alice');
  assert.equal(eye.ask(mark),false);
  assert.equal(eye.fit(),false);
  const predicted=category(reply);
  assert.equal(eye.predict(predicted),true);
  assert.equal(eye.predict('dark'),false);
  assert.equal(eye.fit(),true);
  assert.equal(eye.read().check,null);
  assert.equal(eye.returnSplitter(),false);
  eye.step();
  const sections=book[wrap(start+3)].alice.sections[index][mark];
  const observed=category(sections);
  assert.deepEqual(eye.read().check,{mark,age:3,sections,predicted,observed,
    agrees:predicted===observed,exact:sorted(sections).join()===reply.join(),didoAgrees:predicted===observed});
  assert.equal(eye.read().stage,'checked');
  assert.equal(eye.returnSplitter(),true);
  assert.equal(eye.read().stage,'returning');
  assert.equal(eye.ask(mark),false);
  eye.step();
  assert.equal(eye.read().stage,'ready');
  assert.equal(eye.read().custody,'dido');
  assert.equal(eye.read().check.age,3);
  assert.ok(eye.read().record.some(e=>e.type==='return'&&e.used));
}
// Run the public machine for all lit marks in the first sixteen starting
// places, both description modes and both asymmetric blades. The book
// above separately checks every fresh start over the full closed road.
for(let start=0;start<16;start++)
  for(let mark=0;mark<256;mark++)
    if(book[start].alice.counts[mark])
      for(const neighbours of [false,true])
        for(const blade of ['third','two-thirds'])verify(start,mark,neighbours,blade);
verify(2047,74,true,'half');
verify(0,74,false,'half');

// Same question and different replies, each predicts the local check.
const different=['third','two-thirds'].map(blade=>publicQuestion(5,79,true,blade));
assert.deepEqual(different[0].sent,different[1].sent);
assert.deepEqual(different[0].transit,different[1].transit);
assert.deepEqual(different.map(run=>run.delivered.reply.sections),[[0,2],[1,1]]);
for(const {eye,delivered} of different){
  eye.predict(category(delivered.reply.sections));eye.fit();eye.step();
  assert.ok(eye.read().check.agrees);
}
assert.deepEqual(different.map(run=>run.eye.read().check.sections),[[0,2],[1,1]]);

// Same complete local public history, even after one definite prediction
// and fit, yet the next footfall gives incompatible answers.
const same=['third','two-thirds'].map(blade=>publicQuestion(0,77,true,blade));
for(const field of ['first','sent','transit','delivered'])assert.deepEqual(same[0][field],same[1][field]);
assert.deepEqual(same[0].delivered.reply.sections,[1,1]);
for(const {eye} of same){eye.predict('both');eye.fit()}
assert.deepEqual(same[0].eye.read(),same[1].eye.read());
for(const {eye} of same)eye.step();
assert.deepEqual(same.map(run=>run.eye.read().check.sections),[[1,1],[2,0]]);
assert.deepEqual(same.map(run=>run.eye.read().check.agrees),[true,false]);

// A prediction remains in Alice's notebook if the tool is returned
// unused. Waiting consumes a real new reading.
const unused=publicQuestion(0,77,true,'third').eye;
assert.equal(unused.predict('dark'),true);
unused.step();
assert.equal(unused.read().age,3);
assert.equal(unused.returnSplitter(),true);unused.step();
assert.equal(unused.read().check,null);
assert.deepEqual(unused.read().prediction,{value:'dark',age:2});
assert.ok(unused.read().record.some(e=>e.type==='return'&&!e.used));
const delayed=publicQuestion(0,77,true,'third').eye;
delayed.predict('both');delayed.step();delayed.fit();delayed.step();
assert.equal(delayed.read().check.age,4);
assert.deepEqual(delayed.read().check.sections,book[4].alice.sections[0][77]);

// Both rules commit on Alice's evidence. They spend one loan and one
// measurement together, even when they disagree. Waiting changes the
// forecast from the current sky. A later step cannot rewrite it.
for(const blade of ['third','two-thirds']){
  for(const wait of [0,1]){
    const {eye}=publicQuestion(2,170,true,blade);
    if(wait)eye.step();
    const rules={letter:'one',local:wait?'one':'dark',count:wait};
    assert.ok(eye.predictWithRules());
    assert.equal(eye.predictWithRules(),false);
    assert.equal(eye.predict('one'),false);
    assert.deepEqual(eye.read().prediction,{age:2+wait,rules});
    assert.ok(eye.fit());
    assert.equal(eye.read().check,null);
    eye.step();
    const result=eye.read();
    assert.equal(result.check.observed,wait?'dark':'one');
    assert.deepEqual(result.check.rules,rules);
    assert.deepEqual(result.record.map(e=>e.type),['ask','reply','predict','fit','check']);
    eye.step();
    assert.deepEqual(eye.read().check,result.check);
    assert.ok(eye.returnSplitter({question:true}));
    assert.deepEqual(eye.read().backQuestion,{age:4+wait,observed:result.check.observed});
  }
}

// The public record contains no instrument, bearing, hidden address or
// second observer's row. A copy cannot modify later observations.
const detached=same[0].eye.read();
assert.deepEqual(Object.keys(detached).sort(),
  ['age','backQuestion','backReply','check','counts','custody','prediction','question','record','reply','stage']);
detached.counts[77]=-1;
detached.reply.sections[0]=-1;
detached.record.length=0;
assert.equal(same[0].eye.read().reply.sections[0],1);
assert.ok(same[0].eye.read().record.length>0);
// Ask the same Dido to test the mark on her private note. The note
// never comes back to Alice. Two private blades give the same first
// exchange and Alice's same local check, but different return answers.
function checked(start,mark,neighbours,blade){
  const {eye,delivered}=publicQuestion(start,mark,neighbours,blade);
  assert.equal(eye.returnSplitter({question:true}),false);
  eye.predict(category(delivered.reply.sections));
  eye.fit();eye.step();
  return eye;
}
const returned=['third','two-thirds'].map(blade=>checked(2,170,true,blade));
assert.deepEqual(returned[0].read(),returned[1].read());
assert.deepEqual(returned[0].read().check.sections,[0,1]);
for(const eye of returned){
  assert.equal(eye.returnSplitter({question:true}),true);
  const outgoing=eye.read();
  assert.equal(outgoing.stage,'returning');
  assert.equal(outgoing.custody,'toDido');
  assert.deepEqual(outgoing.backQuestion,{age:3,observed:'one'});
  assert.equal(outgoing.backReply,null);
}
assert.deepEqual(returned[0].read(),returned[1].read());
for(let age=4;age<=5;age++){
  for(const eye of returned){
    assert.equal(eye.ask(170),false);
    assert.equal(eye.returnSplitter(),false);
    eye.step();
    const waiting=eye.read();
    assert.equal(waiting.age,age);
    assert.equal(waiting.stage,'waitingBack');
    assert.equal(waiting.custody,'dido');
    assert.equal(waiting.backReply,null);
    assert.ok(!waiting.record.some(e=>e.type==='backReply'));
  }
  assert.deepEqual(returned[0].read(),returned[1].read());
}
for(const eye of returned)eye.step();
assert.deepEqual(returned.map(eye=>eye.read().backReply),[
  {age:6,sections:[1,1],predicted:'one',observed:'both',agrees:false},
  {age:6,sections:[0,2],predicted:'one',observed:'one',agrees:true}
]);
for(const eye of returned){
  assert.equal(eye.read().stage,'ready');
  assert.equal(eye.read().custody,'dido');
  assert.equal(eye.read().record.at(-1).type,'backReply');
}
// One footfall of waiting at Alice after the first check changes the
// later measurement at Dido. No rewind or re-use of the old measurement.
const onTime=checked(0,77,true,'two-thirds');
const waited=checked(0,77,true,'two-thirds');
waited.step();
for(const eye of [onTime,waited]){
  eye.returnSplitter({question:true});
  eye.step();eye.step();eye.step();
}
assert.deepEqual(onTime.read().backReply,{age:6,sections:[1,2],predicted:'one',observed:'both',agrees:false});
assert.deepEqual(waited.read().backReply,{age:7,sections:[0,2],predicted:'one',observed:'one',agrees:true});
// Verify the recorded note and the later mark with an independent
// calculation for every unique case from the first four starting places.
for(let start=0;start<4;start++){
  for(let mark=0;mark<256;mark++){
    if(!book[start].alice.counts[mark])continue;
    for(const neighbours of [false,true]){
      const candidates=matches(start,mark,neighbours);
      if(candidates.length!==1)continue;
      for(const [index,blade] of ['third','two-thirds'].entries()){
        const eye=checked(start,mark,neighbours,blade);
        const predicted=eye.read().check.observed;
        eye.returnSplitter({question:true});eye.step();eye.step();eye.step();
        const sections=sorted(book[wrap(start+6)].dido.sections[index][candidates[0]]);
        const observed=category(sections);
        assert.deepEqual(eye.read().backReply,{age:6,sections,predicted,observed,agrees:predicted===observed});
      }
    }
  }
}
assert.throws(()=>Pointing.make({blade:'constructor'}),/aperture/);
assert.throws(()=>Pointing.make({start:2048}),/starting place/);
console.log('Pointing mail, exclusive aperture, exact cuts, paired histories and full-road finite census checked.');
console.log(tally);
