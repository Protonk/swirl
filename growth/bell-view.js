"use strict";
// This is an investigator's view. A reader receives the final comparison
// only when its six boxes have filled. The audit can inspect the whole run.
const bellView=(()=>{
  const {width,period,starts,length,measure,watch,census}=Exposures;
  const examples=[
    [[650,0,3],52,"Two bursts"],
    [[654,0,3],36,"One burst"],
    [[650,-1,-2],24,"Four arrivals"],
    [[-24,3,0],92,"Near home"],
    [[-231,2,-1],100,"Left strip"]
  ];
  const key=xyz=>xyz.join(",");
  const cache=[];
  const ring=$("ring"), select=$("junction");
  let post=0, phase=0, delay=0, after=0, data, tape, receipts, last;

  function init() {
    for(const [xyz,,label] of examples) select.add(new Option(label+" · "+coord(xyz),key(xyz)));
    strips(0).forEach((rows,i)=>{
      const group=document.createElement("optgroup");
      group.label=i?"Right strip":"Left strip";
      for(const {row:{xyz}} of rows) {
        if(!examples.some(([p])=>key(p)===key(xyz))) group.append(new Option(coord(xyz),key(xyz)));
      }
      select.append(group);
    });
    ring.value=13;
  }
  function records() {
    if(!cache[post]) {
      const rows=strips(post).flat();
      const reading=s=>measure(s.hits,END-s.row.first+1);
      const records=new Map(rows.map(s=>[key(s.row.xyz),reading(s)]));
      const scores=[0,1,2,3].map(d=>census(records.values(),d));
      const near=examples[3][0];
      records.set(key(near),reading(station(post,near)));
      cache[post]={records,scores};
    }
    return cache[post];
  }
  function lane(id,s,now) {
    const el=$(id),active=s>=0&&s<starts,done=active&&now>=s+width;
    el.querySelector(".caption span").textContent=active?
      (id==="closing"?"Closes at "+(s+width):"Opens at "+s):"Outside this run";
    const cells=el.querySelector(".cells");
    cells.replaceChildren();
    let count=0;
    for(let t=s;t<s+width;t++) {
      const seen=active&&t<now,lit=seen&&tape.bits[t];
      const box=document.createElement("span");
      if(lit) {box.className="lit"; count++;}
      box.textContent=!active?"–":seen?tape.bits[t]:"?";
      const note=document.createElement("small");
      note.textContent=active?t:"·";
      box.append(note);
      cells.append(box);
    }
    const receipt=el.querySelector(".receipt");
    receipt.textContent=!active?"No reading":!done?"Due at "+(s+width):
      count+" of 6 · "+(count>=3?"Flash":"Dark")+" at "+(s+width);
    receipt.classList.toggle("flash",done&&count>=3);
  }
  function render() {
    const b=phase+period*Number(ring.value);
    const pending=b+delay<starts;
    const now=after?(pending?b+delay+width:length):b;
    $("moment").lastElementChild.textContent=pending?"After Dido reports":"End of run";
    $("boundary").textContent=b;
    $("earlier").disabled=ring.value===ring.min;
    $("later").disabled=ring.value===ring.max;
    lane("closing",b-width,now);
    lane("opening",b+delay,now);
    const d=receipts.find(r=>r.date<=now);
    $("latched").parentElement.classList.toggle("heads",!!d);
    $("latched").textContent="At "+now+" · "+(d?"Heads since "+d.date+" · "+d.who+" saw mail on at least three knocks.":
      now>=last?"Tails at the last receipt. Both lamps stayed dark.":"Tails so far. The next reading can still change it.");
    $("findFlash").disabled=!receipts.length;
    $("findFlash").textContent=!receipts.length?"No flashes":receipts.some(r=>r.date>now)?"Next flash ↗":"First flash ↗";
    $("findFlash").onclick=()=>{
      const next=receipts.find(r=>r.date>now)||receipts[0];
      ring.value=(next.bell-phase)/period;
      moment(Number(next.bell!==next.date));
    };
  }

  function audit() {
    const {good}=tape, n=receipts.length;
    const outside=select.value===key(examples[3][0]);
    const verdict=!good.length?"No half-full window.":!n?"Both missed.":
      2*n===good.length?"The tally agrees.":"The penny caught it. Doubling the tally gives the wrong count.";
    const alice=receipts.filter(r=>r.who==="Alice").length;
    $("settle").textContent=good.length+" qualifying window"+(good.length===1?"":"s")+
      " · Alice "+alice+" · Dido "+(n-alice)+" · "+verdict+
      (outside?" Near home lies outside both strips.":"");
    const dates=$("dates");
    dates.replaceChildren();
    if(good.length) {
      const pick=document.createElement("select"), result=document.createElement("output");
      pick.setAttribute("aria-label","Inspect a qualifying window");
      for(const s of good) pick.add(new Option(s+"–"+(s+width-1),s));
      pick.onchange=()=>{
        const s=Number(pick.value);
        const a=(s+width)%period===phase,d=s%period===(phase+delay)%period;
        const who=a&&d?"Both":a?"Alice":d?"Dido":"Neither";
        result.textContent=tape.bits.slice(s,s+width).join("")+" · "+who+
          (a||d?" at "+(s+width):" saw this window");
      };
      dates.append("Inspect",pick,result);
      pick.onchange();
    }
    $("pairs").replaceChildren();
    for(let f=0;f<period;f++) {
      const {alice,dido}=watch(tape,f,delay);
      const tr=document.createElement("tr");
      if(f===phase) tr.className="chosen";
      for(const v of [f,alice,dido,alice.length||dido.length?"Heads":"Tails"]) {
        const cell=document.createElement("td");
        cell.textContent=Array.isArray(v)?v.join(", ")||"—":v;
        tr.append(cell);
      }
      $("pairs").append(tr);
    }
    $("scores").replaceChildren();
    data.scores.forEach(({flashes,missed,wrong},i)=>{
      const tr=document.createElement("tr");
      if(i===delay) tr.className="chosen";
      for(const v of [i,flashes,missed,wrong]) {
        const cell=document.createElement("td");
        cell.textContent=v;
        tr.append(cell);
      }
      $("scores").append(tr);
    });
    $("price").textContent="The penny records whether either lamp ever flashed. Give the observers a counter as well and let them double the number of flashes. "+
      (post?"Here the exits stay fixed. Even at zero delay, the penny and the counter earn different verdicts.":
       "At zero delay every qualifying window has a neighbour. Together the observers see one of each pair.");
  }

  function update() {
    if(!select.options.length) init();
    data=records();
    tape=data.records.get(select.value);
    const {alice,dido}=watch(tape,phase,delay);
    receipts=[...alice.map(date=>({date,who:"Alice",bell:date})),
              ...dido.map(date=>({date,who:"Dido",bell:date-width-delay}))].sort((a,b)=>a.date-b.date);
    // One prior bell can open an eligible delayed reading after first contact.
    ring.min=Math.ceil((-delay-phase)/period);
    ring.max=Math.floor((length-phase)/period);
    last=Math.max(phase+period*Number(ring.max),
      phase+delay+period*Math.floor((starts-1-phase-delay)/period)+width);
    $("bellGuide").textContent=[
      "Give them one penny. The first flash turns it to heads for the rest of the run. Finish Dido’s reading, then move her start two knocks later.",
      "Dido begins one knock late. The same two observers now miss some windows together.",
      "Both lamps now report at the same times. They measure exactly the same six knocks, ordered at different bells.",
      "Dido begins three knocks late. Compare the trials they miss with a delay of one."
    ][delay];
    render();
    audit();
  }
  const moment=segments("moment",i=>{after=i;render();});
  segments("phase",i=>{phase=i;update();});
  segments("wiring",i=>{post=i;update();});
  $("delay").onchange=e=>{delay=e.target.selectedIndex;update();};
  select.onchange=()=>{
    update();
    const preset=examples.find(([xyz])=>key(xyz)===select.value);
    const target=preset?preset[1]:(tape.good[0]??24);
    ring.value=Math.floor((target-phase)/period);
    moment(0);
  };
  ring.oninput=render;
  $("earlier").onclick=()=>{ring.stepDown();render();};
  $("later").onclick=()=>{ring.stepUp();render();};
  return update;
})();
