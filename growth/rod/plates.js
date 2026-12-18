"use strict";

function loadScript(path) {
  return new Promise((resolve,reject)=>{
    const script=document.createElement("script");
    script.src=path;
    script.onload=resolve;
    script.onerror=reject;
    document.head.appendChild(script);
  });
}

// The two files share a UTC second. Fractional timestamps in the archive
// have their two status bits removed before any subtraction.
const us=t=>1e6*t/2**32;
const micro=t=>(t>0?"+":"")+us(t).toFixed(2)+" µs";
function unpack(b) {
  const a=new Uint16Array(b.length*4/5);
  for(let k=0,i=0;k<b.length;k+=5) {
    a[i++]=(b[k]<<2)+(b[k+1]>>6);
    a[i++]=((b[k+1]&63)<<4)+(b[k+2]>>4);
    a[i++]=((b[k+2]&15)<<6)+(b[k+3]>>2);
    a[i++]=((b[k+3]&3)<<8)+b[k+4];
  }
  return a;
}
async function expand(frame) {
  const bytes=Uint8Array.from(atob(frame.bytes),c=>c.charCodeAt(0));
  const payload=new Blob([bytes]).stream().pipeThrough(new DecompressionStream("gzip"));
  frame.codes=unpack(new Uint8Array(await new Response(payload).arrayBuffer()));
}

exhibits.sky=(()=>{
  let loading, hide=false, mark=false;
  async function prepare() {
    await loadScript("recordings.js");
    await Promise.all(Recordings.flatMap(c=>c.frames.map(expand)));
  }
  function expose(id,c,index,span,mask) {
    const {width:w,height:h,frames}=c;
    const ctx=get(id).getContext("2d");
    const image=ctx.createImageData(w,h);
    const codes=new Uint16Array(w*h);
    const first=Math.max(0,index-span+1);
    for(let i=first;i<=index;i++) {
      const next=frames[i].codes;
      for(let p=0;p<codes.length;p++) if(next[p]>codes[p]) codes[p]=next[p];
    }
    const exponent=number("contrast");
    let bright=0,shown=0;
    for(let i=0,p=0;i<codes.length;i++) {
      const x=codes[i], blocked=hide && i%w>=mask;
      const white=x>=1014 && !blocked;
      if(!blocked)shown++;
      if(white)bright++;
      const value=255*(x/1015)**exponent;
      const color=white && mark;
      image.data[p++]=blocked?5:color?255:value;
      image.data[p++]=blocked?19:color?160:value;
      image.data[p++]=blocked?27:color?45:value;
      image.data[p++]=255;
    }
    ctx.putImageData(image,0,0);
    const label=(first===index?"":frames[first].i+"–")+frames[index].i;
    return {pct:(bright*100/shown).toFixed(2)+"%",label};
  }
  async function draw() {
    try {
      if (!loading) {
        txt("jump","Unpacking the camera negatives…");
        loading=prepare();
      }
      await loading;
    } catch {
      txt("jump","The two films need recordings.js beside the page and a browser with gzip decompression.");
      return;
    }
    const [a,b]=Recordings;
    const i=number("film"), ref=a.frames[a.frames.length-2].tag;
    const f=a.frames[i];
    let j=0;
    for(let n=1;n<b.frames.length;n++)
      if(Math.abs(b.frames[n].tag-f.tag)<Math.abs(b.frames[j].tag-f.tag)) j=n;
    const g=b.frames[j];
    const late=i===a.frames.length-1;
    get("earlier").disabled=i===0;get("later").disabled=late;
    get("window").disabled=late;
    const span=late?1:number("window");
    const u=expose("v12",a,i,span,83), v=expose("v711",b,j,span,126);
    rail("film","frameOut",digits(f.i));
    rail("contrast","contrastOut",number("contrast").toFixed(1));
    rail("window","windowOut",late?"single":span+" max");
    choice("samples","i",i);
    pressed(get("cover"),hide);pressed(get("clipped"),mark);
    txt("cover",hide?"Uncover the right":"Cover the right");
    txt("time12",micro(f.tag-ref));txt("time711",micro(g.tag-ref));
    get("timing").innerHTML=row("File frames",u.label+" / "+v.label)+
      row("Last tags apart",micro(g.tag-f.tag),"gold")+
      row("Last exposures (µs)",us(f.exp).toFixed(2)+" / "+us(g.exp).toFixed(2))+
      row("Bright in view",u.pct+" / "+v.pct);
    txt("jump",late?"A jump of 48 V12 intervals. The intervening frames are omitted. The two negatives stand alone.":
      "V711 minus V12. Times under the pictures belong to the last frame of each exposure.");
  }
  get("film").oninput=get("window").oninput=get("contrast").oninput=draw;
  get("cover").onclick=()=>{hide=!hide;draw();};
  get("clipped").onclick=()=>{mark=!mark;draw();};
  get("earlier").onclick=()=>nudge("film",-1);
  get("later").onclick=()=>nudge("film",1);
  buttons("samples","i",i=>{get("film").value=i;draw();});
  return {show:draw,step:n=>nudge("film",n)};
})();

// The JPEG is a single stream in this edition of the authors' PDF. A
// different edition must have its registration checked before use.
async function getPlate(file) {
  const b=new Uint8Array(await file.arrayBuffer());
  const object=new TextEncoder().encode("193 0 obj");
  const find=(needle,start)=>{
    for(let i=start;i<=b.length-needle.length;i++)
      if(b[i]===needle[0] && needle.every((v,k)=>b[i+k]===v)) return i;
    throw Error("No figure at this address");
  };
  const start=find([255,216],find(object,0));
  const jpg=b.slice(start,find([255,217],start)+2);
  const digest=new Uint8Array(await crypto.subtle.digest("SHA-256",jpg));
  const hash=Array.from(digest,b=>b.toString(16).padStart(2,"0")).join("");
  if(hash!=="73d461799d5f76b3b9c5a6f36e2ba3890d8542836fbd1408c17b08b68b606f52")
    throw Error("Unrecognized plate");
  return URL.createObjectURL(new Blob([jpg],{type:"image/jpeg"}));
}

exhibits.pulses=(()=>{
  const times=["400 ns","500 ns","600 ns","700 ns","800 ns","1.8 µs","2.8 µs","3.3 µs","6.8 µs","100 µs","1 ms","10 ms"];
  const names=["53,160 lines","53 mates","1 forcing move"];
  let loading,plate,flipped=true,panel=7,view=1;
  function crop(box,src,x,y,w,h,W,H,flip) {
    const img=box.querySelector("img")||new Image();
    img.alt="";
    if(img.getAttribute("src")!==src)img.src=src;
    Object.assign(img.style,{width:100*W/w+"%",height:100*H/h+"%",left:-100*x/w+"%",top:-100*y/h+"%"});
    if(!img.parentElement)box.append(img);
    box.style.transform=flip?"rotate(180deg)":"";
  }
  function mount(box,i) {
    crop(box,plate,10+(i%4)*501.5,5+Math.floor(i/4)*479,481,422,2006,1436,flipped);
  }
  function pick(d) {
    panel=(panel+d+times.length)%times.length;
    draw();
  }
  function draw() {
    get("lab").hidden=!plate;
    get("loadPlate").hidden=!!plate;
    for(const id of ["invert","prevTrial","nextTrial","trials"])get(id).hidden=!plate;
    txt("interval",plate?times[panel]+" between pulses":"Figure 4");
    txt("treeName","5…Bxd1 · "+names[view]);
    crop(get("tree"),"../../figures/in-plain-sight.jpg",232+376*view,126,368,326,1400,1010,false);
    if(plate) {
      mount(get("lab"),panel);
      txt("invert",flipped?"Turn right side up":"Turn it over");
      for(const [i,b] of Array.from(get("trials").children).entries()) {
        mount(b.firstElementChild,i);pressed(b,i===panel);
      }
    }
    choice("choices","tree",view);
  }
  for (const [i,time] of times.entries()) {
    const b=document.createElement("button");
    b.innerHTML='<div class="crop"></div>'+time;
    b.onclick=()=>{panel=i;draw();};
    get("trials").append(b);
  }
  for(const [i,name] of names.entries()) {
    const b=document.createElement("button");
    b.textContent=name;b.dataset.tree=i;
    get("choices").append(b);
  }
  buttons("choices","tree",i=>{view=Number(i);draw();});
  get("invert").onclick=()=>{flipped=!flipped;draw();};
  get("prevTrial").onclick=()=>pick(-1);
  get("nextTrial").onclick=()=>pick(1);
  get("paper").onchange=async e=>{
    const file=e.target.files[0];
    if(!file)return;
    try {
      plate=await getPlate(file);
      draw();
    } catch {
      txt("pdfError","Use the original PDF from arXiv, version 2, or mount it with archive.js as described in the notes.");
    }
  };
  function show() {
    if(!loading && !plate) loading=loadScript("local-plate.js")
      .then(()=>{plate=window.localPlate;draw();}).catch(()=>draw());
    draw();
  }
  return {show,step:pick};
})();
