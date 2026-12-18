"use strict";

exhibits.witness=(()=>{
  let rolls, key="", edit="none", at=false, enlarged=false, shot, original, first;
  const canvas=get("map"), edits={none:null,near:{site:Ink.other,bits:4},at:{site:Ink.A,bits:8}};
  const word=x=>x.toString(2).padStart(6,"0");
  const read=x=>x?"yes":"no";
  const complete=(row,against)=>["a","aOut","ink"].every(k=>row[k]===against[k]);
  const oneOf=(n,k)=>n===1?k:k+"s";
  const incoming=(v,t)=>v?digits(t)+" · "+word(v):"";
  function trace(log,t,name) {
    const rows=[];
    for(let i=0;i<=t;i++) if(log[i][name]) rows.push(incoming(log[i][name],i));
    return rows.length?rows.join("<br>"):"No ones";
  }

  function plan(t) {
    const w=canvas.clientWidth,h=canvas.clientHeight;
    // Orthographic, no time lift. Centre the lens near the changed mark.
    const zoom=enlarged?27:1.27;
    const scale=zoom*Math.min(w/287,h/290);
    const centre=at?Ink.A:Ink.B;
    const [bx,by]=Print.point(centre);
    const opts={t,span:enlarged?3:180,panX:enlarged?-(bx+1)*scale:0,
       panY:(enlarged?(by-.6)*scale:0)-14,zoom,yaw:0,tilt:Math.PI/2,
       flow:0,glow:!enlarged,plan:true,dots:false};
    const cam=Print.draw(canvas,[[shot.frames,Print.cold]],opts);
    const g=canvas.getContext("2d");
    const xy=v=>cam(...Print.point(v),t);
    if(enlarged) {
      g.fillStyle="#728f9660";
      for(let i=-8;i<=8;i++) for(let j=-8;j<=8;j++) {
        const [x,y]=xy(centre+i+j*Ink.side);
        g.beginPath();g.arc(x,y,1.8,0,2*Math.PI);g.fill();
      }
      for(let i=Math.max(0,t-2);i<=t;i++) {
        for(const u of shot.frames[i]) {
          const [x,y]=xy(u>>6);
          if(x< -scale||x>w+scale||y< -scale||y>h+scale) continue;
          for(let m=u&63;m;m&=m-1) {
            const d=31-Math.clz32(m&-m);
            const [xx,yy]=xy((u>>6)+Ink.dx[d]+Ink.side*Ink.dy[d]);
            const f=(i===t?.56:1);
            g.lineWidth=i===t?2.3:3.2;
            g.strokeStyle="rgba(112,207,255,"+f+")";
            g.beginPath();g.moveTo(x,y);g.lineTo(xx,yy);g.stroke();
            g.fillStyle=g.strokeStyle;
            g.beginPath();g.arc(xx,yy,4,0,Math.PI*2);g.fill();
          }
        }
      }
      // Only the old departures missing from the edited exposure.
      if(edit!=="none" && first>=0 && first<=t && t-first<=2) {
        const v=at?Ink.A:Ink.other;
        const atHouse=frame=>(frame.find(u=>(u>>6)===v)||0)&63;
        const lost=atHouse(original.frames[first])&~atHouse(shot.frames[first]);
        const [x,y]=xy(v);
        g.save();g.strokeStyle="#ffbd72";g.setLineDash([4,4]);g.lineWidth=2;
        for(let d=0;d<6;d++) if(lost&(1<<d)) {
          const [xx,yy]=xy(v+Ink.dx[d]+Ink.side*Ink.dy[d]);
          g.beginPath();g.moveTo(x,y);g.lineTo(xx,yy);g.stroke();
        }
        g.restore();
      }
    }
    function circle(v,label,color,dy) {
      const [x,y]=xy(v);
      g.save();g.strokeStyle=color;g.lineWidth=1.5;g.fillStyle=color;
      g.beginPath();g.arc(x,y,10,0,2*Math.PI);g.stroke();
      g.shadowBlur=5;g.shadowColor="#000";
      g.textAlign="center";g.font="italic 23px Georgia, serif";g.fillText(label,x,y+dy);
      g.restore();
    }
    if(enlarged && !at) circle(Ink.other,edit==="near"?"61":"57","#ffc074",33);
    if(!enlarged || at) circle(Ink.A,"A","#80ecde",-18);
    if(!enlarged || !at) circle(Ink.B,"B","#ffc074",enlarged?-18:33);
    txt("lens",enlarged?"See both":"Magnify "+(at?"A":"B"));
    document.querySelector("#witness .stamp").textContent=enlarged?
       (at?"A":"B")+" · "+digits(Math.max(0,t-2))+" – "+digits(t):"Opening 077 · plan";
  }
  function examine() {
    if(current!=="witness")return;
    if(!rolls) rolls=Array.from({length:Ink.last+1},(_,d)=>Ink.run(77,d,true,null,true,Ink.last+1).log);
    const t=number("when"),d=number("delay");
    if(key!==d+"/"+edit) {
      key=d+"/"+edit;
      original=Ink.run(77,d,true,null,false,Ink.last+1);
      shot=edit==="none"?original:Ink.run(77,d,true,edits[edit],false,Ink.last+1);
      if(edit!=="none") first=shot.frames.findIndex((f,i)=>Ink.xor(f,original.frames[i]).length);
    }
    plan(t);
    rail("when","cut",digits(t));
    rail("delay","delayOut",d||"alone");
    txt("trialID",d?"Delay "+digits(d):"One call");
    choice("cases","d",d);choice("cuts","t",t);
    choice("edits","edit",edit);
    get("before").disabled=!t;get("after").disabled=t===Ink.last;
    const {ink,b,read:yes,met}=shot.log[t];
    const m=word(ink);
    get("receipts").innerHTML='<div class="blue">A · mark<br><b>'+m.slice(0,2)+"<em>"+m[2]+"</em>"+m.slice(3)+
       '</b></div><div class="gold">B · incoming<br><b>'+word(b)+'</b></div>';
    get("answer").innerHTML=row("A says",read(yes),"blue")+row("A meeting at B by "+digits(t),read(met),"gold");
    let change="";
    if(edit==="near") {
      const same=shot.log.slice(0,t+1).every((r,i)=>complete(r,original.log[i]));
      change="Mark 57 becomes 61. "+(same?"A’s entire record still agrees.":"A’s record has also changed.")+" ";
    } else if(edit==="at") {
      change="Mark 11 becomes 3. "+(first<0||first>t?"Every departure everywhere still agrees.":
        "First change in the mail at "+digits(first)+". A sent "+word(shot.log[first].aOut)+
        " in place of "+word(original.log[first].aOut)+".");
    }
    get("history").innerHTML=change+'<span class="ledger">Incoming at A and B through '+digits(t)+
      '</span><span class="mail"><span class="blue">'+trace(shot.log,t,"a")+
      '</span><span class="gold">'+trace(shot.log,t,"b")+'</span></span>';
    const bad=[];
    let meet=0;
    for(let gap=0;gap<512;gap++) {
      const r=(rolls[gap]||rolls[0])[t];
      if(r.read!==r.met) bad.push(gap);
      if(r.met) meet++;
    }
    const extra=edit==="none"?"":'<p>With this extra opening, '+(yes!==met?"the answer fails here.":"the answer here holds.")+'</p>';
    const err=bad.length?'<p>Missed '+oneOf(bad.length,"case")+' · '+bad.slice(0,4).map(g=>
      '<button data-d="'+g+'">'+(g||"alone")+'</button>').join(" ")+(bad.length>4?" …":"")+'</p>':"";
    get("score").innerHTML="<strong>"+(512-bad.length)+" / 512</strong> &nbsp; unedited belts agree"+
       '<p class="note">'+meet+' with a meeting, '+(512-meet)+' without.</p>'+err+extra;
  }
  get("lens").onclick=()=>{enlarged=!enlarged;examine();};
  get("when").oninput=get("delay").oninput=examine;
  get("before").onclick=()=>nudge("when",-1);
  get("after").onclick=()=>nudge("when",1);
  buttons("cuts","t",t=>{get("when").value=t;examine();});
  buttons("cases","d",d=>{get("delay").value=d;examine();});
  buttons("score","d",d=>{get("delay").value=d;edit="none";examine();});
  buttons("edits","edit",e=>{edit=e;if(e!=="none")at=e==="at";examine();});
  return {show:examine,resize:examine,step:n=>nudge("when",n)};
})();
