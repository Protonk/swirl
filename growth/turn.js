/* The traveller's version. Words are made of (road, phase) stops, with
   zero-based road numbers. No exit table or drawing enters a knock. */
"use strict";
const Turn = (() => {
  const delays = [3,3,2,2,2,2,2], phases = [4,1,0,0,0,0,0];
  const period = 336, end = 3*period;
  const mod = (n,base) => (n%base+base)%base;
  const house = ([i,p]) => p===0 ? i : p===delays[i] ? (i+1)%7 : -1;

  function invite(through) {
    const guests = phases.map((_,i)=>i);
    const words = phases.map((start,i) => Array.from({length:2*delays[i]},
      (_,j)=>[i,(start+j)%(2*delays[i])]));
    if (through) {
      // Join the two shuttles at house 3. Exchange the three stops
      // following each entrance and the invitation at the end.
      const left = words[1].splice(3), right = words[2].splice(1);
      words[1].push(...right); words[2].push(...left);
      guests[1] = 2; guests[2] = 1;
    }
    return {words,guests};
  }

  function knock(post,hold=false) {
    const {words,guests} = post;
    const next = new Array(7), visitors = Array.from({length:7},()=>[]);
    for (const [i,g] of guests.entries()) {
      const first = words[i][0];
      next[g] = [...words[g].slice(1),first];
      const site = house(first);
      if (site!==-1) visitors[site].push(i);
    }
    if (!hold) for (const pair of visitors) {
      if (pair.length!==2) continue;
      const [a,b] = pair;
      [guests[a],guests[b]] = [guests[b],guests[a]];
    }
    post.words = next;
  }

  // Read out a map for the investigator only. At each house compare the
  // outgoing road with the one that brought the visitor to the entrance.
  function frame({words,guests}) {
    let through=0, lamps=0, meetings=0;
    const places = words.map(w=>w[0]), sites = places.map(house);
    sites.forEach((site,i)=>{
      if (site===-1) return;
      lamps |= 1<<site;
      if (sites.indexOf(site)!==sites.lastIndexOf(site)) meetings |= 1<<i;
    });
    guests.forEach((g,host)=>{
      const word=words[g];
      word.forEach(([i,p],j)=>{
        const next = word[j+1] || places[host];
        if (p===0 && next[0]!==i) through |= 1<<i;
      });
    });
    return {places,through,lamps,meetings,sites};
  }

  // Unwrap each short hop, in sixths of a house spacing.
  function lifted([i,p]) {
    const d=delays[i];
    return 6*i+Math.min(p,2*d-p)*(6/d);
  }

  function play(through,freeze=null) {
    const post=invite(through), film=[];
    const origins=post.words.map(word=>lifted(word[0]));
    const current=Array(7).fill(0);
    let height=origins;
    for (let t=0;t<=end;t++) {
      const f=frame(post);
      height=f.places.map((s,i)=>height[i]+mod(lifted(s)-height[i]+21,42)-21);
      f.height=height;
      f.current=current.slice();
      film.push(f);
      for (const [i,p] of f.places) current[i]+=Number(p===delays[i])-Number(p===0);
      knock(post,freeze!==null && t>=freeze);
    }
    return film;
  }

  function look(film,home,t,count,stride) {
    let word="";
    for(let k=0;k<count;k++) {
      word+=(film[(t+k)%period].lamps>>mod(home+k*stride,7)) & 1;
    }
    return word;
  }

  // Each possible start contributes one word to the reference collection.
  function school(films,moving) {
    const starts=[];
    films.forEach((film,side)=>{
      for(let t=0;t<period;t++) {
        for(let h=moving?0:1;h<(moving?7:2);h++) {
          starts.push({side,t,h,word:look(film,h,t,moving?46:period,+moving)});
        }
      }
    });
    return starts;
  }

  function penny(film,appointment,line=false) {
    // Height 6 is Dido's own house 2. Height 48 is its next copy.
    const home=f=>line?f.height[2]===6:f.sites[2]===1;
    const stamps=[];
    for (let t=0;t<period;t++) if (home(film[t])) stamps.push(t);
    const start=stamps[appointment];
    const visits=[0];
    let flips=0, returns=0;
    const counts=[0], steps=[0];
    for(let t=start;returns<25;t++) {
      if (film[t%period].meetings & 4) flips++;
      if (home(film[(t+1)%period])) {
        visits.push(t+1-start);
        returns++;
      }
      counts.push(flips); steps.push(returns);
    }
    return {start,counts,steps,visits};
  }

  function appointments(read) {
    const first=read(1);
    const second=read(first?15:6);
    return read(first?(second?16:25):(second?11:16));
  }

  return {play,look,school,penny,appointments,period,end,delays,mod};
})();
if (typeof module!=="undefined") module.exports=Turn;
