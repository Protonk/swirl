"use strict";
// The renderer is deliberately downstream of the wire. Even at 240x it
// receives only the signed integer coordinates and the number of arrivals.
function drawPlate(canvas,points,scale,zoom,glow) {
  const n=canvas.width,ctx=canvas.getContext("2d"),film=ctx.createImageData(n,n);
  const dots=new Float32Array(n*n), light=new Float32Array(n*n);
  const mid=n/2, unit=.405*n*zoom/scale;
  let visible=0;
  for(const [x,y,count] of points) {
    const u=mid+unit*x, v=mid+unit*y;
    if(u<0 || v<0 || u>=n-1 || v>=n-1) continue;
    visible++;
    for(let j=Math.floor(v);j<=Math.ceil(v);j++) for(let i=Math.floor(u);i<=Math.ceil(u);i++) {
      dots[j*n+i]+=count*(1-Math.abs(u-i))*(1-Math.abs(v-j));
    }
  }

  // Separable, truncated Gaussian exposures. Use one development across
  // the full plates and a second gain for small numbers under the lens.
  const wash=[[.002,1],[.009,.9],[.022,1.5],[.05,2]];
  const pass=new Float32Array(n*n);
  if(glow) for(const [width,gain] of wash) {
    const s=n*width,r=Math.ceil(3*s);
    const kernel=Array.from({length:r*2+1},(_,k)=>Math.exp(-.5*((k-r)/s)**2)/(s*Math.sqrt(2*Math.PI)));
    pass.fill(0);
    for(let i=0;i<dots.length;i++) if(dots[i]) {
      const x=i%n;
      for(let j=Math.max(-x,-r);j<=Math.min(n-1-x,r);j++) pass[i+j]+=kernel[j+r]*dots[i];
    }
    for(let i=0;i<dots.length;i++) if(pass[i]) {
      const y=Math.floor(i/n);
      for(let j=Math.max(-y,-r);j<=Math.min(n-1-y,r);j++) light[i+j*n]+=gain*kernel[j+r]*pass[i];
    }
  }
  const palette=[[4,5,10],[34,9,14],[91,15,7],[152,29,3],[233,76,5],[255,152,15],[255,221,111],[255,255,235]];
  const colors=Array.from({length:256},(_,i)=>{
    const t=i/255*7,k=Math.min(6,Math.floor(t));
    return palette[k].map((c,j)=>c+(palette[k+1][j]-c)*(t-k));
  });
  for(let i=0;i<dots.length;i++) {
    let b=glow ? Math.log1p(light[i]*(zoom>1?500:21))/(zoom>1?4:5.7) :
      dots[i]? .64+.065*Math.log1p(dots[i]):0;
    const rgb=colors[Math.min(255,Math.round(255*b))];
    for(let k=0;k<3;k++) film.data[4*i+k]=rgb[k];
    film.data[4*i+3]=255;
  }
  ctx.putImageData(film,0,0);
  return visible;
}

(()=>{
  const $=id=>document.getElementById(id);
  const text=(id,value)=>{$(id).textContent=value;};
  const fmt=n=>n.toLocaleString("en-US");
  const press=(button,on)=>button.setAttribute("aria-pressed",String(on));
  const R=Reunion;
  let mode="apart",dial=516,zoom=1,asked=false,ready=false;
  let sky,local,held,example,hits,joined,pairs,book,photo;
  let rule=R.gate.slice(),stage=2,initial=0;
  const leads={
    apart:"A bell rings every four knocks. Alice finishes a six-knock reading just as Dido begins one. Their replies arrive two knocks apart.",
    carry:"Dido holds each finished bit for two knocks. They speak together. Dido keeps the date she finished reading.",
    restamp:"The same two replies arrive together. This time both pass through the clock under the date of the meeting.",
    together:"Dido waits two knocks to begin reading. Now she and Alice see the very same six knocks and speak together."
  };

  function group(id,i) {
    Array.from($(id).children).forEach((button,j)=>press(button,i===j));
  }
  function tally(id,n,total) {
    const denominator=document.createElement("span");
    denominator.textContent=" / "+fmt(total);
    $(id).replaceChildren(fmt(n),denominator);
  }
  function draw() {
    const visible=drawPlate($("sky"),photo.points,book.scale,zoom,$("glow").checked);
    text("scale",zoom===1?"Full dial  ·  ×1":"Centre  ·  ×240");
    text("zoom",zoom===1?"Inspect centre ×240":"Back to full dial");
    press($("zoom"),zoom>1);
    text("pixels",fmt(visible)+(visible===1?" occupied cell":" occupied cells")+" in view");
    $("sky").setAttribute("aria-label",fmt(pairs.length)+" midpoints. "+
      fmt(photo.central)+" land in the central cell. Magnification "+zoom+".");
  }
  function receipt() {
    const {diameters,clear,repair,central}=photo;
    const n=pairs.length, all=book.send.size;
    tally("count",asked?n:clear,n);
    text("finding",!n?"No two replies arrive together. Let the first wait two knocks, or hold Dido’s bit.":
      asked?"The senders supplied an index for each missing pair. The picture hasn’t changed.":
      book.unique===all?"Every possible pair on this calendar can be read back, even one the post never sent.":
      clear===n?"Every pair sent in this run can be read back. "+fmt(all-book.unique)+" other calendar pairs remain ambiguous.":
      n-clear===central && !$("timed").checked?"Only the "+fmt(central)+" reports at the centre leave a choice of dates.":
      fmt(n-clear)+" reports leave a choice of dates. "+fmt(central)+" landed in the central cell.");
    text("ask",!n?"No pairs sent":asked?"Put the answers aside":repair?"Ask for "+fmt(repair)+" more bits":"All dates received");
    $("ask").disabled=repair===0;
    press($("ask"),asked);
    text("price",fmt(2*n*book.bits+(asked?repair:0))+" bits sent");

    // Show an investigator's selection. No rank, address or original date
    // is used to decode a cell. The extra index is read only on request.
    let sample=diameters;
    if(!sample.length) sample=pairs.slice(0,5).map(r=>book.send.get(r.a*516+r.d));
    const distinct=new Set(sample.map(m=>m.cell.point)).size;
    text("inspect",!n?"Nobody met":diameters.length?"The "+fmt(diameters.length)+" at the centre of the 516-place dial":"Five reports in order");
    $("witness").closest("table").hidden=!n;
    text("detail",!n?"The schedule itself rules out a pair, however much mail passes through the post.":
      diameters.length?"Follow the same reports as you change the dial. They land in "+
      (distinct===1?"one cell":fmt(distinct)+" distinct cells")+". The table counts the choices before asking for extra bits.":
      "Take the first five pairs in address order. A dash means the receiver needs more information.");
    $("witness").replaceChildren();
    for(const {cell,index} of sample.slice(0,5)) {
      const decoded=R.receive(cell,asked?index:undefined);
      const tr=document.createElement("tr");
      for(const value of [cell.x+", "+cell.y,cell.sent||"—",cell.choices.length,...(decoded||["—","—"])]) {
        const td=document.createElement("td");td.textContent=value;tr.append(td);
      }
      $("witness").append(tr);
    }
    text("caption",!n?"":(sample.length>5?"First five shown. ":"")+
      "Columns give starting dates, six knocks before the stamped replies. "+
      (mode==="restamp"?"Dido’s stamp is now two knocks late.":"Zero is the first letter at each junction."));
    let clock="The receiver gets the points without their times. Try letting the receiver hear when each point was sent, then hold Dido’s bit.";
    if($("timed").checked) {
      clock="The receiver shares each junction’s clock. The point leaves as soon as the second flash reaches the junction.";
      const example=diameters.find(({cell})=>cell.sent===504);
      if(example && example.cell.choices.length===2 && mode==="carry" && dial===516 && book.bits>=12) {
        clock+=" At 504, either Alice waited with 238 for Dido’s 496, or Dido waited with 240 for Alice’s 498. One bit says who waited.";
      } else if(diameters.length && mode==="apart" && dial===516 && book.bits>=12) {
        clock+=" At the centre, subtract six to get the later start. The earlier one came 258 knocks before that.";
      }
    }
    text("clock",clock);
    text("budget",!n?"Both readers still made every comparison.":fmt(2*book.bits)+" bits buy one point. Of "+fmt(all)+" possible ordered pairs, "+
      fmt(book.unique)+" can be read back "+($("timed").checked?"with the clock.":"from a point alone.")+" Sending the pair directly without a clock takes "+
      Math.ceil(Math.log2(all))+" bits in a fixed code. Prices leave out the clock, addresses and framing.");
    const inside=pairs.filter(({a,d})=>3*Math.min(Math.abs(a-d),dial-Math.abs(a-d))>dial).length;
    text("limits",fmt(inside)+" pairs fall inside half the radius before rounding. "+
      ($("exchange").checked?"Dido’s tapes have traded places only among addresses with the same number of flashes.":
       mode==="together"?"Both dates always agree. All the marks are on the rim.":
       mode==="restamp"?"Both names now use the same clock places. Swapping unequal dates gives the same midpoint.":
       "First try the centre at 516 places. Then add an empty place and turn up the precision. Each change asks the senders to draw again."));
  }
  function expose() {
    const bits=Number($("bits").value),wait=Number($("wait").value);
    asked=false;
    pairs=joined.pairs.filter(r=>r.wait<=wait);
    book=R.calendar(mode,dial,bits,wait,$("timed").checked);
    photo=R.plate(pairs,book);
    text("patience",wait+" knocks");
    for(const button of $("deadlines").children) press(button,Number(button.textContent)===wait);
    text("precision",bits+" bits");
    text("meter",fmt(2*book.scale+1)+" positions per axis");
    text("input",fmt(258*sky.length)+" replies · "+fmt(new Set(pairs.map(r=>r.xyz)).size)+" contributing junctions · "+
      fmt(joined.pairs.length-pairs.length)+" late pairs · "+fmt(joined.spare)+" unpaired flashes");
    draw();receipt();
  }
  function showCamera() {
    const exchange=mode==="apart" || mode==="carry";
    $("control").hidden=!exchange;
    if(!exchange) $("exchange").checked=false;
    joined=R.join(sky,mode,$("exchange").checked);
    expose();
  }

  function trace() {
    const {alice,dido,delivery}=R.reports(example,0,mode);
    const dates=[dido[0],alice[0]];
    const flips=dates.map(t=>rule[t%rule.length]);
    const face=flips.slice(0,stage).reduce((f,turn)=>turn?1-f:f,initial);
    text("face",face?"H":"T");
    text("stage",["Before the replies","After Dido","After both"][stage]);
    text("trace",stage?
      ["Dido","Alice"][stage-1]+" at place "+(dates[stage-1]%rule.length)+(flips[stage-1]?" turns.":" leaves it.")+
      (stage===2?(face===initial?" No change. A miss.":" Changed. Correct."):""):
      "Dido goes first if the two arrive together.");
    text("flip",initial?"Start on tails":"Start on heads");
    $("undo").disabled=stage===0;$("step").disabled=stage===2;
    for(const [i,b] of Array.from($("gate").children).entries()) {
      press(b,rule[i]);b.classList.toggle("current",stage>0 && i===dates[stage-1]%rule.length);
    }
    text("example","Dido finishes at "+(mode==="together"?12:10)+", speaks at "+delivery[0]+
      " and uses date "+dido[0]+". Alice finishes, speaks and uses her date at "+alice[0]+".");
  }
  function score() {
    const frozen=$("held").checked;
    const test=R.penny(frozen?held:local,mode,rule);
    tally("score",test.total-test.wrong,test.total);
    text("errors","Errors in phases 0 through 3 — "+test.errors.join(", ")+
      ". Setting the penny to heads on the first flash instead gives "+test.missed+" errors.");
    text("pennyLesson",mode==="apart" || mode==="carry"?
      "On the local strips only one shared rule with a period of twelve or less gets all 544 answers right. It leaves the penny alone at places 7 through 10.":
      "Here the two flashes reach the gate with the same date. Any shared rule turns twice or leaves the penny alone twice. The penny ends where it began.");
    trace();
  }
  function showPenny() {
    $("timing").replaceChildren(document.createElement("span"));
    for(let t=4;t<12;t++) {
      const s=document.createElement("span");s.textContent=t;$("timing").append(s);
    }
    for(const [who,start] of [["Alice",6],["Dido",mode==="together"?6:4]]) {
      const label=document.createElement("b");
      label.className=who.toLowerCase();label.textContent=who;$("timing").append(label);
      for(let t=4;t<12;t++) {
        const read=t>=start && t<start+6, lit=read && hits.has(t);
        const b=document.createElement(read?"i":"span");
        b.className=label.className+(lit?" on":"");
        b.setAttribute("aria-label",!read?"Outside reading":lit?"Mail":"Empty");
        $("timing").append(b);
      }
    }
    stage=2;score();
  }

  function view() {
    const coin=location.hash==="#penny";
    press($("portrait"),!coin);press($("pennyTab"),coin);
    group("modes",R.modes.indexOf(mode));
    text("lead",leads[mode]);
    if(!ready) return;
    $("coin").hidden=!coin;$("camera").hidden=coin;
    if(coin) showPenny(); else showCamera();
  }
  // Fragment names differ from element IDs so switching keeps the controls in view.
  $("portrait").onclick=()=>{location.hash="picture";};
  $("pennyTab").onclick=()=>{location.hash="penny";};
  window.addEventListener("hashchange",view);
  Array.from($("modes").children).forEach((b,i)=>b.onclick=()=>{mode=R.modes[i];view();});
  Array.from($("dial").children).forEach((b,i)=>b.onclick=()=>{dial=516+i;group("dial",i);expose();});
  $("bits").oninput=$("wait").oninput=expose;
  $("timed").onchange=expose;
  for(const b of $("deadlines").children) b.onclick=()=>{$("wait").value=b.textContent;expose();};
  $("zoom").onclick=()=>{zoom=zoom===1?240:1;draw();};
  $("glow").onchange=draw;
  $("ask").onclick=()=>{asked=!asked;receipt();};
  $("exchange").onchange=showCamera;
  for(let i=0;i<rule.length;i++) {
    const b=document.createElement("button");
    b.textContent=i;b.setAttribute("aria-label","Turn at place "+i);
    b.onclick=()=>{rule[i]=!rule[i];score();};
    $("gate").append(b);
  }
  $("every").onclick=()=>{rule.fill(true);score();};
  $("restore").onclick=()=>{rule=R.gate.slice();score();};
  $("held").onchange=score;
  $("undo").onclick=()=>{stage--;trace();};
  $("step").onclick=()=>{stage++;trace();};
  $("flip").onclick=()=>{initial=1-initial;trace();};

  function replay() {
    const [post,control]=Tapes.pair();
    function advance() {
      const stop=Math.min(8192,post.room.time+512);
      while(post.room.time<stop) {
        post.step();
        if(control.room.time<5200) control.step();
      }
      text("loading","Collecting replies · knock "+fmt(stop)+" of 8,192");
      if(stop<8192) return requestAnimationFrame(advance);
      sky=R.observe(post);local=sky.filter(R.strip);held=R.observe(control,R.strip);
      example=local.find(r=>r.xyz.join(",")==="650,0,-2");
      const row=post.rows.find(r=>r.xyz.join(",")===example.xyz.join(","));
      hits=new Set(post.flashes(row).map(e=>e.t-row.first));
      $("loading").hidden=true;ready=true;view();
    }
    requestAnimationFrame(advance);
  }
  view();replay();
})();
