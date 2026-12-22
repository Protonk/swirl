// One sight adds one to one column of its own reading. No neighbouring
// reading, distance, previous frame or browser line rasterizer is involved.
const BottlePrint=((eye,threads,bottle)=>{
  'use strict';
  function geometry(w,h,view){
    // Keep whole readings, even on a display taller than the walk.
    return threads.geometry(w,h,bottle.marks(view),eye.size*Math.ceil(h/eye.size));
  }
  function begin(source,g,view,group){
    // Even a full 65,536-character paper has fewer than 11,000 slips.
    // When there are more than 300, only the home face is unfolded.
    const {w,x}=g,ink=new Uint16Array(w*eye.size),rows=[];
    function through(last){
      for(let k=rows.length;k<=last&&k<eye.size;k++){
        const base=k*w;
        const deposit=(s,numerator,denominator)=>{
          const left=x[s],right=x[s+1];
          const column=left+Math.floor(group ? (right-left)/2 : numerator*(right-left)/denominator);
          ink[base+Math.min(right-1,column)]++;
        };
        rows.push(source ? source.look(k,(s,id,offset)=>deposit(s,offset,1),view) :
          eye.look(k,(s,d,side,r)=>deposit(s,(128*side+r)%(2*r),2*r)));
      }
    }
    return {ink,rows,through};
  }
  function expose(source,g,view,group){
    const exposure=begin(source,g,view,group);
    exposure.through(eye.size-1);
    return {ink:exposure.ink,rows:exposure.rows};
  }

  // Colour records how many sights land together. Keep the counts before
  // this conversion, including when more than 255 arrive at one pixel.
  function palette(colour){
    const shades=new Uint32Array(65536);
    shades[0]=0xff000000;
    for(let n=1;n<shades.length;n++){
      const t=1/Math.sqrt(n);
      const grey=Math.round(255-105*t);
      const r=Math.round(255-180*t*t),g=Math.round(255-95*t),b=Math.round(106+149*t);
      shades[n]=0xff000000+(colour?r+256*g+65536*b:grey*0x10101);
    }
    return shades;
  }
  return {geometry,begin,expose,colour:palette(true),plain:palette(false)};
})(...(typeof module==='undefined'?[AntSky,Threads,Bottle]:
  [require('../road.js'),require('../threads.js'),require('./bottle.js')]));
if(typeof module!=='undefined')module.exports=BottlePrint;
