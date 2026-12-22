// The drawings and the reader use the same row of the walk.
const View=(()=>{
  'use strict';
  const {size:N,directions:B}=AntSky;
  const palette=Uint32Array.from({length:256},(_,i)=>0xff000000+i*0x10101);

  function make(source,aim){
    const book=source?{source}:Threads.receive();
    const prints=[];
    const mode={aim,art:!!source,marks:false,local:!source,lens:false};
    let g,scale,raster,bytes,plain,divided,coarse,film,paper;

    function resize(w,h,s){
      scale=s;
      g=source?BottlePrint.geometry(w,h,mode.aim):Threads.geometry(w,h);
      raster=new ImageData(w,h);
      bytes=new Uint32Array(raster.data.buffer);
      plain=divided=coarse=paper=film=null;
      update();
    }
    function turn(aim){
      if(!source||mode.aim===aim)return;
      mode.aim=aim;
      g=BottlePrint.geometry(g.w,g.h,aim);
      film=null;
      update();
    }
    function update(){
      if(source){
        if(!film){
          const exposure=BottlePrint.expose(source,g,mode.aim,mode.marks);
          book.rows=exposure.rows;
          film=exposure.ink;
        }
        return;
      }
      if(mode.art){
        if(!paper)paper=SkyPlate.ground(g.w,g.h);
        const index=Number(mode.marks);
        if(!prints[index])prints[index]=SkyPlate.print(SkyPlate.receive(mode.marks));
        film=prints[index];
      }else if(mode.marks){
        if(!coarse){
          coarse=new Uint8Array(g.w*N);
          for(let k=0;k<N;k++)for(let i=0;i<B;i++)
            coarse.fill(Threads.shade(book.rows[k][i]),k*g.w+g.x[i],k*g.w+g.x[i+1]);
        }
        film=coarse;
      }else if(mode.local){
        if(!divided)divided=Threads.expose(book,g,true);
        film=divided;
      }else{
        if(!plain)plain=Threads.expose(book,g,false);
        film=plain;
      }
    }
    function change(code){
      const grouped=mode.marks;
      switch(code){
        case 'KeyC':mode.art=!mode.art;break;
        case 'KeyD':mode.marks=!mode.marks;break;
        case 'KeyP':
          if(mode.art||mode.marks)mode.art=mode.marks=false;
          else if(!source)mode.local=!mode.local;
          break;
        case 'KeyL':mode.lens=!mode.lens;break;
      }
      if(source&&grouped!==mode.marks)film=null;
      update();
    }
    function reading(c,first,point){
      const {w,h}=g;
      const {k,s,j}=g.pick(first,point);
      const line=book.rows[k],cuts=g.x,n=line[s];
      c.fillStyle='black';c.fillRect(0,0,w,h);
      const sign=j<h/2?1:-1;
      const peak=Math.max(...line);
      let pitch=Math.min(h*.006,5*scale);
      if(source&&peak)pitch=Math.min(pitch,h*.25/peak);
      for(let m=0;m<line.length;m++) {
        const a=cuts[m],b=cuts[m+1],len=line[m];
        if(!len)continue;
        const off=Math.max(0,Math.floor((b-a)*.2));
        c.fillStyle=m===s?'#fff':'#bbb';
        const top=Math.round(Math.max(pitch*.5,Math.min(h-pitch*(len-.5),j-pitch*(len-1)/2)));
        for(let z=0;z<len;z++)c.fillRect(a+off,Math.round(top+pitch*z),Math.max(1,b-a-2*off),Math.max(1,Math.round(pitch*.52)));
      }
      const x=source?g.column(point)+.5:(cuts[s]+cuts[s+1])*.5;
      const gap=Math.max(32*scale,Math.min(h*.31,pitch*peak*.56+20*scale));
      const at=j+sign*gap;
      c.fillStyle='white';
      c.fillRect(Math.floor(x),at,Math.max(1,Math.round(scale)),sign*8*scale);
      const where=source?'Call '+source.frame(k).calls+' · eye '+k:'Eye '+k;
      const msg=where+' · mark '+s+' · '+n+(n===1?' arrival':' arrivals');
      c.font=(Math.min(16,w/scale/20)*scale)+'px Georgia, serif';
      c.textAlign='center';c.textBaseline='middle';
      const pad=Math.min(w/2,c.measureText(msg).width/2+scale*8);
      const label=Math.max(pad,Math.min(w-pad,x));
      c.fillText(msg,label,at+sign*25*scale,w-12*scale);
      if(source){
        const pixel=film[k*w+g.column(point)];
        const aim=mode.aim==='all'?'360°':mode.aim;
        c.fillStyle='#ffdc9d';
        c.fillText(aim+' · '+pixel+' in this pixel',label,at+sign*46*scale,w-12*scale);
      }
    }
    function magnify(c,point){
      const {w,h}=g;
      const z=6,n=Math.floor(Math.min(.44*h,.44*w,320*scale)/z);
      if(n<4)return;
      const x=Math.round(point.x*(w-n)),y=Math.round(point.y*(h-n));
      const u=Math.round(point.x*(w-n*z));
      // Leave the enlarged patch clear of a fingertip, including at the edges.
      const gap=Math.min(28*scale,h/2-n*z);
      const v=Math.round(point.touch ? point.y*h+(point.y<.5?gap:-gap-n*z) : point.y*(h-n*z));
      c.save();
      c.imageSmoothingEnabled=false;
      c.drawImage(c.canvas,x,y,n,n,u,v,n*z,n*z);
      c.strokeStyle='white';c.lineWidth=1;c.strokeRect(u-.5,v-.5,n*z+1,n*z+1);
      c.restore();
    }
    function start(time){return source?g.y[Math.floor(time)]:Math.round(time*g.pitch)%g.height}
    function shift(time,point,dx,dy){
      const first=start(time);
      g.shift(first,point,dx,dy);
      if(source&&mode.marks&&dx){
        const {s}=g.pick(first,point);
        point.x=(Math.floor((g.x[s]+g.x[s+1])/2)+.5)/g.w;
      }
    }
    function draw(c,time,alone,point){
      const {w,h,pitch,owner}=g;
      const first=start(time);
      if(alone){reading(c,first,point);return}
      if(mode.art&&!source)SkyPlate.draw(c,paper,film,first/pitch,pitch);
      else{
        const colours=source?(mode.art?BottlePrint.colour:BottlePrint.plain):palette;
        for(let y=0,i=0;y<h;y++){
          const j=g.row(first,y);
          let x=(source||mode.marks?owner[j]:j)*w,stop=x+w;
          while(x<stop)bytes[i++]=colours[film[x++]];
        }
        c.putImageData(raster,0,0);
      }
      if(mode.lens)magnify(c,point);
    }
    return {resize,draw,change,turn,mode,shift};
  }
  return {make};
})();
