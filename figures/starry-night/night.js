(() => {
  'use strict';
  const sky=document.getElementById('sky'), ctx=sky.getContext('2d',{alpha:false});
  const watch=document.getElementById('watch');
  const reduced=matchMedia('(prefers-reduced-motion: reduce)');
  const total=Field.flow.LAST+1, interval=50;
  const receive=Field.receiver(Joints), winding=Field.windingReceiver();
  const read=Field.windowed(receive,57), wind=Field.windowed(winding,5);

  // A null position denotes the full exposure. Playback changes only
  // which readings enter the shutter. The eye already rides the shear.
  let position=null, playing=false;
  let view, paper, image, film, frame, previous, remainder=0;

  function print(sensitivity) {
    Ink.develop(paper,image.data,false,undefined,sensitivity);
    ctx.putImageData(image,0,0);
  }

  function paint(time) {
    if (position===null) {
      const stop=reduced.matches ? total : Math.min(total,paper.count+12);
      while (paper.count<stop) {
        const n=paper.count;
        // Retain just what Play needs to open its first shutter.
        Ink.expose(paper,view,n<57 ? read(n) : receive(n));
      }
      if (stop===total) {
        Ink.coils(paper,view,wind,0,total,10);
        print(1/16);
        sky.setAttribute('aria-busy','false');
      } else {
        print(paper.count/(16*total));
        frame=requestAnimationFrame(paint);
      }
      return;
    }
    // Keep the original pace. At a slow frame or when a tab returns,
    // let the viewer fall behind instead of skipping a stretch of sky.
    if (previous!==undefined) remainder+=Math.min(interval,Math.max(0,time-previous));
    previous=time;
    const ticks=Math.floor(remainder*256/interval);
    if (ticks) {
      remainder-=ticks*interval/256;
      position+=ticks/256;
      film.show(position);
      print(1/16);
    }
    frame=requestAnimationFrame(paint);
  }

  function prepare() {
    cancelAnimationFrame(frame);
    const w=sky.clientWidth, h=sky.clientHeight;
    const limit=position===null ? 4200000 : 2250000;
    const scale=Math.min(devicePixelRatio,Math.sqrt(limit/(w*h)));
    sky.width=Math.max(2,Math.round(w*scale));
    sky.height=Math.max(2,Math.round(h*scale));
    view=Field.opening(w<h);
    paper=Ink.paper(sky.width,sky.height);
    image=ctx.createImageData(sky.width,sky.height);
    sky.setAttribute('aria-busy',String(position===null));
    if (position===null) {
      film=null;
      frame=requestAnimationFrame(paint);
    } else {
      film=Ink.shutter(paper,view,read,wind,Infinity);
      film.show(position);
      print(1/16);
      if (playing) resume();
    }
  }

  function resume() {
    previous=undefined;
    frame=requestAnimationFrame(paint);
  }

  function controls() {
    watch.querySelector('span').textContent=playing?'Pause':'Play';
    watch.querySelector('path').setAttribute('d',playing?
      'M5 4h5v16H5ZM14 4h5v16h-5Z':'M6 4v16l14-8Z');
  }

  function toggle() {
    playing=!playing;
    controls();
    if (!playing) cancelAnimationFrame(frame);
    else if (position===null) {
      position=0;
      prepare();
    } else resume();
  }

  function reset() {
    playing=false;
    position=null;
    remainder=0;
    controls();
    prepare();
  }

  watch.addEventListener('click',toggle);
  document.getElementById('reset').addEventListener('click',reset);
  window.addEventListener('keydown',e=>{
    if (e.code!=='Space' || e.target instanceof HTMLButtonElement) return;
    e.preventDefault();
    if (!e.repeat) toggle();
  });
  window.addEventListener('resize',prepare);
  reset();
})();
