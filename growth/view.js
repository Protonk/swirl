"use strict";
const el = id => document.getElementById(id);
const fmt = n => n.toLocaleString("en-US");
const labels = {mixed:"Mixed post",equal:"Equal routes",chain:"The chain",frozen:"Frozen post",weave:"Diagonal weave",
  "frozen-equal":"Frozen equal","frozen-weave":"Frozen weave"};
const params = new URLSearchParams(location.hash.slice(1));
function read(key,def,min,max) {
  const n=Number(params.get(key));
  return params.has(key) && Number.isInteger(n) && n>=min && n<=max ? n : def;
}
const side=read("side",16,4,32);
const spec={side:[4,8,16,32].includes(side)?side:16, seed:read("seed",25,0,0xffffffff),
            mode:Object.hasOwn(labels,params.get("mode"))?params.get("mode"):"mixed",
            sigma:params.get("sigma")==="-1"?-1:1};
let view=["circuits","traffic","rider"].includes(params.get("view"))?params.get("view"):"circuits";
let width=read("width",1,1,spec.side/2);
if(width&(width-1)) width=1;
el("retain").value=read("observe",100,1,100);
el("centred").checked=params.get("centre")!=="0";
el("fullTrail").checked=params.get("full")!=="0";
let world, control, mapped, route, rider, path, calls, tag, origin;
const horizon=Number(el("clock").max);
let goal=read("tick",64,0,horizon), playing=false, pending=true;
let visits, firstExchange, firstChange, finding=false;
let requestedTag=read("tag",0,1,6*spec.side**3);
let folded=params.get("fold")==="1";
const twoClocks=()=>spec.sigma===1 && (spec.mode==="equal" || spec.mode==="chain");
const lens=new Lens(el("sky"));
function reset() {
  const {side,seed,mode,sigma}=spec;
  world=new PostOffice.World(side,seed,mode,sigma);
  visits=new Visits(world);
  firstExchange=firstChange=null;finding=false;
  control=world.frozen?world:new PostOffice.World(side,seed,mode,sigma);
  control.frozen=true;
  if(requestedTag>6*side**3) requestedTag=0;
  if(!twoClocks()) folded=false;
  route=null;
  tag=requestedTag||world.letters[world.home];
  el("letter").max=6*side**3;
  el("letter").value=tag;
  el("flipLaunch").textContent=sigma===1?"Try this letter with the switch crossed ↗":"Try this letter with the switch straight ↗";
  rider=origin=world.letters.indexOf(tag);
  path=[rider]; calls=[0];
  width=Math.min(width,side/2);
  el("worldName").textContent=labels[mode]+"   /   "+side+"³   /   "+(sigma===1?"Straight":"Crossed");
  el("seedLabel").textContent="Seed "+seed;
  el("widths").replaceChildren();
  el("chart").replaceChildren();
  for(let w=1;w<side;w*=2) {
    const size=w;
    for(const id of ["widths","chart"]) {
      const b=document.createElement("button");
      b.dataset.caption=w+"³";
      b.setAttribute("aria-label","Window width "+w);
      if(id==="widths") b.textContent=w+"³";
      else b.innerHTML="<span></span><span></span>";
      b.onclick=()=>{width=size;pending=true;};
      el(id).appendChild(b);
    }
  }
  pending=true;
}
function arrivals(slot) {
  const ports=PostOffice.ports;
  if(slot>=ports*world.size) return [];
  const start=slot-slot%ports, tags=[];
  for(let j=start;j<start+ports;j++) if(world.letters[j]) tags.push(world.letters[j]);
  return tags;
}
function step(back) {
  if(back) {
    if (calls[calls.length-1]===world.tick) calls.pop();
    path.pop();
    rider=path[path.length-1];
    if(firstExchange===world.tick-1) firstExchange=null;
    if(firstChange===world.tick) firstChange=null;
  } else {
    visits.advance(world);
    if(!world.frozen && firstExchange===null && arrivals(rider).length===2) firstExchange=world.tick;
    if(firstChange===null && world.exits[rider]!==control.exits[rider]) firstChange=world.tick+1;
    rider=world.exits[rider];
    path.push(rider);
    if(rider===origin) calls.push(world.tick+1);
  }
  world.step(back);
  if(control!==world) control.step(back);
}
function groups(t) {
  const passed=visits.totals[t], reached=Boolean(visits.fifth(tag,t));
  for(const [id,n,selected] of [["few",6*world.size-passed,!reached],["many",passed,reached]]) {
    const b=el(id);
    b.querySelector("span").textContent=fmt(n);
    b.classList.toggle("current",selected);
    b.disabled=n===0 || (n===1 && selected);
    b.title=fmt(n)+" letters have visited "+b.firstChild.textContent+" junctions";
  }
}
function fill(input) {
  const x=100*(Number(input.value)-Number(input.min))/(Number(input.max)-Number(input.min));
  input.style.setProperty("--fill",x+"%");
}
function counts(rows,id="more") {
  el(id).replaceChildren();
  for (const [key,value] of rows) {
    const row=document.createElement("div");row.className="split";
    const out=document.createElement("output");out.textContent=value;
    row.append(key,out);el(id).appendChild(row);
  }
}
function panel(title,label,amount,unit,info,legends) {
  el("title").textContent=title;
  el("metric").textContent=label;
  el("amount").textContent=fmt(amount);
  el("unit").textContent=unit;
  el("explain").textContent=info;
  el("legendA").textContent=legends[0];el("legendB").textContent=legends[1];
}
function refresh() {
  const t=world.tick;
  el("tick").textContent=t;
  if(goal===t) {el("clock").value=t;fill(el("clock"));}
  const inside=view==="rider";
  let trail=path;
  el("test").hidden=view!=="circuits";
  el("listener").hidden=el("itinerary").hidden=!inside;el("scales").hidden=inside;
  document.querySelectorAll("nav button").forEach(b=>b.setAttribute("aria-pressed",b.dataset.view===view));
  if(inside) {
    const last=calls[calls.length-1];
    const junctions=new Set();
    for(const slot of path) {
      if(slot<visits.limit) junctions.add(Math.floor(slot/PostOffice.ports));
    }
    const fifth=visits.fifth(tag,t);
    const here=arrivals(rider);
    const situation=!here.length ? "Waiting halfway along an edge." :
      here.length===2 && !world.frozen ?
        "Alone with letter "+fmt(here.find(x=>x!==tag))+". They use the old exits now, then exchange them." :
        (here.length===1?"One letter":here.length+" letters")+" here. The exits stay put.";
    el("alternate").hidden=!twoClocks();
    el("fold").textContent=folded?"Show every hop":"Hide square trips";
    if(folded) trail=path.filter((_,i)=>!i || (i-1)%8>=4);
    panel("A letter’s journey","Letter "+fmt(tag),junctions.size,junctions.size===1?"junction visited":"junctions visited",
      folded ? "Kept "+fmt(trail.length-1)+" hops. This letter follows the circuit drawn at knock 4, one kept hop at a time." :
       situation,
      folded ? ["Kept hops","Last kept position"] : ["Journey","Current letter"]);
    const wind=calls.length<2?"—":seamCounts(world,path.slice(calls[calls.length-2],last+1)).join(", ");
    const xyz=world.xyz.subarray(rider*3,rider*3+3);
    counts([["Position",Array.from(xyz,x=>x/2).join(", ")],["Returns",fmt(calls.length-1)],
      ["Knocks since home",fmt(t-last)],["Last trip winding",wind]]);
    el("exchange").hidden=firstExchange===null;
    el("exchange").textContent="First exchange "+fmt(firstExchange||0)+" ↗";
    el("changed").hidden=firstChange===null;
    el("changed").textContent="First changed hop "+fmt(firstChange||0)+" ↗";
    el("findFifth").textContent=fifth?"Fifth junction at knock "+fmt(fifth)+" ↗":
      t===horizon?"No fifth junction through "+fmt(horizon):"Find fifth junction →";
    el("findFifth").disabled=!fifth && t===horizon;
    groups(t);
    let tape="";
    for(let i=t-63;i<=t;i++) tape+='<i class="'+(i<0?"empty":calls.includes(i)?"arrived":"")+'"></i>';
    el("tape").innerHTML=tape;
    el("heard").textContent="Last 64 knocks, oldest first. Gold marks launch or a return. "+
      (calls.length>1?"Latest gaps: "+calls.slice(1).map((v,i)=>v-calls[i]).slice(-7).join(", ")+".":"No return heard yet.");
  } else {
    const actual=world.scales(width).filter(x=>x.w<world.n);
    const fixed=control===world ? actual : control.scales().filter(x=>x.w<world.n);
    const p=Number(el("retain").value)/100;
    const selected=actual.find(x=>x.w===width);
    if(view==="traffic") {
      panel("Letters in transit","Busiest "+width+"³ window",selected.peak,"letters",
        "Count every letter, including those between junctions. Each point is one box origin. The boxes overlap.",["Below mean","Above mean"]);
      counts([["Mean per box",fmt(selected.avg)],["Total in the world",fmt(6*world.size)]]);
    } else {
      mapped=world.inspect();
      route=world.order.subarray(mapped.start,mapped.start+mapped.longest);
      panel("The longest circuit","Frozen period",mapped.longest,"hops",
        spec.mode==="chain" && spec.sigma===1 && t===4 ?
          "Every hop on this route will be taken in the next four knocks. Can any one letter do the whole trip?" :
          "Hold every exit where it is now. This is the longest trip back to a starting slot.",["Frozen route","Letters on it"]);
      counts([["All circuits",fmt(mapped.count)],["Share of all slots",(100*mapped.longest/world.length).toFixed(2)+"%"],
        ["Circuit winding",seamCounts(world,route,true).join(", ")]]);
    }
    el("fraction").textContent=el("retain").value+"%";fill(el("retain"));
    const bound=Math.max(1,...actual.map(x=>1+p*(x.f-1)),...fixed.map(x=>1+p*(x.f-1)));
    actual.forEach(({w,f},i)=>{
      const live=1+p*(f-1), cold=1+p*(fixed[i].f-1);
      const bar=el("chart").children[i], select=el("widths").children[i];
      for (const b of [bar,select]) {
        b.setAttribute("aria-pressed",w===width);
        b.title=w+"³ · This post "+live.toFixed(4)+" · Frozen "+cold.toFixed(4);
      }
      bar.firstChild.style.height=live/bound*100+"%";
      bar.lastChild.style.height=cold/bound*100+"%";
      if(w===width) {
        el("fano").textContent=live.toFixed(3)+" / "+cold.toFixed(3);
      }
    });
  }
  lens.set(world,view,route,trail,width,spec.mode==="chain",el("centred").checked,el("fullTrail").checked);
}
function pause(state=false) {
  if(finding) {
    finding=false;goal=world.tick;pending=true;
  }
  playing=state;
  el("play").querySelector("use").setAttribute("href",state?"#i-pause":"#i-play");
  el("play").setAttribute("aria-label",state?"Pause":"Play");
}
function seek(t) {
  pause();goal=Math.max(0,Math.min(horizon,t));
  el("clock").value=goal;fill(el("clock"));
}
function play() {
  if(finding) {seek(world.tick);return;}
  if(!playing && ((goal===horizon && el("rate").value>0)||(goal===0 && el("rate").value<0))) return;
  pause(!playing);
}
el("clock").oninput=ev=>seek(+ev.target.value);
el("reset").onclick=()=>seek(0);
el("prev").onclick=()=>seek((finding?world.tick:goal)-1);
el("next").onclick=()=>seek((finding?world.tick:goal)+1);
el("play").onclick=play;
el("retain").oninput=()=>{pending=true;};
el("centred").onchange=el("fullTrail").onchange=()=>{pending=true;};
el("exchange").onclick=()=>seek(firstExchange);
el("changed").onclick=()=>seek(firstChange);
el("flipLaunch").onclick=()=>{
  seek(world.tick);requestedTag=tag;spec.sigma*=-1;reset();
};
el("findFifth").onclick=()=>{
  if(finding) {seek(world.tick);return;}
  const fifth=visits.fifth(tag,world.tick);
  seek(fifth||horizon);
  if(!fifth) {
    finding=true;
    el("findFifth").textContent="Stop search";
  }
};
for(const id of ["few","many"]) el(id).onclick=()=>{
  const next=visits.example(world.tick,id==="many",tag);
  if(next) {seek(world.tick);requestedTag=next;reset();}
};
el("pickTag").onsubmit=e=>{
  e.preventDefault();seek(world.tick);
  requestedTag=Number(el("letter").value);reset();
};
el("fold").onclick=()=>{folded=!folded;pending=true;};
document.querySelectorAll("nav button").forEach(b=>b.onclick=()=>{
  if(finding) pause();
  view=b.dataset.view;pending=true;
});
el("centre").onclick=()=>lens.reset();
el("plus").onclick=()=>lens.zoomBy(1.25);
el("minus").onclick=()=>lens.zoomBy(.8);
el("expand").onclick=()=>document.body.classList.toggle("wide");
document.onkeydown=e=>{
  if(document.querySelector("dialog[open]")||["SELECT","INPUT"].includes(e.target.tagName)) return;
  if(e.key===" " && e.target.tagName!=="BUTTON") play();
  else if(e.key==="ArrowLeft") el("prev").click();
  else if(e.key==="ArrowRight") el("next").click();
  else return;
  e.preventDefault();
};
document.querySelectorAll("dialog").forEach(dialog=>{
  dialog.querySelector(".close").onclick=()=>dialog.close();
  dialog.addEventListener("click",e=>{if(e.target===dialog && !dialog.matches(":hover"))dialog.close();});
});
el("notes").onclick=()=>{pause();el("help").showModal();el("help").scrollTop=0;};
el("what").onclick=()=>{el("notes").click();el("read").scrollIntoView({block:"center"});};
el("settings").onclick=()=>{
  pause();
  for(const [k,val] of Object.entries(spec)) el("details").elements[k].value=val;
  el("setup").showModal();
};
el("details").onsubmit=e=>{
  e.preventDefault();
  const {mode,side,seed}=spec;
  for(const [k,val] of new FormData(e.target)) spec[k]=k==="mode"?val:+val;
  // A different arrangement has its own designated launch letter.
  if(mode!==spec.mode || side!==spec.side || seed!==spec.seed) requestedTag=0;
  el("setup").close();reset();
};
el("share").onclick=async()=>{
  pause();
  location.hash=new URLSearchParams({...spec,view,tick:goal,tag,width,fold:+folded,
    centre:+el("centred").checked,full:+el("fullTrail").checked,observe:el("retain").value});
  try{await navigator.clipboard.writeText(location.href);el("share").textContent="Copied";}
  catch{el("share").textContent="See address bar";}
  setTimeout(()=>{el("share").textContent="Copy replay link";},2200);
};
el("test").onclick=()=>{
  seek(world.tick);
  refresh();
  const {initial,hops,remaining,loss,lastTag}=testLap(world,route);
  el("trialMeta").textContent="Knock "+world.tick+"   /   "+fmt(route.length)+" hops";
  const line = !initial ? "The circuit is empty." :
    remaining===0 ? (initial===1 ? "The only starter diverges on hop "+hops+"." :
      "All "+fmt(initial)+" starters take a different turn. The last one diverges on hop "+hops+".") :
    hops===route.length ? fmt(remaining)+" of "+fmt(initial)+" complete the circuit." :
    fmt(remaining)+" of "+fmt(initial)+" letters still agree at the "+hops+"-hop test limit. No verdict yet.";
  el("trialText").textContent=line;
  const chain=spec.mode==="chain" && twoClocks() && world.tick===4 && route.includes(0);
  const to=chain?2*route.length:Math.min(horizon,world.tick+hops);
  el("ride").hidden=!initial;
  el("ride").textContent="Follow letter "+fmt(chain?1:lastTag)+" to knock "+fmt(to)+" →";
  el("ride").onclick=()=>{
    el("trial").close();
    requestedTag=chain?1:lastTag;
    folded=false;view="rider";seek(to);reset();
  };
  let left=initial;
  el("survivors").replaceChildren();
  el("survivors").style.gap=hops<160?"1px":"0";
  [0,...loss].forEach((x,j)=>{
    left-=x;
    const b=document.createElement("i");
    b.style.height=100*left/(initial||1)+"%";
    b.title="Hop "+j+" · "+left+" on course";
    el("survivors").appendChild(b);
  });
  el("trialScale").textContent="Letters still on course, launch through hop "+hops+".";
  el("trial").showModal();
};
el("chain").onclick=()=>{
  el("trial").close();
  Object.assign(spec,{side:16,mode:"chain",seed:25,sigma:1});
  requestedTag=0;folded=false;view="circuits";width=1;
  lens.reset();seek(4);reset();
};
function four() {
  const tick=+el("gateTick").value;fill(el("gateTick"));
  const roads="ABCD", lengths=[4,4,6,6], exits=[0,1,2,3];
  let locs=[[0,0],[1,2],[2,0],[3,4]];
  for(let t=0;t<tick;t++) {
    const hits=locs.filter(([_,k])=>!k).map(([x])=>x);
    locs=locs.map(([x,k])=>k?[x,k-1]:[exits[x],lengths[exits[x]]-1]);
    if(hits.length===2) {
      const [a,b]=hits;[exits[a],exits[b]]=[exits[b],exits[a]];
    }
  }
  el("gateTime").textContent=tick;
  el("routes").textContent=exits.map((n,i)=>roads[i]+"→"+roads[n]).join("   ");
  el("arrivals").innerHTML=locs.map(([x,k],i)=>'<div class="split">Letter '+(i+1)+'<b>'+
    (k?"Road "+roads[x]+" · "+k+" to go":roads[x]+" → "+roads[exits[x]]+" now")+'</b></div>').join("");
}
el("example").onclick=()=>{el("four").showModal();four();};
el("gateTick").oninput=four;

const plays=[threePoints(1),threePoints(-1)];
function drawTrip(trip) {
  const xy=([x,y,z])=>[40+86*(x-1)+48*(z-2),118-86*(y-1)+36*(z-2)];
  const points=trip.map(row=>xy(row.point));
  const [x,y]=points[points.length-1];
  const [a,b]=points[Math.min(points.length-1,1)];
  return '<svg viewBox="0 0 166 155" aria-label="Letter on its route">'+
    '<path d="M40 118V32L126 118Z" stroke="#495764" stroke-dasharray="3 4"/>'+
    '<polyline points="'+points.join(' ')+'" stroke="#6ce3d4" stroke-width="2"/>'+
    '<circle cx="'+a+'" cy="'+b+'" r="10" stroke="#6ce3d4"/>'+
    '<circle cx="'+x+'" cy="'+y+'" r="5" fill="#ffbc79" stroke="none"/>'+
    '<g fill="#dae5ec" stroke="none"><text x="20" y="135">A</text>'+
    '<text x="20" y="26">B</text><text x="135" y="135">C</text></g></svg>';
}
function points() {
  const t=+el("pointTime").value, stamp=el("stamp").checked, open=el("uncover").checked;
  fill(el("pointTime"));el("pointTick").textContent=t;
  el("stampNote").hidden=!stamp;
  el("latestOnly").hidden=!stamp;
  el("plays").innerHTML=plays.map((rows,j)=>{
    const trip=rows.slice(0,t+1);
    const mail=trip.filter(r=>r.home && r.t);
    const reports=mail.map((r,k)=>r.t+(stamp && (!el("latest").checked || k===mail.length-1)?" · bit "+r.bit:""));
    return '<div><b>'+(open?(j?"Crossed":"Straight"):"Post "+(j+1))+'</b>'+
      (open?drawTrip(trip):"")+
      '<div>Home at '+(reports.length?reports.join("<br>Home at "):"—")+'</div>'+
      (open?"<div>Slot "+rows[t].slot+"</div>":"")+'</div>';
  }).join("");
  el("slotNote").textContent=open ?
    "Ring = first stop. Gold = now. Compare the entrances at 4, then 8. Advance one more knock." :
    "Alice has one clock. Dido needs none.";
}
el("pointGame").onclick=()=>{pause();el("triangle").showModal();points();};
for(const id of ["pointTime","stamp","latest","uncover"]) el(id).oninput=points;

let audit;
function walk() {
  const t=+el("walkTime").value;
  const {rows,wind}=audit;
  const {circuits,wound,i,report}=rows[t];
  fill(el("walkTime"));el("walkTick").textContent=t;
  const pts=rows.slice(32,t+1).map(r=>[49+(r.t-32)*10.5,22-20*(r.height-rows[32].height)]);
  const [x,y]=pts[pts.length-1];
  el("lift").innerHTML='<path stroke="#526070" d="M49 22H385M49 102H385" stroke-dasharray="3 4"/>'+
    '<g stroke="none" fill="#bccad6"><text x="14" y="26">0</text><text x="7" y="106">−4</text></g>'+
    '<polyline stroke="#6ce3d4" points="'+pts.join(" ")+'" stroke-width="2"/>'+
    '<circle cx="'+x+'" cy="'+y+'" r="5" fill="#ffbc79" stroke="none"/>';
  counts([["Frozen circuits since launch",fmt(circuits)],["With nonzero winding",fmt(wound)],
    ["Letter 252",i===rows[32].i?"Home · slot "+i:"Slot "+i],
    ["Winding from knock 32",t===64?wind.join(", "):"—"],
    ["Penny on return",report===null?"In transit":report?"Tails":"Heads"]],"scores");
  el("ride252").textContent="Ride letter 252 to knock "+t+" →";
}
el("walkGame").onclick=el("walkTrial").onclick=()=>{
  pause();
  if(!audit) audit=windingTrial();
  el("walk").showModal();walk();
};
el("walkTime").oninput=walk;
el("ride252").onclick=()=>{
  el("walk").close();el("trial").close();
  Object.assign(spec,{side:4,mode:"mixed",seed:4,sigma:1});
  view="rider";lens.reset();seek(+el("walkTime").value);
  requestedTag=252;reset();
};
let last=0,credit=0;
function loop(now) {
  if(playing) {
    const speed=Number(el("rate").value);
    credit+=Math.min(now-last,150)*Math.abs(speed)/1000;
    if(credit>=1) {
      goal=Math.max(0,Math.min(horizon,goal+Math.sign(speed)*Math.floor(credit)));
      credit%=1;
      if(goal===0||goal===horizon) pause();
    }
  } else credit=0;
  last=now;
  const start=performance.now();
  while(goal!==world.tick && performance.now()-start<16) {
    step(goal<world.tick);pending=true;
    if(finding && (visits.fifth(tag,world.tick) || world.tick===horizon)) seek(world.tick);
  }
  if(pending && (playing||goal===world.tick)) { refresh();pending=false; }
  if(world.tick===goal||playing) {
    if(!el("seeking").hidden) el("seeking").hidden=true;
    lens.draw();
  } else {
    el("tick").textContent=world.tick;
    el("seeking").hidden=false;
    el("seeking").textContent=(finding?"Seeking fifth junction":"Replaying")+" · "+world.tick+" → "+goal;
  }
  requestAnimationFrame(loop);
}
reset();requestAnimationFrame(loop);
