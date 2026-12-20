// Each line is a different eye, and each column a compass division.
const View = (() => {
  'use strict';
  const {lap,fleck,sample}=SkyPlate;
  const {directions}=AntSky;

  function surface(w,h) {
    const canvas=document.createElement('canvas');
    canvas.width=w; canvas.height=h;
    return canvas;
  }

  function ground(w,h) {
    const page=surface(w,h);
    const g=page.getContext('2d');
    const grad=g.createLinearGradient(0,0,w,h);
    grad.addColorStop(0,'#030613');
    grad.addColorStop(.47,'#09162b');
    grad.addColorStop(1,'#050a18');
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
    const bank=Shore.bank(), spark=gleam();
    let w,h,paper,span,pixel;

    function resize(width,height,scale) {
      w=width; h=height; pixel=scale;
      paper=ground(w,h);
      span=Math.min(700,Math.round(245+245*h/w));
    }

    function sky(c,time) {
      c.drawImage(paper,0,0);
      c.save();
      c.globalCompositeOperation='lighter';
      const scale=h/span;
      const t=Math.floor(time/lap);
      for (let tile=t;tile>=t-1;tile--) {
        const base=h+((tile+1)*lap-time)*scale;
        if (base<=0) continue;
        const x=tile%2===0?0:-w*.5;
        c.drawImage(film,x,base-lap*scale,w,lap*scale);
        if (x) c.drawImage(film,x+w,base-lap*scale,w,lap*scale);
      }
      c.restore();
    }

    function sight(c,reading,y) {
      const {counts,turn,slot,n}=reading;
      const unit=w/directions, x=(slot+.5)*unit;
      c.save();
      c.fillStyle='#71674e';
      c.fillRect(0,y-pixel/2,w,pixel);
      c.globalCompositeOperation='lighter';
      for (let i=0;i<directions;i++) {
        if (!counts[i]) continue;
        const at=((i+turn)%directions+.5)*unit;
        const d=Math.sqrt(counts[i])*Math.min(18*pixel,unit*4);
        c.drawImage(spark,at-d/2,y-d/2,d,d);
      }
      c.restore();
      bank(c,counts,turn,w,h,y,slot);
      const sign=y>h*.5 ? -1 : 1;
      const gap=Math.min(h*.35,Math.max(68*pixel,Math.min(unit*25,h*.25)));
      c.fillStyle='#ffdc9d';
      c.fillRect(x-pixel/2,y+sign*gap,pixel,-sign*14*pixel);
      c.beginPath(); c.arc(x,y+sign*gap,1.8*pixel,0,2*Math.PI); c.fill();
      c.font='italic '+19*pixel+'px Georgia, serif';
      c.textAlign='center'; c.textBaseline='middle';
      const msg=n===1?'1 arrival':n+' arrivals', pad=c.measureText(msg).width/2+10*pixel;
      c.fillText(msg,Math.max(pad,Math.min(w-pad,x)),y+sign*(gap+18*pixel));
    }

    function draw(c,time,veil,point) {
      sky(c,time);
      if (veil<=0) return;
      c.save();
      c.fillStyle='#020612';
      c.globalAlpha=.93*veil;
      c.fillRect(0,0,w,h);
      c.globalAlpha=veil;
      sight(c,sample(lines,time,span,point.x,point.y),point.y*h);
      c.restore();
    }
    return {resize,draw,span:()=>span};
  }
  return {make};
})();
