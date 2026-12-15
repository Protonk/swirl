"use strict";
const $=id=>document.getElementById(id);
const fmt=x=>x.toLocaleString("en-US");
const params=new URLSearchParams(location.hash.slice(1));
const maxTime=Number($("time").max);
const colours=["#71f5dc","#ffbc76"];
if(Array.from($("warm").options).some(x=>x.value===params.get("warm"))) $("warm").value=params.get("warm");
if(params.has("t")) $("time").value=params.get("t");
let t=+$("time").value, folded=params.get("fold")==="1", near=false;
let yaw=-.52,pitch=.38,playing=false,credit=0,then=0;
let films, pair, ready, map, building, dirty=true;
let plateMode=0,ring=params.has("age")?6:3,plateVisible=params.has("lamps");

function canvas(el) {
  const d=Math.min(2,window.devicePixelRatio||1);
  const w=el.clientWidth,h=el.clientHeight;
  if(el.width!==Math.round(w*d)||el.height!==Math.round(h*d)){
    el.width=Math.round(w*d);el.height=Math.round(h*d);
  }
  const ctx=el.getContext("2d");
  ctx.setTransform(d,0,0,d,0,0);
  ctx.clearRect(0,0,w,h);
  return {ctx,w,h};
}
function freeze(room) {
  const {squares,foldSquares,home,r90,radius}=room.measure();
  const points=new Int16Array(room.count*3);
  for(let k=1;k<=room.count;k++) points.set(room.point(k),3*(k-1));
  return {points,K:squares/room.count-1,F:foldSquares/room.count-1,
    home,r90,radius,seen:room.touched.size};
}
function play(value) {
  playing=value;credit=0;
  $("play").textContent=playing?"Ⅱ":"▶";
  $("play").setAttribute("aria-label",playing?"Pause":"Play");
}
function restart() {
  play(false);
  map=RoomLab.release(4,4,+$("warm").value);
  $("packets").hidden=map.warm!==80;
  const {leaders,bounded}=RoomLab.classify(map);
  $("forecast").textContent=leaders.length ?
    "Opening at "+map.warm+" gives "+leaders.length+" occupied infinite paths. Eventually each brings one new slot per knock in both posts." :
    "Opening at "+map.warm+" confines this mail to "+fmt(bounded)+" slots forever. Try opening at "+(map.warm===89||map.warm===91?"90.":"80.");
  films=[[],[]];
  pair=[new RoomLab.Room(map),new RoomLab.Room(map,"held")];
  ready=-1;building=true;dirty=true;
}
function build() {
  const start=performance.now();
  while(ready<maxTime && performance.now()-start<14) {
    ready++;
    for(let j=0;j<2;j++) {
      if(ready) pair[j].step();
      films[j].push(freeze(pair[j]));
    }
  }
  building=ready<maxTime;
  dirty=true;
}
function seek(knock) {
  play(false);
  t=Math.min(maxTime,Math.max(0,knock));dirty=true;
}
function rotate(x,y,z) {
  const u=x*Math.cos(yaw)-y*Math.sin(yaw),v=x*Math.sin(yaw)+y*Math.cos(yaw);
  return [u,v*Math.sin(pitch)-z*Math.cos(pitch),v*Math.cos(pitch)+z*Math.sin(pitch)];
}
function points(frame) {
  const grouped=new Map();
  const pos=frame.points;
  const coord=x=>folded?(x%4+4)%4:x;
  for(let j=0;j<pos.length;j+=3) {
    const x=coord(pos[j]), y=coord(pos[j+1]), z=coord(pos[j+2]);
    const key=RoomLab.pack([x,y,z]);
    if(grouped.has(key)) grouped.get(key).count++;
    else grouped.set(key,{v:rotate(x-1.5,y-1.5,z-1.5),count:1});
  }
  return Array.from(grouped.values()).sort((a,b)=>a.v[2]-b.v[2]);
}
function postPicture(el,group,scale,colour) {
  const {ctx:g,w,h}=canvas(el);
  const mid=[w/2,h/2];
  const screen=v=>[mid[0]+v[0]*scale,mid[1]+v[1]*scale];
  // A single outline at the actual size and location of the release cube.
  for(let i=0;i<8;i++) {
    const vertex=[0,1,2].map(j=>i&(1<<j)?2:-2);
    const a=screen(rotate(...vertex));
    for(let j=0;j<3;j++) {
      if(i&(1<<j)) continue;
      const end=vertex.slice();end[j]=2;
      const b=screen(rotate(...end));
      g.beginPath();g.moveTo(...a);g.lineTo(...b);
      g.strokeStyle="#7798af";g.globalAlpha=.49;g.lineWidth=.9;g.stroke();
    }
  }
  g.globalCompositeOperation="lighter";
  for(const {v,count} of group) {
    const [x,y]=screen(v);
    const radius=Math.sqrt(count)*Math.min(2.6,Math.max(1.36,scale*.14));
    if(x< -radius||y< -radius||x>w+radius||y>h+radius) continue;
    const halo=g.createRadialGradient(x,y,0,x,y,radius*5);
    halo.addColorStop(0,colour+"bb");halo.addColorStop(.18,colour+"46");
    halo.addColorStop(.5,colour+"14");halo.addColorStop(1,colour+"00");
    g.globalAlpha=.83;
    g.fillStyle=halo;g.fillRect(x-5*radius,y-5*radius,radius*10,radius*10);
    g.beginPath();g.arc(x,y,radius,0,Math.PI*2);g.fillStyle=colour;g.fill();
  }
  g.globalCompositeOperation="source-over";g.globalAlpha=1;
}
function plot() {
  const {ctx:g,w,h}=canvas($("plot")),field=folded?"F":"K";
  let top=folded?16:8;
  for(const series of films) for(const f of series) top=Math.max(top,2*Math.ceil(f[field]/2));
  const x=i=>41+(w-62)*i/maxTime, y=v=>h-23-(h-36)*v/top;
  g.font="11px Menlo, monospace";g.fillStyle="#9badba";
  g.textAlign="right";
  for(const k of [0,top/2,top]) {
    g.fillText(k,30,y(k)+3);g.fillStyle="#263443";g.fillRect(41,y(k),w-62,1);g.fillStyle="#9badba";
  }
  g.textAlign="center";
  for(let i=0;i<=maxTime;i+=1024) g.fillText(i,x(i),h-7);
  for(let j=1;j>=0;j--) {
    g.beginPath();
    films[j].forEach((p,i)=>g.lineTo(x(i),y(p[field])));
    g.strokeStyle=colours[j];g.lineWidth=1.1;g.globalAlpha=.76;g.stroke();
  }
  g.globalAlpha=1;g.fillStyle="#d2eaf2";g.fillRect(x(t),6,1,h-28);
  if(t<=ready) films.forEach((s,j)=>{
    g.fillStyle=colours[j];g.beginPath();g.arc(x(t),y(s[t][field]),4,0,Math.PI*2);g.fill();
  });
}
function show() {
  $("time").value=t;$("knock").textContent=t;
  $("apart").setAttribute("aria-pressed",!folded);$("fold").setAttribute("aria-pressed",folded);
  $("zoom").hidden=folded;
  $("zoom").textContent=near?"Show full reach −":"Look near home ＋";
  plot();
  if(ready<t) {
    $("legend").textContent="Replaying through knock "+t+" · "+ready+" complete";
    for(const id of ["left","right"]) canvas($(id));
    for(const id of ["local","held"]) for(const key of ["K","Home","Radius","Seen"]) $(id+key).textContent="…";
    return;
  }
  const groups=films.map(s=>points(s[t]));
  let dx=0,dy=0;
  for(const group of groups) for(const {v} of group) {
    dx=Math.max(dx,Math.abs(v[0]));dy=Math.max(dy,Math.abs(v[1]));
  }
  const w=$("left").clientWidth, h=$("left").clientHeight;
  const scale=near&&!folded?Math.min(w,h)/15:
    Math.min((w-26)/(2*Math.max(3,dx)),(h-24)/(2*Math.max(3.35,dy)));
  for(let j=0;j<2;j++) {
    const r=films[j][t],id=j?"held":"local";
    $(id+"K").textContent=(folded?r.F:r.K).toFixed(3);
    $(id+"Home").textContent=fmt(r.home);
    $(id+"Radius").textContent=fmt(r.r90);
    $(id+"Seen").textContent=fmt(r.seen);
    postPicture($(j?"right":"left"),groups[j],scale,colours[j]);
  }
  $("legend").textContent=(folded?"Addresses combined. Physical totals below each picture stay fixed.":
    near?"Cropped near the opening town. Counts still cover all the mail.":
    map.warm===80 && t>=4096?"Local switches · 6 travel left, 317 stay bounded, 61 travel right.":
    "Same scale. The outline marks the original town.")+" Drag to turn both views.";
  $("lesson").textContent=folded?
    "Letters with the same local address count as neighbours even across different towns. Try Copies apart at this same knock.":
    "Count all other letters in the cell of a uniformly chosen letter. Dot area represents cell count. Try Fold by address without moving the clock.";
}
function frame(now) {
  if(!plateVisible) {
    if(building) build();
    if(playing && ready>=t) {
      credit+=Math.min(120,now-then)*Number($("speed").value)/1000;
      if(credit>=1) {
        t=Math.min(maxTime,t+Math.floor(credit));credit%=1;dirty=true;
        if(t===maxTime) play(false);
      }
    }
    if(dirty) {show();dirty=false;}
  }
  then=now;requestAnimationFrame(frame);
}
for(const id of ["left","right"]) {
  const c=$(id);
  let start;
  c.onpointerdown=e=>{c.setPointerCapture(e.pointerId);start=[e.clientX,e.clientY];};
  c.onpointermove=e=>{
    if(!c.hasPointerCapture(e.pointerId)) return;
    yaw+=(e.clientX-start[0])*.009;pitch-=(e.clientY-start[1])*.009;
    start=[e.clientX,e.clientY];dirty=true;
  };
}
$("warm").onchange=restart;
$("packets").onclick=()=>{folded=near=false;yaw=-.52;pitch=.38;seek(4096);};
$("fold").onclick=()=>{play(false);folded=true;dirty=true;};
$("apart").onclick=()=>{play(false);folded=false;dirty=true;};
$("zoom").onclick=()=>{near=!near;dirty=true;};
$("play").onclick=()=>{if(t===maxTime) seek(0);play(!playing);};
$("prev").onclick=()=>seek(t-1);
$("next").onclick=()=>seek(t+1);
$("plot").onclick=e=>seek(Math.round(maxTime*(e.offsetX-41)/($("plot").clientWidth-62)));
$("time").oninput=e=>seek(+e.target.value);
document.addEventListener("keydown",e=>{
  if(plateVisible || ["SELECT","INPUT"].includes(e.target.tagName)) return;
  if(e.key==="ArrowLeft") seek(t-1);
  else if(e.key==="ArrowRight") seek(t+1);
  else if(e.key===" " && e.target.tagName!=="BUTTON") $("play").click();
  else return;
  e.preventDefault();
});

// Each annulus represents one doubling. The logarithmic colour key stays
// fixed when the reader changes the record or the dimension of the window.
for(const age of Object.keys(exposures).reverse()) {
  $("age").add(new Option(fmt(+age)+" knocks",age,false,age===params.get("age")));
}
$("age").onchange=paint;
function amount(i) {
  return plateMode===2?lamps[i][5]:exposures[$("age").value][i][plateMode];
}
function ink(value) {
  if(value<=1e-8) return "#030507";
  const stops=[[4,6,10],[38,12,23],[105,19,25],[189,45,14],[246,110,23],[255,180,64],[255,247,184]];
  const x=Math.min(.9999,(Math.log10(value)+8)/7)*6, i=Math.floor(x);
  return "rgb("+stops[i].map((a,j)=>Math.round(a+(stops[i+1][j]-a)*(x-i))).join(",")+")";
}
function paint() {
  const row=lamps[ring],total=amount(ring);
  const all=$("age").value==="65536";
  $("memory").hidden=plateMode===2;
  $("source").href="room-data/"+(all||plateMode===2?"shells":"exposures")+".csv";
  for(const [j,card] of document.querySelectorAll(".plates article").entries()) {
    const target=card.querySelector("canvas");
    const {ctx:g,w,h}=canvas(target);
    const unit=Math.min(w,h)/20, cx=w/2, cy=h/2;
    for(let i=7;i>=0;i--) {
      g.beginPath();g.arc(cx,cy,(i+2)*unit,0,2*Math.PI);
      g.fillStyle=ink(amount(i)/lamps[i][6+j]);g.fill();
    }
    g.beginPath();g.arc(cx,cy,unit,0,2*Math.PI);g.fillStyle="#080b11";g.fill();
    for(const i of [ring+1,ring+2]) {
      g.beginPath();g.arc(cx,cy,i*unit,0,2*Math.PI);
      g.strokeStyle=total/row[6+j]>.002?"#482518":"#f6fcff";
      g.lineWidth=1.3;g.setLineDash([2,4]);g.stroke();
    }
    target.onclick=e=>{
      const r=Math.floor(Math.hypot(e.offsetX-cx,e.offsetY-cy)/unit)-1;
      if(r>=0 && r<8){ring=r;paint();}
    };
    const volume=row[6+j],d=total/volume;
    card.querySelector("output").textContent=d===0?"0":d>=.0001?d.toPrecision(4):d.toExponential(3);
    card.querySelector("span").textContent="per cell · "+fmt(volume)+" cells";
  }
  $("tally").textContent=fmt(total)+[" lit slot"," lit cell"," letter"][plateMode]+(total===1?"":"s");
  $("reading").textContent="Radius "+fmt(row[0])+" to "+fmt(row[0]*2)+". "+
    (plateMode===2?"Letters currently in this shell. "+fmt(row[1]+row[2])+" different slots have seen mail.":
    all?"All three windows contain the same lights. Double the radius and their number doubles. The volume grows by a factor of 2, 4 or 8.":
    "Counting visits from knock "+fmt(65536-Number($("age").value))+" through 65,536 inclusive. "+
    (ring>=6?"Last letter here at "+(ring===7?"41,088.":"20,608."):"Try 32,768 knocks of memory and compare the outer two rings."));
  [...$("subject").children].forEach((b,i)=>b.setAttribute("aria-pressed",i===plateMode));
  [...$("radii").children].forEach((b,i)=>b.setAttribute("aria-pressed",i===ring));
}
lamps.forEach((row,i)=>{
  const b=document.createElement("button");
  b.textContent=fmt(row[0]);b.onclick=()=>{ring=i;paint();};$("radii").appendChild(b);
});
[...$("subject").children].forEach((b,i)=>b.onclick=()=>{plateMode=i;paint();});
function tab(visible) {
  play(false);plateVisible=visible;
  $("mail").hidden=visible;$("plate").hidden=!visible;
  $("mailTab").setAttribute("aria-pressed",!visible);$("lampTab").setAttribute("aria-pressed",visible);
  $("source").href="room-data/"+(visible?"shells":"releases")+".csv";
  if(visible) paint();
  else dirty=true;
}
$("mailTab").onclick=()=>tab(false);
$("lampTab").onclick=()=>tab(true);
window.onresize=()=>{if(plateVisible) paint();else dirty=true;};
restart();tab(plateVisible);requestAnimationFrame(frame);
