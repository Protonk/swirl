"use strict";
const $=id=>document.getElementById(id);
const {period,end,delays,mod}=Turn;
const films=[Turn.play(false),Turn.play(true)];
const schools=[Turn.school(films,false),Turn.school(films,true)];
const pages={
  current:["Seven houses   /   Seven letters","Who taught the pond to turn?",
    "Every house sends letters back or lets them through. When two meet they leave by the old rule, then the house changes its mind."],
  boat:["Two winters   /   One moving gaze","What did the boatman see?",
    "Both boats start without a calendar. Compare their readings one look at a time. A coloured mark means the house was lit."],
  penny:["House 2   /   No launch clock","A letter for Dido",
    "From house 2 the same lamp tape fits both directions forever. Can a visitor with no net winding tell Dido which way the mail flows?"]
};
const sea="#72e5d6",gold="#ffc07b",white="#f7f3e8",slate="#9cb1c7";
const colour=i=>i<2?gold:i<4?white:sea;
const num=n=>n.toLocaleString("en-US");
const signed=n=>(n>0?"+":"")+n;
const sign=n=>n>0?"clockwise":"anticlockwise";
const clock=document.getElementById("time");
let page="current",side=0,moving=1,freeze=null,film=films[0],time=0,limit=end;
let playing=false,last=0,portion=0,tracker,schoolsNow,words,request;
let line=false,asking=false,dates=[];
for(let i=1;i<=7;i++) $("seal").add(new Option("Letter "+i,i-1));
$("seal").value="4";
for(const o of $("speed").options) {o.value=o.text;o.text+=" / s";}
function select(group,i) {
  [...$(group).children].forEach((b,j)=>b.setAttribute("aria-pressed",j===i));
}
function prepare(){
  freeze=null;
  film=films[side];
  select("launch",side);
  select("schedule",1-moving);
  limit=page==="current"?end:page==="boat"&&moving?46:period;
  clock.min=0;
  if(page==="boat") {
    // A deliberately late tie. Both boats start at house 1 in the moving deal.
    words=films.map((f,j)=>Turn.look(f,moving?0:1,boatStart(j),limit,moving));
    schoolsNow=schools[moving];
    $("boatSetup").textContent=moving?
      "Each boat looks one house clockwise per knock. The reader knows neither first house nor date.":
      "Each boat watches only house 2. Try all 336 knocks, then let the tapes repeat.";
    $("tie").textContent=moving?"45 looks":"Full period";
    $("strips").replaceChildren();
    words.forEach((word,j)=>{
      const tape=document.createElement("div");tape.className="tape";
      tape.innerHTML='<div class="row"><span>'+(j?"Let through":"Send back")+'</span><span></span></div><div class="cells'+(moving?'':' compact')+'"></div>';
      for(const bit of word) tape.lastChild.append(document.createElement("i"));
      $("strips").append(tape);
    });
  }
  if(page==="penny"){
    select("boundary",Number(line));
    const count=line?10:16;
    const starting=+$("visit").value%count;
    $("visit").replaceChildren();
    for(let i=0;i<count;i++) $("visit").add(new Option(i+1,i));
    $("visit").value=starting;
    tracker=Turn.penny(film,starting,line);
    dates=[];
    Turn.appointments(n=>{
      dates.push(n);
      return tracker.counts[tracker.visits[n]]%2;
    });
    if(asking) limit=tracker.visits[dates[2]];
    $("rules").textContent=asking?
      "Dido counts returns at her own house. She gets no clock or village count. The first two faces tell her when to ask again.":
      "Dido clips a penny on heads up. Flip it at every meeting with another letter. Read it before the returning letter leaves.";
    $("wager").hidden=$("faces").hidden=asking;
    $("decisions").hidden=!asking;
    $("last").textContent=asking?"Start again":"Return "+count;
    $("policy").textContent=asking?"Watch every return ↗":"Let Dido choose three readings ↗";
    $("faces").replaceChildren();
    $("faces").classList.toggle("line",line);
    for(let i=1;i<=count;i++){
      const button=document.createElement("button");
      button.onclick=()=>jump(tracker.visits[i]);
      button.title="Go to return "+i;
      $("faces").append(button);
    }
  }
  clock.max=limit;
}
function boatStart(j){return moving?[245,321][j]:[0,82][j];}
function tick(){
  if(page==="penny") return (tracker.start+time)%end;
  if(page==="boat") return boatStart(side)+Math.max(0,time-1);
  return time;
}
function lastBreak(f){
  const breaks=delays.flatMap((_,i)=>f.through>>i&1?[]:[i]);
  return breaks.length===1?f.sites.indexOf(breaks[0]):-1;
}
function load(){
  asking=location.hash==="#ask";
  page=asking?"penny":Object.hasOwn(pages,location.hash.slice(1))?location.hash.slice(1):"current";
  for(const b of document.querySelectorAll("nav button")){
    const chosen=b.dataset.page===page;
    b.setAttribute("aria-pressed",chosen);
    $(b.dataset.page).hidden=!chosen;
  }
  [$("kicker").textContent,$("title").textContent,$("lead").textContent]=pages[page];
  $("unit").textContent=page==="boat"?"Looks":page==="penny"?"Elapsed":"Knock";
  $("time").ariaLabel=$("unit").textContent;
  $("speed").value=page==="boat"?"4":"16";
  prepare();
  jump(page==="boat"?45:page==="penny"?0:336);
}
function refresh(){
  const t=tick(),f=film[t];
  const focus=page==="penny"?2:page==="boat"?-1:+$("seal").value;
  const gaze=page==="boat"&&time?(moving?(time-1)%7:1):-1;
  clock.value=time;
  $("tick").value=num(time);
  $("prev").disabled=time<=+clock.min;
  $("next").disabled=time===limit;
  if(page==="current") {
    const closed=delays.filter((_,i)=>!(f.through>>i&1)).length;
    const held=freeze!==null;
    $("caption").textContent=held?"Map held":"Map now";
    $("middle").textContent=closed+(closed===1?" break":" breaks");
    $("subtitle").textContent=closed?"0 net winding":"Two ways round";
    $("hold").textContent=held?"Restore live run":"Hold exits here";
    $("hold").disabled=!held && time===limit;
    $("almost").disabled=held;
    const base=held?freeze:0;
    const example=held && lastBreak(film[freeze])===focus;
    document.querySelectorAll("[data-t]").forEach((b,i)=>{
      const dt=held?i*16:[0,period,end][i];
      b.dataset.t=base+dt;
      b.textContent=i===0?(held?"At hold":"Launch"):(held?"+":"")+num(dt)+" knocks";
      b.setAttribute("aria-current",+b.dataset.t===time);
      b.disabled=+b.dataset.t>limit;
    });
    const dist=(f.height[focus]-film[base].height[focus])/42;
    $("journey").textContent="Letter "+(focus+1)+"   "+signed(+dist.toFixed(2))+(Math.abs(dist)===1?" lap":" laps");
    $("flow").textContent=held?"Since hold at "+freeze:"Road 7   "+signed(f.current[6])+" net";
    $("turnNote").textContent=held?
      (example?(time-freeze===16?"One lap. Same house, opposite entrance. Try another 16 knocks.":
       time-freeze===32?"Two laps in opposite directions. The letter has its entrance back. Net winding is zero.":
       "Try +16 and +32. Letter "+(focus+1)+" leaves the only house that sends arrivals back.") :
       "Exits held at "+num(freeze)+". Every letter turns back at a break. The dotted line marks the last live map."):
      time===0?"Two roads take three knocks each way. The other five take two. Only house 3 gets a choice at launch.":
      time%period===0?"Every road has carried "+["","one extra letter ","two extra letters ","three extra letters "][time/period]+sign(f.current[6])+". "+(time===end?"All seven seals are home.":"The gates and occupied stops are home. Three seals have changed places."):
      closed===1?"One last house is still sending letters back. Hold the exits here and try the two returns.":"The curved ends turn arrivals back. Road 7 counts arrivals at 1 less arrivals at 7 along that road.";
    $("key").textContent="Outer lane runs clockwise. The highlighted seal is letter "+(focus+1)+".";
    $("hint").textContent="Select a seal on the pond or a knock on the chart.";
    trace(focus);
  } else if(page==="boat") {
    const left=words[0].slice(0,time),right=words[1].slice(0,time);
    const candidates=schoolsNow.filter(r=>r.word.startsWith(words[side].slice(0,time)));
    const ways=new Set(candidates.map(r=>r.side));
    $("caption").textContent="Looking at";
    $("middle").textContent=time?"House "+(gaze+1):"Ready";
    $("subtitle").textContent=time?(f.lamps>>gaze&1?"Lit":"Dark"):"";
    [...$("strips").children].forEach((row,j)=>{
      const word=j?right:left;
      row.firstChild.lastChild.textContent=word.split("1").length-1+" lit";
      [...row.lastChild.children].forEach((b,i)=>b.className=i>=time?"empty":
        (word[i]==="1"?"one":"")+(left[i]!==right[i]?" disagree":""));
    });
    $("poolCount").textContent=num(candidates.length)+(candidates.length===1?" possible start":" possible starts")+"   /   "+
      (ways.size===2?"both turns":sign(films[candidates[0].side][period].current[0]));
    $("extra").disabled=time===limit;
    $("boatNote").textContent=!moving?"The second boat began 82 knocks later. The two reports agree forever.":
      time<46?"These boats have seen the same lights. They live in worlds turning opposite ways.":
      "First look at house "+(candidates[0].h+1)+", knock "+candidates[0].t+". At 46 looks each of the 4,704 starts has its own word.";
    $("key").textContent="The beam picks out the only window the reader gets.";
    $("hint").textContent="Launch chooses which of the two boats you ride.";
  } else {
    const flips=tracker.counts[time],returns=tracker.steps[time],tails=flips%2===1;
    $("caption").textContent="Letter 3";
    $("middle").textContent=returns+(asking?" back":" of "+(line?10:16));
    $("subtitle").textContent=line?"Village "+signed(Math.floor(f.height[2]/42)):"returns to 2";
    $("flips").value=flips;
    $("returns").value=returns;
    $("coin").textContent=tails?"T":"H";
    $("coin").classList.toggle("tails",tails);
    $("home").disabled=time===limit;
    $("home").textContent=asking?"Next reading":"Next return";
    [...$("faces").children].forEach((b,i)=>{
      const face=i>=returns?"·":tracker.counts[tracker.visits[i+1]]%2?"T":"H";
      b.innerHTML="<small>"+(i+1)+"</small>"+face;
      b.setAttribute("aria-current",tracker.visits[i+1]===time);
    });
    if(asking){
      $("decisions").replaceChildren();
      dates.forEach((n,i)=>{
        const d=document.createElement("div");
        const shown=returns>=n;
        const face=tracker.counts[tracker.visits[n]]%2?"Tails":"Heads";
        if(!shown)d.className="covered";
        const known=!i || returns>=dates[i-1];
        d.innerHTML="Return "+(known?n:"?")+"<strong>"+(shown?face:"·")+"</strong>";
        $("decisions").append(d);
      });
    }
    $("pennyNote").textContent=time===limit?
      (tails?"Tails. The mail goes anticlockwise.":"Heads. The mail goes clockwise.")+
      (asking?" Three fixed appointments cannot do this.":" Try another starting visit."):
      asking?"Ask at return "+dates.find(n=>n>returns)+". The penny stays on the letter between readings.":
      line?"Six visits now belong to the next village. Dido sees only ten here.":"Either face can turn up in either world on any earlier fixed return.";
    $("key").textContent="A bright ring follows the letter carrying Dido’s penny.";
    $("hint").textContent=line?"The drawing folds every village onto the same seven houses.":"Dido sees the face only when she asks.";
  }
  $("pond").setAttribute("aria-label","Knock "+t+". Lit houses "+(delays.flatMap((_,i)=>f.lamps>>i&1?[i+1]:[]).join(", ")||"none")+". "+$("middle").textContent);
  draw(focus,gaze);
}

// Both lanes follow the same physical road. Split them in the drawing so
// that two letters arriving together remain separately visible.
const TAU=2*Math.PI,sector=TAU/7,angle=i=>(i-1)*sector-Math.PI/2;
const ray=(a,r)=>[r*Math.cos(a),r*Math.sin(a)];
const water=document.createElement("canvas");
water.width=water.height=$("pond").width;
function pen(canvas){
  const p=canvas.getContext("2d"),scale=canvas.width/612;
  p.setTransform(scale,0,0,scale,canvas.width/2,canvas.height/2);
  p.lineJoin=p.lineCap="round";
  return p;
}
function dot(p,x,y,r,fill){
  p.fillStyle=fill;p.beginPath();p.arc(x,y,r,0,TAU);p.fill();
}
function ring(p,x,y,r,colour,width=1,a=0,b=TAU){
  p.strokeStyle=colour;p.lineWidth=width;p.beginPath();p.arc(x,y,r,a,b);p.stroke();
}
function stroke(p,pts,colour,w){
  p.strokeStyle=colour;p.lineWidth=w;p.beginPath();
  for(const point of pts) p.lineTo(...point);
  p.stroke();
}
function wash(p,x,y,r,colour){
  const grad=p.createRadialGradient(x,y,0,x,y,r);
  grad.addColorStop(0,colour);grad.addColorStop(1,"#00000000");
  dot(p,x,y,r,grad);
}
function texture(){
  const p=pen(water);
  let seed=25;
  function grain(){seed=seed*16807%2147483647;return seed/2147483647;}
  for(let i=0;i<1900;i++){
    const [x,y]=ray(grain()*TAU,Math.sqrt(grain())*416);
    if (Math.hypot(x,y)>226) dot(p,x,y,grain()*.85,"#92cbeb42");
  }
  for(let j=0;j<100;j++){
    const r=63+j*1.68;
    const pts=[];
    for(let a=0;a<=TAU+.01;a+=.016){
      const w=1.2*Math.cos(a*8+j*.12)+1.8*Math.sin(3*a+j*.08)+grain()*.8;
      pts.push(ray(a,r+w));
    }
    stroke(p,pts,j%3?"#589fa018":"#60d7cc2c",.7);
  }
  for(let i=0;i<1150;i++){
    const [x,y]=ray(grain()*TAU,90+grain()*115);
    stroke(p,[[x,y],[x+grain()*7,y]],"#74bcca35",.7);
  }
  for(let i=0;i<7;i++){
    const a=angle(i);
    stroke(p,[ray(a,211),ray(a,231)],"#8daebe75",1);
    ring(p,0,0,218,"#75b3c757",1,a+.075,a+sector-.075);
    for(let k=1;k<12;k++){
      const b=a+k*sector/12;
      stroke(p,[ray(b,216),ray(b,k===6?224:220)],"#8ba8ba77",.9);
    }
  }
  wash(p,0,0,138,"#050e19ed");
}
texture();
const gap=.108, outer=193,inner=160;
function stop([i,p]){
  const d=delays[i];
  if(p===0) return [angle(i)+gap,inner];
  if(p===d) return [angle(i+1)-gap,outer];
  if(p<d) return [angle(i)+p*sector/d,outer];
  return [angle(i)+(2*d-p)*sector/d,inner];
}
function tracks(p,f){
  for(let i=0;i<7;i++){
    const a=angle(i);
    for (const r of [inner,outer]){
      ring(p,0,0,r,"#06101b",7,a+gap,a+sector-gap);
      ring(p,0,0,r,"#77bfcfb5",1.9,a+gap,a+sector-gap);
      const d=r===outer?1:-1,u=a+sector*(d===1?.72:.28);
      p.save();p.translate(...ray(u,r));p.rotate(u);
      stroke(p,[[-3,-d*4],[0,d*1],[3,-d*4]],"#a1d4db",1.7);
      p.restore();
      if(f.through>>i&1) {
        ring(p,0,0,r,sea,2.7,a-gap,a+gap);
      } else {
        const b=a+(r===outer?-gap:gap);
        const [x,y]=ray(b,(outer+inner)/2);
        const start=r===outer?b:b+Math.PI;
        ring(p,x,y,(outer-inner)/2,gold,2.35,start,start+Math.PI);
      }
    }
    for(let j=1;j<2*delays[i];j++){
      if(j===delays[i]) continue;
      const xy=ray(...stop([i,j]));
      dot(p,...xy,3.5,"#132c3c");ring(p,...xy,3.5,"#96baca",1.3);
    }
  }
}
function houses(p,f,gaze){
  for(let i=0;i<7;i++){
    const a=angle(i), lit=f.lamps>>i&1, beam=gaze===i;
    const [x,y]=ray(a,247);
    p.save(); p.translate(x,y);
    if(lit) wash(p,0,0,54,"#ffbf5ea0");
    if(beam) ring(p,0,0,27,white,2);
    p.fillStyle=lit?"#452e22":"#101e2e";
    p.strokeStyle=lit?"#ffcc8f":"#63869f";p.lineWidth=1.8;
    p.beginPath();p.moveTo(-15,14);p.lineTo(-15,-3);p.lineTo(0,-16);
    p.lineTo(15,-3);p.lineTo(15,14);p.closePath();p.fill();p.stroke();
    stroke(p,[[8,-11],[8,-15],[12,-15],[12,-7]],p.strokeStyle,1.8);
    stroke(p,[[-19,-2],[0,-19],[19,-2]],p.strokeStyle,2.3);
    if(lit){p.shadowBlur=19;p.shadowColor="#ffe3a4";}
    p.fillStyle=lit?"#ffe6aa":"#436580";
    for(const u of [-7,1]) for(const v of [-3,4])p.fillRect(u,v,6,5);
    p.restore();
    p.font="500 18px Menlo,monospace";p.textAlign="center";p.textBaseline="middle";
    p.fillStyle=lit?gold:white;
    p.fillText(i+1,...ray(a,286));
  }
}
function point(f,i,progress){
  const [a,r]=stop(f.places[i]);
  if(!progress) return ray(a,r);
  const [b,s]=stop(film[tick()+1].places[i]);
  const turn=mod(b-a+Math.PI,TAU)-Math.PI;
  if(r!==s){
    const u=progress*Math.PI;
    return ray(a+turn*progress*.96+Math.sign(turn)*.06*Math.sin(u),
               r+(s-r)*(.5-.5*Math.cos(u)));
  }
  return ray(a+turn*progress,r);
}
function draw(focus,gaze,progress=0){
  const p=pen($("pond")), f=film[tick()];
  p.clearRect(-306,-306,612,612);
  p.drawImage(water,-306,-306,612,612);
  if(gaze>=0){
    const a=angle(gaze);
    p.fillStyle="#ffdb8e1f";p.beginPath();p.arc(0,0,241,a-.09,a+.09);
    p.arc(0,0,79,a+.045,a-.045,true);p.closePath();p.fill();
    stroke(p,[ray(a,86),ray(a,221)],gold,1.7);
  }
  tracks(p,f);
  houses(p,f,gaze);
  if(page==="boat")return;
  for(let i=0;i<7;i++){
    const [x,y]=point(f,i,progress);
    const col=colour(i);
    if(i===focus) {
      wash(p,x,y,36,col+"90");ring(p,x,y,16.7,white,1.9);
    }
    dot(p,x,y,13,"#061525");
    dot(p,x,y,11.8,col);
    p.textBaseline="middle";p.textAlign="center";p.fillStyle="#0b1725";
    p.font="bold 15px Menlo,monospace";
    if(page!=="penny" || !line || i===2)p.fillText(i+1,x,y+.6);
  }
}
function trace(focus){
  const canvas=$("trace"),dpr=Math.min(devicePixelRatio||1,3);
  const w=canvas.clientWidth,h=canvas.clientHeight;
  if(!w || !h)return;
  canvas.width=w*dpr;canvas.height=h*dpr;
  const p=canvas.getContext("2d");p.scale(dpr,dpr);
  const base=freeze===null?0:freeze;
  const stop=freeze===null?end:Math.min(base+96,end);
  const frames=film.slice(base,stop+1);
  const radius=freeze===null?Math.max(4,Math.ceil(Math.max(...film.map(f=>
    Math.max(...f.height.map((v,i)=>Math.abs(v-film[0].height[i])))))/42)):1.25;
  const at=t=>24+(w-33)*(t-base)/(stop-base);
  const y=l=>h/2-l*(h/2-8)/radius;
  const travel=(f,i)=>(f.height[i]-film[base].height[i])/42;
  p.textAlign="left";p.textBaseline="middle";p.font="10px Menlo,monospace";p.fillStyle=slate;
  for(let l=-Math.floor(radius);l<=radius;l++){
    stroke(p,[[at(0),y(l)],[at(end),y(l)]],l?"#203245":"#53718a",1);
    if(l%2===0||radius<=4)p.fillText(signed(l),1,y(l));
  }
  for(let t=base;t<=stop;t+=freeze===null?336:16)stroke(p,[[at(t),3],[at(t),h-3]],"#334558",1);
  if(freeze!==null){
    p.setLineDash([2,3]);stroke(p,[[at(freeze),0],[at(freeze),h]],gold,2);p.setLineDash([]);
  }
  for(const i of [0,1,2,3,4,5,6].filter(k=>k!==focus).concat(focus)){
    const pts=frames.map((f,t)=>[at(base+t),y(travel(f,i))]);
    stroke(p,pts,colour(i)+(i===focus?"60":"22"),i===focus?1.4:1);
    if(time>base)stroke(p,pts.slice(0,time-base+1),colour(i)+(i===focus?"ff":"69"),i===focus?1.7:1);
  }
  const x=at(time);
  stroke(p,[[x,0],[x,h]],white,1);
  dot(p,x,y(travel(film[time],focus)),4,colour(focus));
}

function pause(){
  cancelAnimationFrame(request);
  playing=false;portion=0;
  $("play").textContent="▶";$("play").ariaLabel="Play";
}
function jump(t){
  pause();time=Math.max(+clock.min,Math.min(limit,t));refresh();
}
function animate(stamp){
  if(!playing) return;
  const speed=+$("speed").value;
  portion+=Math.min(140,stamp-last)*speed/1000;
  last=stamp;
  if(portion>=1){
    const whole=Math.floor(portion);
    time=Math.min(limit,time+whole);portion-=whole;refresh();
    if(time===limit) {pause();return;}
  }
  if(page!=="boat" && speed<48) draw(page==="penny"?2:+$("seal").value,-1,portion);
  request=requestAnimationFrame(animate);
}
function toggle(){
  if(playing){jump(time);return;}
  if(time===limit)jump(+clock.min);
  $("play").textContent="Ⅱ";$("play").ariaLabel="Pause";
  playing=true;last=performance.now();request=requestAnimationFrame(animate);
}
$("play").onclick=toggle;
$("prev").onclick=()=>jump(time-1);
$("next").onclick=()=>jump(time+1);
clock.oninput=()=>jump(+clock.value);
$("seal").onchange=()=>jump(time);
$("visit").onchange=()=>{prepare();jump(0);};
$("almost").onclick=()=>{
  const t=film.findIndex(f=>lastBreak(f)>=0);
  $("seal").value=lastBreak(film[t]);
  jump(t);
};
$("hold").onclick=()=>{
  freeze=freeze===null?time:null;
  film=freeze===null?films[side]:Turn.play(side,freeze);
  clock.min=freeze===null?0:freeze;
  limit=freeze===null?end:Math.min(freeze+96,end);
  clock.max=limit;
  jump(time);
};
$("tie").onclick=()=>jump(moving?45:limit);
$("extra").onclick=()=>jump(time+1);
$("last").onclick=()=>jump(asking?0:period);
$("home").onclick=()=>{
  const n=tracker.steps[time];
  jump(tracker.visits[asking?dates.find(r=>r>n):n+1]);
};
$("policy").onclick=()=>{location.hash=asking?"penny":"ask";};
[...$("boundary").children].forEach((b,i)=>b.onclick=()=>{
  if(i===Number(line))return;
  line=!!i;prepare();jump(0);
});
for(const b of document.querySelectorAll("[data-t]"))b.onclick=()=>jump(+b.dataset.t);
for(const b of document.querySelectorAll("[data-page]"))b.onclick=()=>{location.hash=b.dataset.page;};
[...$("launch").children].forEach((b,i)=>b.onclick=()=>{
  if(i===side)return;
  side=i; prepare();jump(asking?0:time);
});
[...$("schedule").children].forEach((b,i)=>b.onclick=()=>{
  moving=1-i;prepare();jump(moving?45:period);
});
$("trace").onclick=e=>{
  const r=$("trace").getBoundingClientRect();
  jump(Math.round(+clock.min+(limit-clock.min)*(e.clientX-r.left-24)/(r.width-33)));
};
$("pond").onclick=e=>{
  if(page!=="current")return;
  const r=$("pond").getBoundingClientRect();
  for(const [i,place] of film[time].places.entries()){
    const [x,y]=ray(...stop(place));
    if(Math.hypot(612*(e.clientX-r.left)/r.width-306-x,
                  612*(e.clientY-r.top)/r.height-306-y)<20){
      $("seal").value=i;jump(time);break;
    }
  }
};
window.addEventListener("keydown",e=>{
  if(e.altKey||e.ctrlKey||e.metaKey||e.target.matches("input,select"))return;
  if(e.key===" "&&!e.target.matches("button"))toggle();
  else if(e.key==="ArrowLeft")jump(time-1);
  else if(e.key==="ArrowRight")jump(time+1);
  else return;
  e.preventDefault();
});
window.addEventListener("resize",()=>{if(page==="current")trace(+$("seal").value);});
window.addEventListener("hashchange",load);
load();
