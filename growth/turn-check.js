/* Offline fixture for python3 -m growth.check. Run the player's own rules. */
"use strict";
const assert=require("node:assert/strict");
const Turn=require("./turn.js");
const {period,end}=Turn;
const films=[Turn.play(false),Turn.play(true)];
for (const [side,film] of films.entries()) {
  const sign=side?-1:1;
  for (const t of [336,672,1008]) {
    assert.deepEqual(film[t].current,Array(7).fill(sign*t/period));
    assert.equal(film[t].through,film[0].through);
  }
  assert.deepEqual(film[end].places,film[0].places);
  const start=side?186:104, seal=side?4:5;
  const stopped=Turn.play(!!side,start);
  const first=stopped[start], second=stopped[start+16], third=stopped[start+32];
  assert.equal(first.sites[seal],second.sites[seal]);
  assert.notDeepEqual(first.places[seal],second.places[seal]);
  assert.equal(second.height[seal]-first.height[seal],-sign*42);
  assert.deepEqual(first.places,third.places);
  assert.deepEqual(film[end].height.map((y,i)=>(y-film[0].height[i])/42),
                   [-3,-3,0,0,3,3,3].map(x=>x?sign*x:0));
  for(const line of [false,true]) {
    const count=line?10:16;
    for(let start=0;start<count;start++) {
      const test=Turn.penny(film,start,line);
      assert.equal(test.steps[period],count);
      assert.equal(test.counts[period],side?61:70);
      assert.equal(test.visits[count],period);
      const dates=[];
      assert.equal(Turn.appointments(n=>{
        dates.push(n);
        return test.counts[test.visits[n]]%2;
      }),side);
      assert.equal(dates.length,3);
      assert.ok(dates[0]<dates[1] && dates[1]<dates[2] && dates[2]<=25);
    }
  }
  for(const t of [0,35,103,336,431,672]) {
    const held=Turn.play(!!side,t);
    assert.deepEqual(held.slice(0,t+1),film.slice(0,t+1));
    for(const f of held.slice(t)) {
      assert.equal(f.through,held[t].through);
      // Each frozen traveller is confined to at most one village.
      f.height.forEach((y,i)=>assert.ok(Math.abs(y-held[t].height[i])<=42));
    }
  }
}
const moving=Turn.school(films,true);
assert.equal(new Set(moving.map(r=>r.word)).size,4704);
const [a,b]=films.map((f,i)=>Turn.look(f,0,i?321:245,46,1));
assert.equal(a.slice(0,45),b.slice(0,45));
assert.notEqual(a,b);
assert.equal(Turn.look(films[0],1,0,336,0),Turn.look(films[1],1,82,336,0));
console.log(JSON.stringify(films.map(f=>f.map(r=>[r.places,r.through,r.lamps,r.meetings]))));
