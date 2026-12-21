// Offline. The player calls the same table as Glider with an arbitrary queue.
const assert = require('node:assert/strict');
const Flight = require('../site/glider/flight.js');
const P = require('../site/freehand/field.js');
const R = require('../site/freehand/ruler.js');
const table = (f,n=13n,x=500) => P.place(f,n,x);
const stroke = (f,ns,x=500) => {
  const path=[];
  for (const n of ns) P.extend(path,n);
  return P.write(f,path,x);
};
const slips = f=>f.queue.map(p=>p.pair);
const calls = (f,n)=>{
  while (n-->0) f=P.call(f).field;
  return f;
};
const saved = f=>P.unpack(P.pack(f)).field;

const start=table(P.blank());
const both=stroke(start,[5n,5n,4n,3n,3n,4n,5n]);
assert.deepEqual(slips(both),[[5n,3n],[3n,5n]]);
assert.deepEqual(start,table(P.blank()));
assert.deepEqual(P.draft([5n],500).pieces,[]);
assert.equal(P.write(start,[5n],500),start);
assert.deepEqual(P.relocate(P.blank(),start.tables[0],21n,90),table(P.blank(),21n,90));
// A triangle supplies a sum for the last stretch only. The same pure
// draft is used for the visible pencil and the released pieces.
for (const [path,target,expected,aimed] of [
  [[5n,13n],13n,[[5n,8n]],true],
  [[8n,13n],13n,[[8n,5n]],true],
  [[8n,13n],null,[[8n,13n]],false],
  [[5n,8n,3n,13n],13n,[[5n,8n],[8n,3n],[3n,10n]],true],
  [[5n,13n],11n,[[5n,6n]],true],
  [[8n],9n,[[8n,1n]],true],
  [[5n,10n],10n,[[5n,10n]],false],
  [[13n,8n],8n,[[13n,8n]],false],
]) {
  const copy=path.slice();
  const draft=P.draft(path,500,target);
  assert.equal(draft.aimed,aimed);
  assert.deepEqual(draft.pieces.map(p=>p.pair),expected);
  assert.deepEqual(P.write(P.blank(),path,500,target).queue,draft.pieces);
  assert.deepEqual(path,copy);
}
for (const turned of [false,true]) {
  const other=both.queue[1];
  let field=turned ? P.release(P.lift(both,other),other,20,true) : both;
  let f=Flight.opening(turned);
  for (let i=0;i<512;i++) {
    const one=Flight.move(f), many=P.call(field);
    assert.equal(one.word,many.word);
    f=one.after;
    field=many.field;
    assert.deepEqual(field.tables.map(t=>[t.n,t.guest]),f.table ? [[f.table,f.seated]] : []);
    assert.deepEqual(slips(field),f.queue);
    assert.deepEqual(saved(field),field);
  }
}

// The same half of a glider can be finished on another sheet. No move
// occurs during the wait, however long it lasts.
const half=calls(stroke(start,[5n,8n],20),1);
assert.deepEqual(calls(P.write(start,[5n,13n],20,13n),1),half);
assert.equal(P.call(half),null);
assert.equal(P.pack(half),'#1/13.500.13.8//6,1');
const here=calls(stroke(saved(half),[8n,5n],990),1);
assert.deepEqual(calls(P.write(saved(half),[8n,13n],990,13n),1),here);
assert.deepEqual(here,calls(both,4));
assert.deepEqual(slips(calls(stroke(half,[5n,8n]),1)),[[39n,29n]]);
// Opposite sides alone are not enough. The column sums must agree.
assert.deepEqual(slips(calls(stroke(half,[9n,4n]),1)),[[35n,34n]]);

// A newcomer at an occupied address goes to the back, even when the
// newcomer was just made by a cut. Test both table orders after lifting.
const two=table(here,21n,90);
assert.deepEqual(two.tables.map(t=>t.lane),[500,90]);
const occupied=two.tables[0], held=P.lift(two,occupied);
const returned=P.release(held,occupied,700);
assert.deepEqual(returned.tables.map(t=>t.lane),[90,700]);
assert.equal(calls(returned,3).tables[0].guest[0],21n);
const ahead=table(half,21n,2);
const arrived=calls(stroke(ahead,[8n,5n]),1);
assert.deepEqual(arrived.tables.map(t=>t.lane),[2,500]);
const later=calls(arrived,4);
assert.deepEqual(later.tables.map(t=>[t.n,t.lane]),[[21n,500],[34n,2]]);
assert.deepEqual(later,saved(later));
const firstGuest=half.tables[0];
const empty=P.lift(half,firstGuest);
assert.deepEqual(empty,P.blank());
assert.deepEqual(P.release(empty,firstGuest,500),half);
assert.deepEqual(P.relocate(empty,firstGuest,21n,90).tables,[{...firstGuest,lane:90}]);
const identical=stroke(stroke(P.blank(),[3n,5n]),[3n,5n]);
assert.equal(P.lift(identical,identical.queue[0]).queue[0],identical.queue[1]);

// Cancelling simultaneous holds should be independent of cancellation
// order until a call has actually occurred.
for (const order of [[0,1],[1,0]]) {
  const holds=new P.Holds();
  let f=holds.take(two,two.tables[0]);
  f=holds.take(f,two.tables[1]);
  f=table(f,21n,900);
  for (const i of order) f=holds.cancel(f,two.tables[i]);
  assert.deepEqual(f,table(two,21n,900));
}
const holds=new P.Holds();
const lifted=holds.take(both,both.queue[0]);
const moved=calls(lifted,1);
holds.forget();
assert.deepEqual(slips(holds.cancel(moved,both.queue[0])),[[8n,5n],[5n,3n]]);
const unusual=P.unpack('#1/13.30,13.50.13.8/8.5.150/6,1').field;
assert.deepEqual(saved(unusual),unusual);
assert.deepEqual(calls(unusual,1).tables.map(t=>t.guest),[[8n,13n],[13n,8n]]);

// For every split of e into two unequal positive entries, vary the
// unchanged entries of both guests and compare to column addition.
for (let e=3n;e<=32n;e++) {
  for (let y=e/2n+1n;y<e;y++) {
    for (let z=e/2n+1n;z<e;z++) {
      const f=stroke(stroke(table(P.blank(),e),[e-y,y]),[z,e-z]);
      const g=calls(f,2);
      if (y===z) {
        assert.equal(g.tables[0].n,e+y);
        assert.deepEqual(slips(g),[[y,e-y],[e-y,y]]);
      } else {
        assert.deepEqual(g.tables,[]);
        assert.deepEqual(slips(g),[[2n*e+z,2n*e+y]]);
      }
    }
  }
}
for (const hash of ['#2///6,1','#1///2,NaN','#1///Infinity,1','#1///6,0',
                    '#1/13.500.8.12//6,1','#1/13.500.13.6//6,1',
                    '#1/0.3//6,1','#1//1.1.0/6,1','#1//1.2.1001/6,1',
                    '#1/1.3.1//6,1','#1//2.3/6,1','#1///0x6,1','#1/'+'9'.repeat(65536)]) {
  assert.throws(()=>P.unpack(hash));
}
const room=65536-'#1//.2.0/6,1'.length;
const longest='#1//'+'1'.repeat(room)+'.2.0/6,1';
const last=P.unpack(longest).field;
assert.equal(P.pack(last),longest);
assert.throws(()=>P.pack(table(last)),/Too much/);
const huge=10n**80n;
assert.deepEqual(saved(stroke(P.blank(),[huge,huge+1n])),stroke(P.blank(),[huge,huge+1n]));
assert.deepEqual(slips(calls(stroke(P.blank(),[huge,huge+1n]),1)),[[2n*huge+1n,huge+1n]]);
console.log('Freehand matches both flights, waiting guests, stacked tables, unequal cuts and exact links.');

for (let i=2;i<2048;i++) assert.equal(R.rank(R.fib(i)[0]),i);
for (const h of [1,32,49,97,197,430,680,950]) {
  for (let k=20;k<220;k+=3) {
    for (const zoom of [.25,.5,1,1.5,3,24,128,1024]) {
      const v=R.fit({centre:k/10,zoom},h);
      const marks=R.marks(v,h);
      assert.ok(marks.length);
      marks.forEach((m,i)=>{
        assert.equal(R.nearest(marks,m.y).n,m.n);
        assert.equal(R.rank(m.n),m.index);
        if (i) assert.ok(m.n>marks[i-1].n && m.y<marks[i-1].y);
      });
    }
  }
}
const magnified=R.move(P.home(),700,350,350,3.2);
assert.ok(R.marks(magnified,700).some(m=>m.n===11n));
assert.equal(R.y(magnified,700,R.rank(8n)),350);
console.log('The ruler keeps writable marks when panned or magnified.');
