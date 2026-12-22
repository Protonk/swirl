// The drawings and the reader use the same row of the walk.
const View=(()=>{
  'use strict';
  const {size:N,directions:B}=AntSky;
  const palette=Uint32Array.from({length:256},(_,i)=>0xff000000+i*0x10101);

  function make(source,aim){
    const book={source},meeting=source?.alignment==='meeting';
    let joined;
    const prints=[];
    const mode={aim,art:true,marks:false,drawing:"raw",local:true,lens:false};
    let g,scale,raster,bytes,plain,divided,coarse,film,paper,raw,exposure;

    function resize(w,h,s){
      scale=s;
      g=mode.drawing==="raw"?BottlePrint.geometry(w,h,mode.aim):Threads.geometry(w,h);
      raster=new ImageData(w,h);
      bytes=new Uint32Array(raster.data.buffer);
      plain=divided=coarse=paper=film=raw=null;
      update();
    }
    function turn(aim){
      if(!source||mode.aim===aim)return;
      mode.aim=aim;
      g=BottlePrint.geometry(g.w,g.h,aim);
      film=raw=null;
      update();
    }
    function update(){
      if(!raw){
        exposure=BottlePrint.begin(source,g,mode.aim,mode.marks);
        if(!meeting)exposure.through(N-1);
        book.rows=exposure.rows;
        raw=exposure.ink;
      }
      if(mode.drawing==="raw"){film=raw;return;}
      if(mode.drawing==="plate"){
        if(!paper)paper=SkyPlate.ground(g.w,g.h);
        const index=Number(mode.marks);
        if(!prints[index])prints[index]=SkyPlate.print(SkyPlate.receive(mode.marks));
        film=prints[index];
        return;
      }
      if(!joined)joined=Threads.receive();
      if(mode.marks){
        if(!coarse){
          coarse=new Uint8Array(g.w*N);
          for(let k=0;k<N;k++)for(let i=0;i<B;i++)
            coarse.fill(Threads.shade(book.rows[k][i]),k*g.w+g.x[i],k*g.w+g.x[i+1]);
        }
        film=coarse;
      }else if(mode.local){
        if(!divided)divided=Threads.expose(joined,g,true);
        film=divided;
      }else{
        if(!plain)plain=Threads.expose(joined,g,false);
        film=plain;
      }
    }
    function change(code){
      const grouped=mode.marks, previous=mode.drawing;
      switch(code){
        case 'KeyC':mode.art=!mode.art;break;
        case 'KeyD':mode.marks=!mode.marks;break;
        case 'KeyP':mode.drawing="raw";mode.art=mode.marks=false;break;
        case 'KeyJ':mode.drawing=mode.drawing==="joined"&&mode.local?"raw":"joined";mode.local=true;break;
        case 'KeyF':mode.drawing=mode.drawing==="joined"&&!mode.local?"raw":"joined";mode.local=false;break;
        case 'KeyG':mode.drawing=mode.drawing==="plate"?"raw":"plate";break;
        case 'KeyL':mode.lens=!mode.lens;break;
      }
      if(previous!==mode.drawing){
        // The earlier drawings retain their own stretch of the walk.
        g=mode.drawing==="raw"?BottlePrint.geometry(g.w,g.h,mode.aim):
          Threads.geometry(g.w,g.h);
        plain=divided=coarse=paper=film=null;
      }
      if(grouped!==mode.marks)raw=null;
      update();
    }
    function pick(first,point){
      if(!meeting)return g.pick(first,point);
      // The meeting observer sees earlier readings above her current
      // reading. Mirror the film coordinates while keeping the mark.
      const j=Math.min(g.h-1,Math.max(0,Math.floor(point.y*g.h)));
      const reading=g.pick(first,{x:point.x,y:(g.h-j-.5)/g.h});
      return {...reading,j};
    }
    function reading(c,first,point,time){
      const {w,h}=g;
      const {k,s,j}=pick(first,point);
      c.fillStyle='black';c.fillRect(0,0,w,h);
      if(meeting&&k>Math.floor(time)){
        c.fillStyle='white';c.font=(16*scale)+'px Georgia, serif';
        c.textAlign='center';c.textBaseline='middle';
        c.fillText('No acquired reading here.',w/2,h/2,w-12*scale);
        return;
      }
      const line=book.rows[k],cuts=g.x,n=line[s];
      const sign=j<h/2?1:-1;
      const peak=Math.max(...line);
      let pitch=Math.min(h*.006,5*scale);
      if(peak)pitch=Math.min(pitch,h*.25/peak);
      for(let m=0;m<line.length;m++) {
        const a=cuts[m],b=cuts[m+1],len=line[m];
        if(!len)continue;
        const off=Math.max(0,Math.floor((b-a)*.2));
        c.fillStyle=m===s?'#fff':'#bbb';
        const top=Math.round(Math.max(pitch*.5,Math.min(h-pitch*(len-.5),j-pitch*(len-1)/2)));
        for(let z=0;z<len;z++)c.fillRect(a+off,Math.round(top+pitch*z),Math.max(1,b-a-2*off),Math.max(1,Math.round(pitch*.52)));
      }
      const x=g.column(point)+.5;
      const gap=Math.max(32*scale,Math.min(h*.31,pitch*peak*.56+20*scale));
      const at=j+sign*gap;
      c.fillStyle='white';
      c.fillRect(Math.floor(x),at,Math.max(1,Math.round(scale)),sign*8*scale);
      const where=meeting?'Reading '+k:source?'Call '+source.frame(k).calls+' · eye '+k:'Eye '+k;
      const msg=where+' · mark '+s+' · '+n+(n===1?' arrival':' arrivals');
      c.font=(Math.min(16,w/scale/20)*scale)+'px Georgia, serif';
      c.textAlign='center';c.textBaseline='middle';
      const pad=Math.min(w/2,c.measureText(msg).width/2+scale*8);
      const label=Math.max(pad,Math.min(w-pad,x));
      c.fillText(msg,label,at+sign*25*scale,w-12*scale);
      {
        const pixel=raw[k*w+g.column(point)];
        const aim=meeting?(source.frame(k).note?'Shifted detector':'Original detector'):mode.aim==='all'?'360°':mode.aim;
        c.fillStyle='#ffdc9d';
        c.fillText(aim+' · '+pixel+(mode.drawing==='raw'?' in this pixel':' raw sights in this pixel'),label,at+sign*46*scale,w-12*scale);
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
    function start(time){
      const k=Math.floor(time);
      if(meeting)return (g.y[k+1]-g.h+g.height)%g.height;
      return mode.drawing==="raw"?g.y[k]:Math.round(time*g.pitch)%g.height;
    }
    function shift(time,point,dx,dy){
      const first=start(time);
      if(meeting){
        g.shift(first,point,dx,0);
        point.y=Math.max(0,Math.min(1,point.y+dy*g.pitch/g.h));
      }else g.shift(first,point,dx,dy);
      if(mode.marks&&dx){
        const {s}=pick(first,point);
        point.x=(Math.floor((g.x[s]+g.x[s+1])/2)+.5)/g.w;
      }
    }
    function draw(c,time,alone,point){
      const {w,h,pitch,owner}=g;
      const first=start(time);
      if(meeting)exposure.through(Math.floor(time));
      if(alone){reading(c,first,point,time);return}
      if(mode.drawing==="plate")SkyPlate.draw(c,paper,film,first/pitch,pitch);
      else{
        const colours=mode.drawing==="raw"?(mode.art?BottlePrint.colour:BottlePrint.plain):palette;
        for(let y=0,i=0;y<h;y++){
          const j=g.row(first,meeting?h-1-y:y);
          if(meeting&&owner[j]>Math.floor(time)){
            bytes.fill(0xff000000,i,i+w);i+=w;continue;
          }
          let x=(mode.drawing==="raw"||mode.marks?owner[j]:j)*w,stop=x+w;
          while(x<stop)bytes[i++]=colours[film[x++]];
        }
        c.putImageData(raster,0,0);
      }
      if(mode.lens)magnify(c,point);
    }
    return {resize,draw,change,turn,mode,shift,pick:(time,point)=>pick(start(time),point),
      acquired:time=>book.rows[Math.floor(time)]};
  }
  return {make};
})();
