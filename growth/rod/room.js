"use strict";

const get = id => document.getElementById(id);
const number = id => Number(get(id).value);
const txt = (id,value) => { get(id).textContent=value; };
const pressed = (el,state) => el.setAttribute("aria-pressed",String(state));
const digits = n => String(n).padStart(3,"0");
const row = (name,value,style="") => '<div class="row"><span>'+name+'</span><span class="'+style+'">'+value+'</span></div>';
function choice(id,key,value) {
  for (const b of get(id).querySelectorAll("button")) pressed(b,b.dataset[key]===String(value));
}
function buttons(id,key,select) {
  get(id).addEventListener("click",e=>{
    const button = e.target.closest("button");
    if (button) select(button.dataset[key]);
  });
}
function rail(id,out,value) {
  const e=get(id);
  e.style.setProperty("--p",100*(e.value-e.min)/(e.max-e.min)+"%");
  txt(out,value);
}
function nudge(id,amount) {
  const e = get(id);
  e.value=Number(e.value)+amount;
  e.dispatchEvent(new Event("input"));
}

const exhibits = {};
let current="";
function visit() {
  const name = location.hash.slice(1);
  const target = Object.hasOwn(exhibits,name) ? name : "ink";
  if (current && exhibits[current].leave) exhibits[current].leave();
  for (const s of document.querySelectorAll("main section")) s.hidden=s.id!==target;
  for (const a of document.querySelectorAll("nav a")) {
    if (a.hash==="#"+target) a.setAttribute("aria-current","page");
    else a.removeAttribute("aria-current");
  }
  current=target;
  exhibits[current].show();
  window.scrollTo(0,0);
}
window.addEventListener("hashchange",visit);
window.addEventListener("resize",()=>exhibits[current]?.resize?.());
window.addEventListener("keydown",e=>{
  if (e.target.closest("input,button,a")||e.altKey||e.ctrlKey||e.metaKey) return;
  if(e.key==="ArrowLeft"||e.key==="ArrowRight") {
    e.preventDefault();
    exhibits[current].step(e.key==="ArrowLeft"?-1:1);
  } else if (current==="ink" && e.key===" ") {
    e.preventDefault();
    get("play").click();
  }
});

exhibits.ink=(()=>{
  const canvas=get("print");
  const params=new URLSearchParams(location.search);
  for (const [id,param] of [["offset","opening"],["gap","delay"]]) {
    if(params.has(param)) get(id).value=params.get(param);
  }
  const defaults = {yaw:4.7,tilt:.56,flow:1.2,zoom:1.12,panX:0,panY:0,glow:true,dots:false,
                    plan:false,inverted:false};
  let view={...defaults}, live=true, filter="pair", films, count, key="", drag=null;
  let playing=false, handle, due=0, pending=false;
  const overlay=()=>[[films.blue,Print.cold],[films.gold,Print.warm]];
  let inspect=false, returnTime, returnFilter;
  function detail(t) {
    const v=films.residual[t][0]>>6;
    const at=frame=>(frame.find(x=>(x>>6)===v)||0)&63;
    const actual=at(films.joint[t]), expected=actual^at(films.residual[t]);
    const g=canvas.getContext("2d");
    g.clearRect(0,0,canvas.clientWidth,canvas.clientHeight);
    g.save();
    g.translate(canvas.clientWidth/2,canvas.clientHeight*.45);
    const radius=.23*Math.min(canvas.clientWidth,canvas.clientHeight);
    g.lineCap="round";
    for(let d=0;d<6;d++) {
      const bit=1<<d, both=actual&expected&bit;
      const color=both?"#fcf1d8":actual&bit?"#ffb76c":expected&bit?"#75caff":"#294553";
      g.strokeStyle=g.fillStyle=color;
      g.lineWidth=(actual|expected)&bit?3:1;
      g.beginPath();g.moveTo(0,0);g.lineTo(radius,0);g.stroke();
      g.beginPath();g.arc(radius,0,4,0,Math.PI*2);g.fill();
      g.rotate(-Math.PI/3);
    }
    g.fillStyle="#fbf1da";g.beginPath();g.arc(0,0,6,0,Math.PI*2);g.fill();g.restore();
    const bits=n=>n.toString(2).padStart(6,"0");
    get("detail").innerHTML="<span>House ("+(v%401-200)+", "+(Math.floor(v/401)-200)+")</span><br>"+
      '<span class="blue">Adding '+bits(expected)+'</span> · <span class="gold">Playing '+bits(actual)+'</span>';
  }
  function draw() {
    pending=false;
    if (current!=="ink") return;
    const offset=number("offset"), delay=number("gap"), t=number("time"), span=number("span");
    const id=[offset,delay,live].join("/");
    if (key!==id) {
      key=id;
      films=Ink.compare(offset,delay,live);
      count={};
      for(const k of ["blue","gold","joint","residual"]) count[k]=Ink.tally(films[k]);
    }
    const start=Math.max(0,t+1-span);
    const n=k=>count[k][t+1]-count[k][start];
    const total=k=>n(k).toLocaleString("en-US");
    const opts={...view,t,span};
    if(view.plan) Object.assign(opts,{tilt:Math.PI/2,flow:0});
    Print.draw(canvas,filter==="pair"?overlay():[[films[filter],filter==="joint"?Print.light:Print.warm]],opts);
    const dark=get("dark");
    dark.hidden=filter==="pair"||n(filter)>0;
    if(!dark.hidden) {
      dark.textContent=filter==="joint"?"No departures in this exposure.":
        films.first<0?"The two separate calls account for every mark.":"No interaction in this exposure.";
    }
    get("detail").hidden=!inspect;
    if(inspect) detail(t);
    txt("edition","Opening "+digits(offset));
    txt("bounds",inspect?"Delay "+digits(delay)+" / First at "+digits(t):digits(start)+" – "+digits(t)+" / "+(view.plan?"plan":"stack"));
    rail("time","date",digits(t));
    rail("offset","offsetOut",digits(offset));
    rail("gap","gapOut",delay);
    rail("span","spanOut",span===180?"all so far":span+" max");
    choice("mode","key",live?"write":"hold");
    choice("layer","key",filter);
    choice("race","gap",offset===77&&live?delay:-1);
    txt("look",view.plan?"Stand up":"Look down");
    pressed(get("points"),view.dots);
    get("straight").disabled=view.plan;
    txt("straight",view.flow?"Remove shear":"Add shear");
    pressed(get("straight"),!view.flow);
    get("legend").innerHTML=filter==="pair" ?
      row("First call alone",total("blue"),"blue")+row("Changed by the second",total("gold"),"gold"):
      filter==="joint"?row("Departures with both calls",total("joint"))+row("Service numbers",start+"–"+t):
      row("Departures that defy addition",total("residual"),"gold")+row("Service numbers",start+"–"+t);
    get("seek").disabled=films.first<0;
    txt("seek",inspect?"Back to the whole picture →":films.first<0?"No interaction in 180 deliveries":"First interaction at "+digits(films.first)+" · Inspect →");
    get("back").disabled=t===0;
    get("forward").disabled=t===179;
  }
  function paint() {
    inspect=false;
    if(!pending){pending=true;requestAnimationFrame(draw);}
  }
  function stop() {playing=false;cancelAnimationFrame(handle);txt("play","Play");}
  function advance(now) {
    if (!playing) return;
    if (now>=due) {
      due=now+60;
      const next=(number("time")+1)%Ink.steps;
      get("time").value=next;
      draw();
      if(next===179) {stop();return;}
    }
    handle=requestAnimationFrame(advance);
  }
  get("play").onclick=()=>{
    if(playing) return stop();
    inspect=false;
    playing=true;txt("play","Pause");due=0;
    handle=requestAnimationFrame(advance);
  };
  document.addEventListener("visibilitychange",()=>{if (document.hidden) stop();});
  for (const k of ["offset","gap","span","time"]) get(k).oninput=()=>{
    if (k==="time") stop();
    paint();
  };
  get("back").onclick=()=>nudge("time",-1);
  get("forward").onclick=()=>nudge("time",1);
  buttons("mode","key",key=>{live=key==="write";paint();});
  buttons("layer","key",key=>{filter=key;paint();});
  get("seek").onclick=()=>{
    stop();
    inspect=!inspect;
    if(inspect) {
      returnTime=number("time");returnFilter=filter;
      get("time").value=films.first;filter="residual";
    } else {get("time").value=returnTime;filter=returnFilter;}
    draw();
    if(canvas.getBoundingClientRect().bottom<=100) canvas.scrollIntoView({block:"center"});
  };
  buttons("race","gap",d=>{
    stop();inspect=false;live=true;filter="pair";
    get("offset").value=77;get("gap").value=d;get("time").value=147;
    draw();get("seek").click();
  });
  get("home").onclick=()=>{
    stop();
    view={...defaults};live=true;filter="pair";
    for (const k of ["offset","gap","span","time"]) get(k).value=get(k).defaultValue;
    paint();
  };
  get("look").onclick=()=>{
    view.plan=!view.plan;view.zoom=view.plan?1.1:defaults.zoom;
    view.panX=view.panY=0;view.yaw=view.plan?0:defaults.yaw;paint();
  };
  get("flip").onclick=()=>{view.inverted=!view.inverted;paint();};
  get("straight").onclick=()=>{view.flow=view.flow?0:defaults.flow;paint();};
  get("points").onclick=()=>{view.dots=!view.dots;paint();};
  canvas.onpointerdown=e=>{
    canvas.setPointerCapture(e.pointerId);
    drag={x:e.clientX,y:e.clientY,was:{...view},pan:e.shiftKey};
  };
  canvas.onpointermove=e=>{
    if(!drag) return;
    const dx=e.clientX-drag.x, dy=e.clientY-drag.y;
    if(drag.pan){view.panX=drag.was.panX+dx;view.panY=drag.was.panY+dy;}
    else {
      view.yaw=drag.was.yaw+.009*dx;
      if(!view.plan)view.tilt=Math.max(-1.57,Math.min(1.57,drag.was.tilt+.009*dy));
    }
    paint();
  };
  canvas.onlostpointercapture=()=>{drag=null;};
  canvas.addEventListener("wheel",e=>{
    e.preventDefault();
    view.zoom=Math.max(.38,Math.min(8,view.zoom*Math.exp(-e.deltaY*.002)));
    paint();
  },{passive:false});
  get("save").onclick=()=>{
    draw();
    const copy=document.createElement("canvas");
    copy.width=canvas.width;copy.height=canvas.height;
    const g=copy.getContext("2d");
    g.fillStyle="#04111b";g.fillRect(0,0,copy.width,copy.height);
    g.drawImage(canvas,0,0);
    copy.toBlob(blob=>{
      const a=document.createElement("a");
      a.download=["swirl",number("offset"),number("gap"),live?"live":"held",filter,number("time"),number("span")].join("-")+".png";
      a.href=URL.createObjectURL(blob);a.click();setTimeout(()=>URL.revokeObjectURL(a.href),5000);
    });
  };
  return {show:draw,resize:paint,leave:stop,step:n=>nudge("time",n)};
})();
