const View = (() => {
  'use strict';
  const {lap,fleck}=SkyPlate;

  function surface(w,h) {
    const canvas=document.createElement('canvas');
    canvas.width=w; canvas.height=h;
    return canvas;
  }

  function ground(w,h) {
    const page=surface(w,h);
    const g=page.getContext('2d');
    const grad=g.createLinearGradient(0,0,0,h);
    for (const [p,col] of [
      [0,'#030615'],[.34,'#071126'],[.57,'#192e48'],[.631,'#584f62'],
      [.651,'#b47668'],[.66,'#fcc088'],[.661,'#243c52'],[.691,'#142e42'],
      [.76,'#0b1c2c'],[1,'#01040e']
    ]) grad.addColorStop(p,col);
    g.fillStyle=grad;
    g.fillRect(0,0,w,h);
    const grain=g.getImageData(0,0,w,h);
    for(let i=0;i<w*h;i++) {
      const delta=(fleck(i)&31)/4-4;
      for(let c=0;c<3;c++) grain.data[4*i+c]+=delta;
    }
    g.putImageData(grain,0,0);
    return page;
  }

  function gleam() {
    const light=surface(80,80);
    const g=light.getContext('2d');
    const grad=g.createRadialGradient(40,40,0,40,40,40);
    for(const [f,color] of [[0,'#fffee2'],[.09,'#ffeab7ce'],[.28,'#ffb4646e'],[.6,'#ff81531f'],[1,'#ea5b1800']])
      grad.addColorStop(f,color);
    g.fillStyle=grad;
    g.fillRect(0,0,80,80);
    return light;
  }

  function make() {
    const lines=SkyPlate.receive(), film=SkyPlate.print(lines);
    const shore=Shore.bank(lines), spark=gleam();
    let w,h,edge,paper,reach,skySteps;

    function resize(width,height) {
      w=width; h=height;
      edge=Math.round(.66*h);
      paper=ground(w,h);
      reach=Math.min(104,Math.round(64+30*h/w));
      skySteps=Math.max(205,Math.min(510,Math.round(192+170*h/w)));
    }

    function sky(c,time) {
      c.save();
      c.beginPath(); c.rect(0,0,w,edge); c.clip();
      c.globalCompositeOperation='lighter';
      const scale=edge/skySteps;
      const t=Math.floor(time/lap);
      for (let tile=t;tile>=t-1;tile--) {
        const base=edge+((tile+1)*lap-time)*scale;
        if (base<0) continue;
        const x=tile%2===0?0:-w*.5;
        c.drawImage(film,x,base-lap*scale,w,lap*scale);
        if (x) c.drawImage(film,x+w,base-lap*scale,w,lap*scale);
      }
      c.restore();
    }

    function sight(c,time,alone) {
      const k=Math.floor(time), counts=lines[k&(lap-1)].counts;
      const unit=w/AntSky.directions;
      c.save();
      c.globalCompositeOperation='lighter';
      c.fillStyle=alone?'#282329':'#643515';
      c.fillRect(0,edge-1,w,2);
      for (let i=0;i<counts.length;i++) {
        const n=counts[i];
        if (!n) continue;
        const x=((i+(k&lap ? 128 : 0))%256+.5)*unit;
        const height=Math.sqrt(n)*Math.min(6,h/215);
        const d=height*(alone?5.8:3.4);
        c.globalAlpha=alone ? .32:.57;
        c.drawImage(spark,x-d/2,edge-d/2,d,d);
        if(x<d/2)c.drawImage(spark,x+w-d/2,edge-d/2,d,d);
        if(x>w-d/2)c.drawImage(spark,x-w-d/2,edge-d/2,d,d);
        c.globalAlpha=1;
        c.fillStyle=alone ? (n>=8?'#ffe2a7':'#8bc1d5') : '#fff2c8';
        c.beginPath();
        c.ellipse(x,edge,unit*.42,height*(alone?1:.29),0,0,2*Math.PI);
        c.fill();
      }
      c.restore();
    }

    function draw(c,time,veil=0) {
      if (veil<1) {
        c.drawImage(paper,0,0);
        sky(c,time);
        shore(c,w,h,edge,time,reach);
      }
      if (veil>0) {
        c.fillStyle='#030713';
        c.globalAlpha=veil;
        c.fillRect(0,0,w,h);
        c.globalAlpha=1;
      }
      sight(c,time,veil>.5);
    }
    return {resize,draw};
  }
  return {make};
})();
