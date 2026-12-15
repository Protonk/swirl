"use strict";
(() => {
  const el = id => document.getElementById(id);
  const max = Number(el("time").max);
  const films = [Returns.play(false,max),Returns.play(true,max)];
  const split = films[0].findIndex((f,i) => f.action.zero !== films[1][i].action.zero)+1;
  const names = ["Alice","Dido"], who = bit => names[Number(bit)];
  const press = (button,on) => button.setAttribute("aria-pressed",String(on));
  let n = Number(el("time").value), side = 0, doors = false, tail = "", timer;

  // Only the dial uses rounded positions. Labels are in [1,2).
  const number = ([p,q]) => Number((p << 48n)/q)/2**48;
  const angle = label => (Math.log2(label)-0.25)*2*Math.PI;
  const point = (a,r) => [r*Math.cos(a),r*Math.sin(a)];
  const xy = ([x,y]) => 'cx="'+x+'" cy="'+y+'"';
  const path = (a,r,b,s) => "M"+point(a,r)+" L"+point(b,s);
  const angles = films[0].map(f=>angle(number(f.end)));
  const sea="#69e4d3", gold="#ffba78";

  function dial(f) {
    const from = angle(number(f.start)), to = angles[n-1];
    const arc = (forward,color) => {
      const d = "M"+point(from,181)+" A181 181 0 "+(forward?"1 1":"0 0")+" "+point(to,181);
      return '<path d="'+d+'" stroke="'+color+'" stroke-width="3"/>';
    };
    let svg = '<g fill="none">';
    for (const r of [155,171,191]) svg += '<circle r="'+r+'" stroke="#2c4958"/>';
    let ticks="";
    for (let i=0;i<120;i++) {
      const a = i*Math.PI/60;
      ticks += path(a,193,a,i%5 ? 197:202);
    }
    svg += '<path stroke="#618093" opacity=".7" d="'+ticks+'"/>';
    // Decorative curves join the endpoints of earlier trips on the chart.
    for (let i=Math.max(0,n-145);i<n-1;i++) {
      const a=angle(number(films[0][i].start)), b=angles[i];
      const d="M"+point(a,168)+" Q"+point(a+1.84,198)+" "+point(b,168);
      svg += '<path stroke="url(#thread)" stroke-width="1.1" opacity="'+(.08+.52*(1-(n-i)/146))+'" d="'+d+'"/>';
    }
    svg += arc(true,sea)+arc(false,gold)+'</g>';
    for(const [v,label,sub] of [[1,"Launch",""],[1.25,"Alice","1.250"],
                                  [doors && side ? 1.751 : 1.75,"Dido",doors ? (side?"1.751":"1.750"):""]]) {
      const a=angle(v), [x,y]=point(a,227);
      svg += '<path stroke="#cfdeec" d="'+path(a,170,a,208)+'"/><circle '+xy(point(a,181))+' r="4" fill="#0c1620" stroke="white"/>';
      svg += '<text x="'+x+'" y="'+(y+4)+'" text-anchor="middle">'+label+'</text>';
      svg += '<text class="label" x="'+x+'" y="'+(y+20)+'" text-anchor="middle">'+sub+'</text>';
    }
    svg += '<circle '+xy(point(from,181))+' r="7" fill="#0c1824" stroke="white" stroke-width="2"/>';
    svg += '<circle '+xy(point(to,181))+' r="15" fill="#fff3ce" opacity=".18"/><circle '+xy(point(to,181))+' r="8" fill="#fff6df"/>';
    el("dial").innerHTML='<defs><linearGradient id="thread" x1="0" y1="0" x2="1" y2="1"><stop stop-color="'+sea+'"/><stop offset="1" stop-color="'+gold+'"/></linearGradient></defs>'+svg;
    el("number").textContent=n;
    el("position").textContent=number(f.end).toFixed(6);
    el("dial").setAttribute("aria-label","Trip from "+number(f.start).toFixed(6)+" to "+number(f.end).toFixed(6)+". Eve takes the clockwise arc.");
  }

  function fraction(p,q) {
    if (!p) return "0";
    while (p%2n===0n && q>1n) {p/=2n; q/=2n;}
    return (p>0n?"+":"−")+(p>0n?p:-p)+(q===1n?"":"/"+q);
  }

  function slips(rows) {
    const texts=rows.map(f=>f.action.zero.toString(16).toUpperCase().padStart(n,"0"));
    const same=texts[0]===texts[1];
    el("headline").textContent=same ? "Receipts match through meeting "+n : "First difference at meeting "+split;
    function marked(i,start) {
      const digits=texts[i], other=texts[1-i];
      return [...digits.slice(start)].map((d,j)=>other[start+j]===d ? d : "<mark>"+d+"</mark>").join("");
    }
    const start=Math.max(0,n-11);
    el("stops").innerHTML=rows.map((f,i)=>'<div class="line">1.75'+i+'<code>'+(start?"…":"0.")+marked(i,start)+'</code><strong class="'+(f.next?"d":"")+'">'+who(f.next)+' next</strong></div>').join("");
    if (el("full").parentElement.open) {
      el("full").innerHTML=[0,1].map(i=>'<div>1.75'+i+'<br>0.'+marked(i,0)+'</div>').join("");
    }
    for (const b of el("tails").children) press(b,tail===b.dataset.tail);
    const trial=rows.map(f=>Returns.trial(f.action,[...tail].map(Number),el("rebuild").checked));
    const equal=trial[0].value===trial[1].value;
    const unit='2<sup>−'+rows[0].action.cost+'</sup>';
    el("changes").innerHTML=trial.map((t,i)=>'<span>1.75'+i+' &nbsp;<b>'+fraction(t.change,t.unit)+'</b></span>').join('<span>in units of '+unit+'</span>');
    const message=tail==="" ?
      (same?"Both slips agree. Give each return another division.":"The full slips differ. Highlighted digits show where the two endings differ.") :
      (equal?"The copies return the same value." : same?"Same receipt, same new job. The two answers differ.":"The new answers differ. They started from different values.");
    el("trial").textContent=message;
  }

  function keepers(f) {
    [...el("world").children].forEach((b,i)=>press(b,i===side));
    el("visits").innerHTML=f.houses.map((h,i)=>
      '<div class="line"><span>'+names[i]+(i===Number(f.reply)?" first":" second")+'</span>'+
      (h.eve?"Eve":"Companion")+'<strong>Sent '+(h.sent?"H":"T")+'</strong></div>').join("");
    const answers=f.houses.map((h,i)=>{
      if (!h.verdict) return "";
      const [end,inside]=h.verdict, j=end==="departure"?n-2:n-1;
      return '<p><b>'+names[i]+'</b> places '+(j?"meeting "+j:"the launch")+(inside?" between the doors.":" outside the Alice–Dido arc.")+'</p>';
    });
    el("report").innerHTML='<div class="small">Learned on visit '+n+'</div>'+
      (n===1?"<p>The opening order names Alice. Neither keeper has a previous trip to read.</p>":answers.join(""));
    el("verdict").textContent="On visit "+(n+1)+" each keeper will hear that "+who(f.next)+" goes first. The reply also lets them locate opposite ends of trip "+n+".";
  }

  function draw() {
    const rows=films.map(f=>f[n-1]), current=rows[side];
    press(el("seeSlips"),!doors); press(el("seeDoors"),doors);
    el("slips").hidden=doors; el("keepers").hidden=!doors;
    el("lead").textContent=doors ?
      "Both keepers get the same reply at their next visit. One can locate the departure, the other the arrival." :
      "Two travellers leave together and meet again at the solid dot. What can the next computation tell us about this one?";
    el("tick").value=n;
    el("time").value=n;
    el("prev").disabled=n===1;
    el("next").disabled=n===max;
    for (const b of el("jumps").children) press(b,n===Number(b.dataset.n));
    dial(current);
    if (doors) keepers(current); else slips(rows);
  }

  function pause() {
    clearInterval(timer); timer=null;
    el("play").textContent="▶"; el("play").setAttribute("aria-label","Play");
  }
  function play() {
    pause();
    if(n===max){n=1;draw();}
    el("play").textContent="Ⅱ"; el("play").setAttribute("aria-label","Pause");
    timer=setInterval(()=>{n++;draw();if(n===max)pause();},1000/Number(el("speed").value));
  }
  function go(t) {pause(); n=Math.max(1,Math.min(max,t)); draw();}
  el("play").onclick=()=>timer?pause():play();
  el("time").oninput=e=>go(Number(e.target.value));
  el("speed").onchange=()=>{if(timer)play();};
  el("prev").onclick=()=>go(n-1); el("next").onclick=()=>go(n+1);
  for (const b of el("jumps").children) b.onclick=()=>go(Number(b.dataset.n));
  for (const b of el("tails").children) b.onclick=()=>{tail=b.dataset.tail;go(n);};
  [...el("world").children].forEach((b,i)=>b.onclick=()=>{side=i;go(n);});
  el("rebuild").onchange=()=>go(n);
  el("full").parentElement.ontoggle=()=>{if(!doors)draw();};
  el("seeSlips").onclick=()=>{doors=false;go(n);};
  el("seeDoors").onclick=()=>{doors=true;go(n);};
  document.addEventListener("keydown",e=>{
    if (e.target.matches("input,select") || e.metaKey || e.altKey || e.ctrlKey) return;
    if (e.key==="ArrowRight" || e.key==="ArrowLeft") {
      e.preventDefault(); go(n+(e.key==="ArrowRight"?1:-1));
    }
  });
  draw();
})();
