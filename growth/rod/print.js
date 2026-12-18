/* The observer's drawing. No pixel or projection parameter enters Ink. */
"use strict";
const Print = (() => {
  const cold = [64,172,255], warm = [255,143,45], light = [245,233,202];
  const tau = 2*Math.PI;
  function point(v) {
    const x = v%Ink.side-200, y = Math.floor(v/Ink.side)-200;
    return [x+y/2,y*Math.sqrt(3)/2];
  }

  // Height is a service number. A shear of that height is optional.
  // Horizontal harmonics follow the time integral of two decaying waves.
  function shifts(flow) {
    return Array.from({length:Ink.last+2},(_,t)=>{
      const z = tau*t/200;
      const a = 1.35*(1-Math.exp(-flow)), b = 1.8*(1-Math.exp(-4*flow))/4;
      return [24*(a*Math.sin(z)+b*Math.sin(2*z-.74)),
              24*(a*Math.cos(z)+b*Math.cos(2*z-.74))];
    });
  }

  function camera(w,h,o) {
    const p=Math.sin(o.tilt), q=Math.cos(o.tilt), c=Math.cos(o.yaw), s=Math.sin(o.yaw);
    const k = Math.min(w/287,h/(215*q+290*Math.abs(p)))*o.zoom;
    const shift = shifts(o.flow);
    return (x,y,t) => {
      const X=x+shift[t][0], Y=y+shift[t][1], Z=(t-90)*1.23;
      const across = X*c - Y*s, away = X*s + Y*c;
      const depth = away*q-Z*p;
      const scale = o.plan ? k : k*560/(560+depth);
      const dir = o.inverted ? -1 : 1;
      return [w*.5+dir*across*scale+o.panX,h*.5+dir*(-Z*q-away*p)*scale+o.panY,depth];
    };
  }
  const delta = Ink.dx.map((x,i)=>[x+Ink.dy[i]/2,Ink.dy[i]*Math.sqrt(3)/2]);
  function stroke(ctx,cam,frames,from,till,color,dots,bright) {
    const c = color.join(",");
    ctx.lineCap="round";
    ctx.lineJoin="round";
    ctx.globalCompositeOperation="lighter";
    for (let t=from;t<=till;t++) {
      const f = frames[t];
      if (!f.length) continue;
      const weight = Math.max(0,1-t/(till+1));
      const strength = Math.min(1,Math.pow(13/f.length,.62));
      ctx.beginPath();
      for(const v of f) {
        const [x,y] = point(v>>6);
        const a = cam(x,y,t);
        for(let mask=v&63; mask; mask &= mask-1) {
          const d=31-Math.clz32(mask&-mask), [dx,dy]=delta[d];
          const b=cam(x+dx,y+dy,t+1);
          if (dots) {ctx.moveTo(b[0],b[1]);ctx.lineTo(b[0]+.01,b[1]);}
          else {ctx.moveTo(a[0],a[1]);ctx.lineTo(b[0],b[1]);}
        }
      }
      const tip = t===till;
      ctx.lineWidth = tip ? (dots ? 3.2 : 1.6) : (dots ? 1.4 : .84+weight*weight*1.08);
      ctx.strokeStyle = "rgba("+c+","+(tip ? .48+strength*.45 : strength*(bright ? 1 : .76))+")";
      ctx.stroke();
    }
    ctx.globalCompositeOperation="source-over";
  }
  const exposure=()=>document.createElement("canvas");
  function draw(canvas, layers, o) {
    const r=Math.min(window.devicePixelRatio||1,2)* (o.scale||1);
    const w=canvas.clientWidth||800,h=canvas.clientHeight||600;
    const cw=Math.round(w*r), ch=Math.round(h*r);
    if(canvas.width!==cw||canvas.height!==ch){canvas.width=cw;canvas.height=ch;}
    const ctx=canvas.getContext("2d");
    const cam = camera(w,h,o);
    const plate = canvas.plate || (canvas.plate=exposure());
    if(plate.width!==cw || plate.height!==ch){plate.width=cw;plate.height=ch;}
    const g=plate.getContext("2d");
    g.setTransform(r,0,0,r,0,0);
    g.clearRect(0,0,w,h);
    for(const [film, color] of layers) {
      const start=Math.max(0,o.t-o.span+1);
      stroke(g,cam,film,start,o.t,color,o.dots,o.span<20);
    }
    ctx.setTransform(1,0,0,1,0,0);
    ctx.clearRect(0,0,cw,ch);
    ctx.globalCompositeOperation="lighter";
    if(o.glow) {
      for(const [blur,gain] of [[24,.88],[6,.8],[1.6,.82]]) {
        ctx.filter="blur("+blur*r+"px)";
        ctx.globalAlpha=gain;
        ctx.drawImage(plate,0,0);
      }
    }
    ctx.filter="none";ctx.globalAlpha=1;
    ctx.drawImage(plate,0,0);
    ctx.globalCompositeOperation="source-over";
    ctx.setTransform(r,0,0,r,0,0);
    return cam;
  }
  return {cold,warm,light,point,draw};
})();
