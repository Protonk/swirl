(() => {
  'use strict';
  const $=id=>document.getElementById(id), tau=2*Math.PI;
  const paper='#f8f6f0', red='#ac361d', ink='#1f292b', pale='#c4c6bd';
  const motion=matchMedia('(prefers-reduced-motion: reduce)');
  let positions,drag;
  let trial='five',alternate=false,routes,stations,polygons;
  let playing=!motion.matches,frame,last,face=0,step=0,elapsed=0;
  const buttons=[...document.querySelectorAll('[data-trial]')];

  function ring(n,x,y,r,sense){
    return Array.from({length:n},(_,i)=>[x+sense*r*Math.sin(tau*i/n),y-r*Math.cos(tau*i/n)]);
  }
  const mix=([x,y],[a,b],f)=>[x+(a-x)*f,y+(b-y)*f];
  const line=([x,y],[u,v],c,w,dash='')=>'<line x1="'+x+'" y1="'+y+'" x2="'+u+
    '" y2="'+v+'" stroke="'+c+'" stroke-width="'+w+'" stroke-dasharray="'+dash+'"/>';
  const dot=([x,y],r,c,edge)=>'<circle cx="'+x+'" cy="'+y+'" r="'+r+
    '" fill="'+c+'" stroke="'+edge+'" stroke-width="1.6"/>';
  const text=([x,y],v,cl='')=>'<text x="'+x+'" y="'+y+'" class="'+cl+
    '" dominant-baseline="central">'+v+'</text>';
  const same=([i,j],[u,v])=>i===u&&j===v||i===v&&j===u;

  function preset(){
    const n=trial==='four'?4:5;
    positions=trial==='inside'?Roads.inside.map(([x,y])=>[48+32*x,296-30*y]):
      ring(n,180,n===5?169:159,134,-1).map(p=>p.map(Math.round));
    arrange();
  }
  function layout(ps){return Roads.plane(ps.map(([x,y])=>[x,-y]))}
  function arrange(base=layout(positions)){
    const square=trial==='four', inside=base.hull===3;
    routes=alternate?(square?Roads.complete(base.order,()=>1):Roads.nine(!inside)):base;
    const {faces,n,e,chi,orientable}=routes;
    const many=n===9;
    stations=many?ring(n,180,159,134,-1):positions;
    $('network').classList.toggle('movable',!many);
    $('dragHint').textContent=many?'The order at each number comes from its ring.':
      'Drag a station · '+base.hull+' on the outside';
    polygons=faces.map((f,i)=>{
      if(many)return ring(f.length,29+60*(i%6),45+78*Math.floor(i/6),21,1);
      if(faces.length>2)return ring(f.length,93+174*(i%2),83+154*Math.floor(i/2),53,1);
      if(faces.length===2)return ring(f.length,94+172*i,159,67,1);
      return ring(f.length,180,160,128,1);
    });
    for(const b of buttons)b.setAttribute('aria-pressed',b.dataset.trial===trial);
    $('more').textContent=square?(alternate?'Reverse on every road':'Keep the same sense'):
      many?'Five stations':'Nine stations';
    $('instruction').textContent=many?'Read the roads in the order given by the nine rings below. A solid road keeps your turning sense. A dashed one reverses it.':
      orientable?'Look back along the road you came by. Always take the next road widdershins.':
      'Look back along the road you came by. Take the next road widdershins. Reverse your sense of turning each time you travel.';
    $('next').hidden=faces.length<2;
    $('roadTitle').textContent=e+' roads';
    $('faceTitle').textContent=faces.length===1?'One boundary':faces.length+' boundaries';
    $('total').textContent='χ = '+n+' − '+e+' + '+faces.length+' = '+String(chi).replace('-','−');
    $('answer').textContent=square?(orientable?(inside?'Sphere':'Torus'):(inside?'Projective plane':'Klein bottle')):'Nonorientable genus '+(2-chi);
    const starts=faces[0].filter((_,i)=>i%4===0).map(([v])=>v);
    $('article').textContent=square&&inside?(orientable?
      'With a station inside the triangle, keeping the same sense gives four triangular faces.':
      'The station inside the triangle gives three four-step journeys. Each road still reverses the turning sense.'):
      square?(orientable?
      'Keeping the same sense makes a four-step and an eight-step journey. The number of faces stays the same.':
      'Two six-step journeys use both sides of every road. Try keeping the same sense of turning.'):
      many?(inside?'All 36 roads belong to pairs of triangles. Each station has eight neighbours.':
      'Follow 0 → 1 → 2 → 0 → 1 → 3 → 0. This single face occupies both sides of road 01. Every other face is a triangle.'):
      inside?'Two stations lie inside the triangle. The roads are the same ten pairs. Their order at the stations now gives two ten-step journeys.':
      base.hull===4?'One station lies inside the quadrilateral. A single twenty-step journey still uses both sides of every road.':
      'Follow '+Roads.walk(faces[0]).slice(0,5).join(' → ')+'. Repeat those four moves from each new start. The five starts are '+starts.join(', ')+'. One journey uses both sides of every road.';
    const nine=Roads.nine(square||!inside);
    $('rings').textContent=(inside&&!square?'Genus 5':'Genus 6')+' · Nine stations\n\n'+nine.order.map((r,i)=>
      i+'   '+r.map(j=>j+(nine.transport[i][j]===1?'+':'−')).join(' ')).join('\n');
    select(0,0);
  }

  function select(f,i){
    face=f;step=i;elapsed=0;
    const word=Roads.walk(routes.faces[face]);
    $('log').innerHTML=word.slice(0,-1).map((v,j)=>'<button aria-label="Travel '+v+' to '+word[j+1]+
      '" aria-current="'+(j===step)+'">'+v+'</button>').join('')+'<span>→ '+word.at(-1)+'</span>';
    const [a,b,s]=routes.faces[face][step],next=word[(step+2)%(word.length-1)];
    $('status').textContent='Face '+(f+1)+'  ·  '+a+' → '+b+'  ·  '+(s===1?'widdershins':'clockwise')+' to '+next;
    const {n,transport,faces}=routes;
    let graph='',chart='';
    const dash=(i,j)=>n===9&&transport[i][j]===-1?'4 3':'';
    for(let i=0;i<n;i++)for(let j=i+1;j<n;j++)
      graph+=line(stations[i],stations[j],pale,1.25,dash(i,j));
    for(let j=0;j<step;j++){
      const [u,v]=faces[f][j];
      graph+=line(stations[u],stations[v],ink,1.75,dash(u,v));
    }
    graph+=line(stations[a],stations[b],red,3,dash(a,b));
    for(let j=0;j<n;j++)
      graph+=dot(stations[j],16,j===a?ink:paper,j===b?red:ink)+text(stations[j],j,j===a?'place':'');
    for(const [m,walk] of faces.entries()){
      const ps=polygons[m];
      for(let j=0;j<ps.length;j++){
        const marked=same(walk[j],[a,b]),active=m===f&&j===step;
        const end=ps[(j+1)%ps.length];
        chart+=line(ps[j],end,marked?red:m===f&&j<step?ink:pale,marked?3:1.8,marked&&!active?'3 2':'');
      }
      const centre=ps.reduce(([x,y],[u,v])=>[x+u/ps.length,y+v/ps.length],[0,0]);
      for(const [j,p] of ps.entries()){
        const v=walk[j][0];
        chart+=dot(p,n===9?2:3,ink,ink);
        const radius=faces.length>2?53:faces.length===2?67:128;
        chart+=text(mix(centre,p,n===9?1.43:1+17/radius),v,n===9?'many':'');
      }
    }
    $('network').innerHTML=graph+'<g id="ant"></g>';
    $('boundary').innerHTML=chart+'<g id="pen"></g>';
    draw();
  }
  function draw(){
    const [a,b]=routes.faces[face][step],ps=polygons[face];
    const f=Math.min(1,elapsed/1000);
    const u=stations[a],v=stations[b],margin=Math.min(.43,21/Math.hypot(v[0]-u[0],v[1]-u[1]));
    $('ant').innerHTML=dot(mix(u,v,margin+f*(1-2*margin)),6,red,paper);
    $('pen').innerHTML=dot(mix(ps[step],ps[(step+1)%ps.length],f),routes.n===9?4:6,red,paper);
  }
  function nextFace(){select((face+1)%routes.faces.length,0)}
  function advance(){if(step+1<routes.faces[face].length)select(face,step+1);else nextFace()}
  function tick(now){
    if(last!==null)elapsed+=Math.min(now-last,125);
    last=now;
    if(elapsed>=1170)advance();else draw();
    frame=requestAnimationFrame(tick);
  }
  function play(on){
    playing=on;last=null;
    $('run').textContent=on?'Pause':'Play';
    cancelAnimationFrame(frame);
    if(on&&!document.hidden)frame=requestAnimationFrame(tick);
  }
  for(const b of buttons)b.onclick=()=>{trial=b.dataset.trial;alternate=false;preset()};
  $('more').onclick=()=>{alternate=!alternate;arrange()};
  $('run').onclick=()=>play(!playing);
  $('step').onclick=()=>{play(false);advance()};
  $('next').onclick=()=>{play(false);nextFace()};
  $('reset').onclick=()=>{play(false);preset()};
  $('log').onclick=e=>{
    const j=[...$('log').children].indexOf(e.target);
    if(e.target.tagName==='BUTTON'){play(false);select(face,j)}
  };
  document.addEventListener('visibilitychange',()=>play(playing));
  motion.addEventListener('change',()=>play(!motion.matches));
  // Work in integer diagram positions. Stop at the last legal drawing
  // if the pointer puts two stations together or three on one line.
  const network=$('network');
  function local(e){
    const p=new DOMPoint(e.clientX,e.clientY).matrixTransform(network.getScreenCTM().inverse());
    return [Math.round(p.x),Math.round(p.y)];
  }
  network.addEventListener('pointerdown',e=>{
    if(!e.isPrimary||e.button!==0||routes.n===9)return;
    const [x,y]=local(e),j=positions.findIndex(([a,b])=>Math.hypot(a-x,b-y)<25);
    if(j<0)return;
    network.setPointerCapture(e.pointerId);
    drag={j,id:e.pointerId,playing};play(false);
  });
  network.addEventListener('pointermove',e=>{
    if(!drag||e.pointerId!==drag.id)return;
    const [x,y]=local(e),ps=positions.slice();
    const u=Math.min(340,Math.max(20,x)),v=Math.min(300,Math.max(20,y));
    if(ps.some(([a,b],i)=>i!==drag.j&&Math.hypot(a-u,b-v)<40))return;
    ps[drag.j]=[u,v];
    let base;
    try{base=layout(ps)}catch(err){
      if(err.message==='Three points on a line')return;
      throw err;
    }
    positions=ps;arrange(base);
  });
  network.addEventListener('lostpointercapture',()=>{
    if(drag){play(drag.playing);drag=null}
  });
  preset();play(playing);
})();
