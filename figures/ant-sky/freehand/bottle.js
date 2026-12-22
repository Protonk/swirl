// Four in In Passing. The two boundary walks are checked against Sheets.model.
// A lift is a hexagon centre, a face, and the images of corners zero and one.
const Bottle=((paper,scale,eye)=>{
  'use strict';
  const walks=[[0,1,2,0,3,2],[1,2,3,1,0,3]];
  const mod=n=>((n%6)+6)%6;
  const corners=[[-1,-1],[1,-1],[2,0],[1,1],[-1,1],[-2,0]];
  const root3=Math.sqrt(3);
  const roads=walks.flatMap((w,f)=>w.map((a,j)=>({f,j,a,b:w[mod(j+1)]})));
  const mates=roads.map(r=>roads.find(s=>s!==r &&
    ((s.a===r.a && s.b===r.b)||(s.a===r.b && s.b===r.a))));

  // Lattice units are 1/2 horizontally and sqrt(3)/2 vertically.
  function cross(tile,j,peg=0){
    const {x,y,face,zero,sign}=tile;
    const p=mod(zero+sign*j),q=mod(p+sign);
    const road=mod(j+(face?peg:0));
    const mate=mates[6*face+road],same=mate.a===walks[face][road];
    const edge=mod(mate.j-(mate.f?peg:0));
    const turn=same?-sign:sign;
    return {
      x:x+corners[p][0]+corners[q][0],y:y+corners[p][1]+corners[q][1],
      face:mate.f,zero:mod((same?q:p)+3-turn*edge),sign:turn
    };
  }
  function unfold(rings,peg=0){
    const tiles=[{x:0,y:0,face:0,zero:0,sign:1}];
    const seen=new Set(['0,0']);
    let start=0;
    for(let r=0;r<rings;r++){
      const stop=tiles.length;
      for(let i=start;i<stop;i++)for(let j=0;j<6;j++){
        const t=cross(tiles[i],j,peg),key=t.x+','+t.y;
        if(seen.has(key))continue;
        seen.add(key);
        tiles.push(t);
      }
      start=stop;
    }
    return tiles;
  }
  function point(tile,u,inset){
    const v=mod(tile.zero+tile.sign*u),i=Math.floor(v),t=v-i;
    const a=corners[i],b=corners[mod(i+1)],r=1-2*inset/root3;
    return [(tile.x+r*(a[0]+t*(b[0]-a[0])))/2,
            (tile.y+r*(a[1]+t*(b[1]-a[1])))*root3/2];
  }

  // Turn the second face relative to the numbered roads. Its corner zero
  // meets the corner at the oldest table's Fibonacci index. All six
  // settings are isometric as unmarked surfaces. The lamps stay on the paper.
  function install(field,rings){
    const peg=field.tables.length?Math.floor(scale.rank(field.tables[0].n))%6:0;
    const tiles=unfold(rings,peg);
    const slips=field.queue.map(p=>p.pair);
    for(const t of field.tables)if(t.guest)slips.push(t.guest);
    const lights=slips.map(([a,b])=>(scale.rank(a)+scale.rank(b))/2);
    const positions=[];
    for(const tile of tiles)for(const u of lights)
      positions.push(point(tile,u,3/8));
    return {positions,peg,slips};
  }

  // A finite exposure always starts at the cut in the link. Once a queue
  // empties the ant keeps walking past the last guests. Never invent a call.
  const stride=128;
  function record(field){
    const lamps=field.queue.length+field.tables.filter(t=>t.guest).length;
    let rings=8;
    while(rings>0 && lamps*(1+3*rings*(rings+1))>300)rings--;
    const origin=unfold(0)[0];
    const frames=[];
    let word=null,calls=0;
    for(let k=0;k<eye.size;k+=stride){
      frames.push({...install(field,rings),word,calls,still:!field.queue.length});
      if(!field.queue.length){
        while(frames.length*stride<eye.size)frames.push(frames.at(-1));
        break;
      }
      if(k+stride>=eye.size)break;
      const next=paper.call(field);
      field=next.field; word=next.word; calls++;
    }
    const frame=k=>frames[Math.floor(k/stride)];
    function look(k,report){
      const [x,y]=point(origin,k/stride+.5,1/8);
      const {positions}=frame(k);
      const row=new Uint16Array(eye.directions);
      for(let d=0;d<positions.length;d++){
        const dx=positions[d][0]-x,dy=positions[d][1]-y;
        const r=Math.abs(dx)+Math.abs(dy);
        if(!r)continue;
        const side=dx<0?2*r-dy:dy<0?4*r+dy:dy;
        const slot=eye.bearing(side,r);
        row[slot]++;
        if(report)report(slot,d+1,side,r,Math.sqrt(dx*dx+dy*dy));
      }
      return row;
    }
    return {look,frame,rings,lamps,stride,width:frames[0].positions.length+1,
      connects:(a,b)=>a<b && frame(a)===frame(b)};
  }
  return {walks,unfold,cross,point,install,record};
})(...(typeof module==='undefined'?[Paper,Scale,AntSky]:
  [require('../../../site/freehand/field.js'),require('../../../site/freehand/ruler.js'),require('../road.js')]));
if(typeof module!=='undefined')module.exports=Bottle;
