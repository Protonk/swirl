"use strict";
const $=id=>document.getElementById(id);
const fmt=n=>n.toLocaleString("en-US");
const END=8192, sectors=1024;
const pair=Tapes.pair();
const index=[new Map(),new Map()];
let stop,rows,field,selected,opened=false,weight=0,control=0,active=null,custom;
const coord=p=>"("+p.join(", ")+")";
const place=(a,b)=>a.xyz[0]-b.xyz[0]||a.xyz[1]-b.xyz[1]||a.xyz[2]-b.xyz[2];

function replay() {
  const start=performance.now();
  do {
    for(const p of pair) p.step();
  } while(pair[0].room.time<END && performance.now()-start<22);
  const t=pair[0].room.time;
  $("loading").textContent="Writing tapes · "+fmt(t)+" of "+fmt(END)+" knocks";
  if(t<END) return requestAnimationFrame(replay);
  pair.forEach((p,j)=>p.rows.forEach(r=>index[j].set(r.key,r)));
  $("loading").hidden=true;
  navigate();
}

function navigate() {
  if(!$("loading").hidden) return;
  const wanted=location.hash.slice(1);
  active=["reader","direction","bell"].includes(wanted)?wanted:"corona";
  $("experiment").href=active==="bell"?"EXPOSURES.md":"TAPES.md";
  for(const b of document.querySelectorAll("[data-tab]")) {
    const visible=b.dataset.tab===active;
    b.setAttribute("aria-pressed",visible);
    $(b.dataset.tab).hidden=!visible;
  }
  if(active==="corona") sky();
  if(active==="reader") read();
  if(active==="direction") decide();
  if(active==="bell") bellView();
  window.scrollTo(0,0);
}
for(const b of document.querySelectorAll("[data-tab]")) b.onclick=()=>{ location.hash=b.dataset.tab; };
window.onhashchange=navigate;

function segments(id,act) {
  const buttons=Array.from($(id).children);
  const choose=j=>{
    buttons.forEach((v,i)=>v.setAttribute("aria-pressed",i===j));act(j);
  };
  buttons.forEach((b,j)=>b.onclick=()=>choose(j));
  return choose;
}
segments("weight",j=>{weight=j;sky();});
segments("rule",j=>{control=j;decide();});
for(const id of ["order","radius","stop"]) $(id).onchange=sky;
const pressed=id=>$(id).getAttribute("aria-pressed")==="true";
for(const [id,other] of [["done","tail"],["tail","done"]]) $(id).onclick=()=>{
  $(id).setAttribute("aria-pressed",!pressed(id));
  if(!pressed(other)) $(id).setAttribute("aria-pressed",true);
  sky();
};

// Use both posts' records at the same cut. Never borrow the eventual
// length, seal, or first arrival of a junction beyond that cut.
function prefix(row,t) {
  if(t===END) return row;
  const closed=new Map();
  let last=row.first;
  for(const v of row.visits) {
    const now=Math.floor(v/pair[0].radix);
    if(now>t) break;
    const k=now-last-1;
    if(k>0) closed.set(k,(closed.get(k)||0)+1);
    last=now;
  }
  return {closed,last};
}

function shuffle(r) {
  // A fixed permutation of the viewing order, outside the post.
  let z=r.xyz[0]*9137+r.xyz[1]*101+r.xyz[2];
  z=Math.imul(z^(z>>>16),0x7feb352d);
  z=Math.imul(z^(z>>>15),0x846ca68b);
  return (z^(z>>>16))>>>0;
}
function binEdges() {
  if($("radius").selectedIndex===3) return Array.from({length:128},(_,i)=>stop*(i+1)/128);
  const cut=[0,32,128][$("radius").selectedIndex];
  if(cut) return Array.from({length:cut},(_,i)=>i+1);
  // One band per knock inside. The outer half makes room for long waits.
  return Array.from({length:64},(_,i)=>i<32?i+1:Math.round(32*(stop/32)**((i-31)/32)));
}
function sky() {
  if(stop!==+$("stop").value) {
    stop=+$("stop").value;
    rows=pair[0].rows.filter(r=>r.first<=stop).map(r=>({
      xyz:r.xyz,key:r.key,first:r.first,random:shuffle(r),
      data:[prefix(r,stop),prefix(index[1].get(r.key),stop)]
    }));
  }
  rows.sort([(a,b)=>a.first-b.first||place(a,b),place,(a,b)=>a.random-b.random||place(a,b)][$("order").selectedIndex]);
  const edges=binEdges(), n=edges.length, m=Math.min(rows.length,sectors);
  const band=new Int32Array(stop+1);
  for(let k=1,b=0;k<=stop;k++) {
    while(b<n && k>edges[b]) b++;
    band[k]=b;
  }
  const profiles=[],done=pressed("done"),tail=pressed("tail");
  for(let j=0;j<2;j++) {
    let closed=0,open=0;
    const c=new Float64Array(m*n),o=c.slice(),sizes=new Uint32Array(m);
    for(let i=0;i<rows.length;i++) {
      const r=rows[i].data[j],age=stop-r.last;
      const s=Math.floor(i*m/rows.length);
      sizes[s]++;
      const a=age?(weight?age:1):0;
      let sum=0;
      for(const [k,count] of r.closed) sum+=count*(weight?k:1);
      closed+=sum;open+=a;
      const total=(done?sum:0)+(tail?a:0);
      if(total===0) continue;
      if(done) for(const [k,count] of r.closed) if(band[k]<n)
        c[s*n+band[k]]+=count*(weight?k:1)/total;
      if(tail && age && band[age]<n) o[s*n+band[age]]+=a/total;
    }
    for(let i=0;i<c.length;i++) {
      c[i]/=sizes[Math.floor(i/n)];o[i]/=sizes[Math.floor(i/n)];
    }
    profiles.push({c,o});
    const name=j?"b":"a";
    $(name+"Share").textContent=(100*open/(closed+open)).toFixed(2)+"%";
    $(name+"Done").textContent=fmt(closed);$(name+"Tail").textContent=fmt(open);
  }
  field={n,m,edges,profiles};
  render($("aSky"),profiles[0]);render($("bSky"),profiles[1]);
  $("scale").textContent="Radius is silence length in knocks. "+($("radius").selectedIndex===3?
    "128 equal bands out to "+fmt(stop)+". ":$("radius").selectedIndex===0?
    "One ring per knock through 32, then a logarithmic scale to "+fmt(stop)+". ":
    "The view stops at "+n+" without rescaling the counts. ")+
    fmt(rows.length)+" junctions share "+fmt(m)+" sectors, clockwise from the top.";
  $("explain").textContent="Colour shows the mean of the individual junctions’ frequencies on a log scale. Toggle either colour to isolate a record. The figures count both kinds across all tapes. "+(weight?
    "A silence of length ten gets ten votes.":"A silence of length ten gets one vote.");
  $("probe").textContent="Move across a disk to read a sector. Select an angle to follow one junction in both posts.";
}

// Logarithmic transfer curves for the two measured channels. Zero stays dark.
const ember=[[0,0,0],[57,6,6],[150,24,8],[234,61,8],[255,145,38],[255,241,160],[255,255,251]];
const ice=[[0,0,0],[3,12,31],[6,54,85],[4,115,142],[31,199,188],[145,246,218],[229,255,255]];
function colour(p,palette) {
  const x=Math.min(5.999,Math.max(0,6*(Math.log10(p)+5)/5)),i=Math.floor(x);
  return palette[i].map((v,j)=>v+(palette[i+1][j]-v)*(x-i));
}
function render(canvas,{c,o}) {
  const {n,m}=field, size=canvas.width, half=size/2;
  const g=canvas.getContext("2d"), raw=g.createImageData(size,size);
  const rgb=new Uint8ClampedArray(n*m*3);
  for(let i=0;i<n*m;i++) {
    if(!c[i]&&!o[i]) continue;
    const a=colour(c[i],ember),b=colour(o[i],ice);
    for(let j=0;j<3;j++) rgb[3*i+j]=a[j]+b[j];
  }
  for(let j=0,p=0;j<size;j++) for(let i=0;i<size;i++,p+=4) {
    const x=i+.5-half,y=j+.5-half;
    const r=Math.floor(Math.sqrt(x*x+y*y)*n/(half*.96));
    if(r>=n) continue;
    const s=Math.floor((Math.atan2(x,-y)/(2*Math.PI)+1)%1*m),i0=(s*n+r)*3;
    raw.data[p]=3+rgb[i0];raw.data[p+1]=6+rgb[i0+1];raw.data[p+2]=11+rgb[i0+2];raw.data[p+3]=255;
  }
  g.putImageData(raw,0,0);
}

function inspect(event,pick) {
  const el=event.currentTarget;
  const x=event.offsetX/el.clientWidth-.5,y=event.offsetY/el.clientHeight-.5;
  if(!field)return;
  const {m,n}=field;
  const r=Math.floor(Math.hypot(x,y)*n/.48);
  if(r>=n) return;
  const theta=(Math.atan2(x,-y)/(2*Math.PI)+1)%1;
  const s=Math.floor(theta*m);
  const begin=Math.ceil(s*rows.length/m),end=Math.ceil((s+1)*rows.length/m);
  readCell(begin+Math.floor((theta*m-s)*(end-begin)),r,pick);
}

function readCell(junction,r,pick) {
  const {m,n,edges,profiles}=field;
  const row=rows[junction],s=Math.floor(junction*m/rows.length);
  const i=s*n+r,lo=r?edges[r-1]+1:1,hi=edges[r];
  if(pick) {
    usePair([station(0,row.xyz),station(1,row.xyz)],Math.min(22,stop-row.first),stop);
    return;
  }
  const pc=f=>(100*(f.c[i]+f.o[i])).toFixed(3)+"%";
  const knocks=lo===hi?(lo===1?"1 knock":lo+" knocks"):lo+"–"+hi+" knocks";
  $("probe").textContent="Sector "+(s+1)+" · "+knocks+" · Local "+pc(profiles[0])+
    " · Held "+pc(profiles[1])+" · Select to read "+coord(row.xyz);
}
for(const id of ["aSky","bSky"]) {
  $(id).onpointermove=e=>inspect(e,false);
  $(id).onclick=e=>inspect(e,true);
  // Walk actual junctions and radial bands, including several junctions
  // projected into a single pixel. Use the same reading as a pointer pick.
  let junction=0, band=0;
  $(id).onfocus=()=>{
    junction=band=0;
    if(field)readCell(junction,band,false);
  };
  $(id).onkeydown=e=>{
    if(!field || e.altKey || e.ctrlKey || e.metaKey)return;
    const step=e.shiftKey ? 10 : 1;
    switch(e.key) {
      case 'ArrowRight': junction+=step; break;
      case 'ArrowLeft': junction-=step; break;
      case 'ArrowUp': band++; break;
      case 'ArrowDown': band--; break;
      case 'Enter': break;
      default: return;
    }
    e.preventDefault();
    e.stopPropagation();
    junction=(junction+rows.length)%rows.length;
    band=Math.max(0,Math.min(field.n-1,band));
    readCell(junction,band,e.key==='Enter');
  };
}

// Residents can align clocks on first contact. Each tape retains the
// complete set of seals at a flash, including simultaneous arrivals.
function station(post,xyz) {
  const row=index[post].get(RoomLab.pack(xyz));
  const flashes=pair[post].flashes(row);
  const hits=new Map(flashes.map(({t,tags})=>[t-row.first,tags]));
  return {post,row,hits};
}
function usePair(tapes,t,cut=END,times=[]) {
  custom={tapes,t,cut,times};
  $("picked").disabled=false;$("picked").textContent="Selected junctions";
  $("example").selectedIndex=5;
  location.hash="reader";
}
function read() {
  const id=$("example").selectedIndex;
  let cut=END, t=22;
  if(id===5) {
    selected=custom.tapes;cut=custom.cut;t=custom.t;
  } else if(id<=1) {
    selected=[station(0,[650,0,2]),station(0,[id?666:658,0,2])];
  } else if(id<=3) {
    const p=id===2?[-1,-3,-2]:[2,0,-3];
    selected=[station(0,p),station(1,p)];t=4;
  } else {
    selected=[station(0,[-233,3,0]),station(0,[657,0,5])];t=21;
  }
  $("premise").textContent=[
    "Two junctions see the same group pass. At local knock 22, uncover the seals.",
    "Move the second junction another eight cells down the route. Compare the same return.",
    "Two copies of the same junction, four knocks since the first letter. Uncover the seals, then advance once.",
    "A silence ends in one post and continues in the other. What was the last thing both saw?",
    "On opposite sides of the post the first 22 bits agree. Advance one knock.",
    "Read the selected tapes on clocks that start with their own first visitor."
  ][id];
  $("reason").textContent=[
    "The entire binary tapes coincide on local clocks. A translation through eight cells exchanges three pairs of names. After their final visits these two tapes stay silent forever.",
    "Two translations restore the names as well as the bits. The later junction receives its first visitor 104 knocks later.",
    "At elapsed knock 5 the tape reads 10101 in both posts since first contact. The closing seals are different.",
    "At elapsed knock 6 the local post has closed a silence of length three. The other post has accumulated four zeros.",
    "Each junction has a second flash at 18. Only the right-hand junction flashes at 22.",
    "The selected recordings stop at the earlier end of their two windows. A silence there may still be waiting for its next letter."
  ][id];
  $("cursor").max=Math.min(...selected.map(s=>cut-s.row.first));
  $("appointments").replaceChildren();
  if(id===5) for(const k of custom.times) {
    const button=document.createElement("button");
    button.textContent="Knock "+k;
    button.onclick=()=>seek(k);
    button.value=k;
    $("appointments").appendChild(button);
  }
  opened=false;
  seek(t);
}
function different(t) {
  const [a,b]=selected.map(s=>s.hits.get(t));
  return opened?String(a)!==String(b):!!a!==!!b;
}
function seek(t) {
  const max=+$("cursor").max;
  t=Math.min(max,Math.max(0,t));
  $("cursor").value=t;
  $("age").textContent=fmt(t);
  for(const b of $("appointments").children) b.setAttribute("aria-pressed",+b.value===t);
  $("reveal").textContent=opened?"Cover seals":"Uncover seals";
  $("reveal").setAttribute("aria-pressed",opened);
  const count=Math.min(max+1,innerWidth<=760?15:33);
  const start=Math.max(0,Math.min(t-Math.floor(count/2),max-count+1));
  selected.forEach((s,j)=>{
    const lane=$("lane"+j), now=s.hits.get(t);
    lane.querySelector("h2").textContent=(s.post?"Held ":"Local ")+coord(s.row.xyz);
    lane.querySelector(".caption span").textContent="First "+fmt(s.row.first)+" · Now "+fmt(s.row.first+t);
    const bits=lane.querySelector(".bits");bits.replaceChildren();
    for(let k=start;k<start+count;k++) {
      const b=document.createElement("button"),on=s.hits.has(k);
      b.textContent=on?"1":"0";b.className=on?"lit":"";
      b.title="Knock "+k;b.setAttribute("aria-label",b.title+", bit "+b.textContent);
      b.setAttribute("aria-current",k===t);b.onclick=()=>seek(k);
      bits.appendChild(b);
    }
    let prev=t-1;
    while(prev>0&&!s.hits.has(prev)) prev--;
    const gap=t-prev-1;
    lane.querySelector(".receipt").textContent=(!t?"First letter":!now?"Open silence · "+(gap+1)+" quiet":
      gap?"Closed silence · "+gap+" quiet":"Consecutive flash")+
      (now&&opened?" · "+(now.length===1?"Seal ":"Seals ")+now.join(", "):"");
  });
  let next=t+1;
  while(next<=max&&!different(next)) next++;
  $("diff").disabled=next>max;
  $("diff").onclick=()=>seek(next);
  let first=0;
  while(first<=max&&!different(first)) first++;
  $("verdict").textContent=(different(t)?"Different now. ":"Same now. ")+
    (first<=max?"The first difference is at local knock "+fmt(first)+".":
    "All "+fmt(max+1)+" recorded "+(opened?"reports":"bits")+" agree on the aligned clocks.");
}
$("example").onchange=read;
$("cursor").oninput=e=>seek(+e.target.value);
$("prev").onclick=()=>seek(+$("cursor").value-1);
$("next").onclick=()=>seek(+$("cursor").value+1);
$("reveal").onclick=()=>{opened=!opened;seek(+$("cursor").value);};
document.addEventListener("keydown",e=>{
  if(active!=="reader" || ["INPUT","SELECT"].includes(e.target.tagName)) return;
  if(e.key==="ArrowLeft"||e.key==="ArrowRight") {
    e.preventDefault();seek(+$("cursor").value+(e.key==="ArrowLeft"?-1:1));
  }
});
window.onresize=()=>{if(active==="reader") seek(+$("cursor").value);};

const picks=Array.from($("picks").children);
const families=[];
function strips(post) {
  if(!families[post]) {
    families[post]=[[-234,-230],[650,658]].map(([lo,hi])=>
      pair[post].rows.filter(({xyz:[x]})=>lo<=x&&x<hi).sort(place).map(r=>station(post,r.xyz)));
  }
  return families[post];
}
function decide() {
  const times=picks.filter(b=>b.value!=="").map(b=>Number(b.value));
  $("words").replaceChildren();
  if(!times.length || picks.some(b=>!b.validity.valid) || new Set(times).size!==times.length) {
    $("result").textContent="Use one to three distinct whole knocks from 0 to 600.";
    return;
  }
  const groups=new Map();
  strips(control).forEach((family,j)=>{
    for(const s of family) {
      const word=times.map(t=>+s.hits.has(t)).join("");
      if(!groups.has(word)) groups.set(word,[[],[]]);
      groups.get(word)[j].push(s);
    }
  });
  let ambiguous=0;
  for(const [word,[left,right]] of [...groups].sort(([a],[b])=>a.localeCompare(b))) {
    if(left.length&&right.length) ambiguous+=left.length+right.length;
    const button=document.createElement("button");
    button.className="word";
    const b=document.createElement("b");b.textContent=word;button.appendChild(b);
    for(const n of [left.length,right.length]) {
      const span=document.createElement("span");
      span.style.setProperty("--fill",100*n/Math.max(left.length,right.length)+"%");
      span.textContent=n;button.appendChild(span);
    }
    const choices=left.length&&right.length?[left[0],right[0]]:[...left,...right].slice(0,2);
    button.disabled=choices.length<2;
    button.onclick=()=>usePair(choices,Math.max(...times),END,times);
    $("words").appendChild(button);
  }
  $("result").textContent=ambiguous?
    fmt(ambiguous)+" of 136 junctions hear a word possible on both sides.":
    "All 136 junctions can tell which group passed. The last appointment is at "+Math.max(...times)+".";
}
picks.forEach(b=>b.oninput=decide);
for(const b of $("presets").children) b.onclick=()=>{
  const times=b.textContent.split(", ");
  picks.forEach((e,i)=>e.value=times[i]||"");decide();
};
requestAnimationFrame(replay);

// Save exactly the two measured rasters, their clocks and the display choices.
function plate() {
  const out=document.createElement("canvas");
  out.width=2160;out.height=1280;
  const g=out.getContext("2d");
  g.fillStyle="#03060b";g.fillRect(0,0,out.width,out.height);
  g.fillStyle="#f4ede4";g.font="65px Georgia,serif";
  g.fillText("A star of silences",75,97);
  g.textAlign="right";g.font="26px Menlo,monospace";g.fillStyle="#becddd";
  g.fillText("SWIRL   /   SIDE 4   /   SEED 4   /   OPEN 80   /   KNOCK "+fmt(stop),2085,90);
  g.strokeStyle="#293644";g.beginPath();g.moveTo(75,150);g.lineTo(2085,150);g.stroke();
  for(const [x,id,title] of [[555,"a","Local switches"],[1605,"b","Exits held fixed"]]) {
    g.drawImage($(id+"Sky"),x-480,180);
    g.textAlign="center";g.font="43px Georgia,serif";g.fillStyle="#f4ede4";
    g.fillText(title,x,1161);
  }
  g.font="25px Menlo,monospace";g.textAlign="left";
  g.fillStyle=pressed("done")?"#ffb65c":"#657382";g.fillText(pressed("done")?"●  Completed":"–  Completed",75,1223);
  g.fillStyle=pressed("tail")?"#6ce8d5":"#657382";g.fillText(pressed("tail")?"●  Still open":"–  Still open",335,1223);
  g.textAlign="right";g.fillStyle="#becddd";
  g.fillText("Angle · "+$("order").value+"     Radius · "+$("radius").value+
    "     One vote per "+(weight?"quiet knock":"silence"),2085,1223);
  return out;
}
$("save").onclick=()=>{
  const a=document.createElement("a");
  a.download="swirl-corona-"+stop+".png";a.href=plate().toDataURL();a.click();
};
