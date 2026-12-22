// Develop all 2,048 readings. This sky has no half-turn shortcut. The eye
// counts every sight equally, the colour print lets distant copies fade.
const BottlePrint=(()=>{
  'use strict';
  const {directions:B,size:H}=AntSky;
  const W=1536;
  function print(book,marks){
    const {source}=book;
    const film=document.createElement('canvas');
    film.width=W;film.height=H;
    const c=film.getContext('2d',{alpha:false}),pixels=c.createImageData(W,H);
    const flux=new Float32Array(W*H);
    const prev=new Float64Array(source.width);
    const gain=1/Math.sqrt(source.lamps);
    book.rows=[];
    for(let k=0;k<H;k++){
      const join=k>0&&source.connects(k-1,k);
      const base=(H-1-k)*W;
      const row=source.look(k,(s,id,side,r,length)=>{
        const x=W*(marks?s+.5:side*B/(4*r)+.5)/B;
        const delta=join&&!marks?x-prev[id]:0;
        prev[id]=x;
        const span=delta-W*Math.round(delta/W);
        const n=Math.min(32,Math.ceil(Math.abs(span))+1);
        const light=gain*3/(1+.32*length*length)/n;
        for(let j=0;j<n;j++){
          const u=x-j*span/n;
          const ip=Math.floor(u),i=(ip+W)%W,a=u-ip;
          flux[base+i]+=light*(1-a);
          flux[base+(i+1)%W]+=light*a;
        }
        // Scatter just the grain. It never supplies a direction to the ant.
        const seed=SkyPlate.fleck(k*source.width+id);
        const v=(seed&1023)/1024;
        const offset=Math.round(28*(v-.5)**3*4);
        flux[base+((Math.floor(x)+offset+W)%W)]+=gain*(seed/4294967296)**22*.8;
      });
      book.rows.push(row);
    }
    // Two short exposures through a soft lens, one along each axis.
    const glow=new Float32Array(W*H);
    for(let y=0;y<H;y++){
      const p=y*W;
      let sum=0;
      for(let j=-4;j<4;j++)sum+=flux[p+(j+W)%W];
      for(let x=0;x<W;x++){
        sum+=flux[p+(x+4)%W];glow[p+x]=sum/9;sum-=flux[p+(x+W-4)%W];
      }
    }
    const curve=Uint8Array.from({length:4096},(_,i)=>Math.round(255*(1-Math.exp(-i/420))));
    const tone=x=>curve[Math.max(0,Math.min(4095,Math.round(x)))];
    for(let x=0;x<W;x++){
      let sum=0;
      for(let y=0;y<5;y++)sum+=glow[y*W+x];
      for(let y=0;y<H;y++){
        const p=y*W+x,v=flux[p],a=sum/9;
        pixels.data[4*p]=tone(195*v+310*a+70*v*v);
        pixels.data[4*p+1]=tone(365*v+680*a);
        pixels.data[4*p+2]=tone(525*v+1190*a);
        pixels.data[4*p+3]=255;
        if(y>=4)sum-=glow[(y-4)*W+x];
        if(y+5<H)sum+=glow[(y+5)*W+x];
      }
    }
    c.putImageData(pixels,0,0);
    return film;
  }
  function draw(c,paper,film,time,pitch){
    const h=paper.height,base=h+time*pitch;
    c.drawImage(paper,0,0);
    c.save();
    c.globalCompositeOperation='lighter';
    c.drawImage(film,0,base-H*pitch,paper.width,H*pitch);
    if(base>H*pitch)c.drawImage(film,0,base-2*H*pitch,paper.width,H*pitch);
    c.restore();
  }
  return {print,draw};
})();
