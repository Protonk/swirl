// Each row is two Fibonacci intervals read in opposite directions.
// The rank sums are 33, 33 and 45. Folding the midpoints modulo six
// puts all 42 slips at the very same place on the middle track.
const Eclipse=((paper,scale,bottle)=>{
  'use strict';
  const tiers=[
    [19,13,8,1,[230,765,310,684,395,600,500]],
    [21,11,5,0,[249,750,355,645,456,544]],
    [25,19,8,0,[218,782,293,707,370,630,448,552]]
  ];
  const along=(index,i,n)=>{
    const [a,b]=scale.fib(index);
    return a+(b-a)*BigInt(i)/BigInt(n);
  };
  function opening(){
    const parts=[];
    for(const [m,n,den,first,lanes] of tiers)lanes.forEach((lane,i)=>{
      const a=along(m,first+i,den),b=along(n,den-first-i,den);
      parts.push({a,b,lane});
    });
    const field=paper.blank();
    // Visit every eighth triangle. Each pair travels in opposite orders.
    for(let i=0;i<parts.length;i++){
      const {a,b,lane}=parts[i*8%parts.length];
      field.tables.push({n:a+b,lane,guest:null});
      field.queue.push({pair:[b,a],lane},{pair:[a,b],lane});
    }
    return field;
  }

  const period=84,end=6*period,rise=128;
  function journey(){
    const frames=[];
    let field=opening(),step=null;
    for(let call=0;call<=end;call++){
      const {positions}=bottle.install(field,1,bottle.oldestPeg(field));
      frames.push({call,field,step,positions});
      if(call<end){
        step=paper.call(field);
        field=step.field;
      }
    }
    return frames;
  }

  // One observation after each call. When our table opens, follow
  // Freehand's rise on the ruler with 128 observations of the new field.
  // No observations are interpolated between these bearings.
  const home=bottle.unfold(0)[0];
  function ride(frames,seat){
    const table=frames[0].field.tables[seat],samples=[],stops=[];
    let u=scale.rank(table.n);
    for(const {call,step} of frames){
      const lifts=step?.made?.lane===table.lane&&step.seat.guest;
      const dest=lifts?scale.rank(step.made.n):u;
      const count=lifts?rise:1;
      for(let i=1;i<=count;i++){
        const t=i/count,p=u+(dest-u)*t;
        const [x,y]=bottle.point(home,p,1/8);
        samples.push({call,x,y,side:Math.floor(p)%6,t,lane:table.lane});
      }
      stops.push(samples.length-1);
      u=dest;
    }
    return {samples,stops};
  }
  // Inward is at the centre. All seven copies are present. Each
  // exact sight goes to one pixel of this reading, even on a tie.
  function expose(frames,samples,width){
    const counts=new Uint16Array(samples.length*width);
    samples.forEach(({call,x,y,side},k)=>{
      const offset=.25-side/6;
      for(const [a,b] of frames[call].positions){
        const turn=Math.atan2(b-y,a-x)/(2*Math.PI)+offset;
        const col=Math.min(width-1,Math.floor(width*(turn-Math.floor(turn))));
        counts[k*width+col]++;
      }
    });
    return counts;
  }
  // Frame the occupied rows and leave room above for the next few calls.
  function view(field){
    const levels=field.tables.map(t=>scale.rank(t.n))
      .concat(field.queue.map(p=>scale.rank(paper.high(p.pair))));
    const low=Math.min(...levels),high=Math.max(...levels);
    const round=n=>Math.round(n*1000)/1000;
    return {centre:round((low+high)/2),zoom:round(8.7/(high-low+1.9))};
  }
  return {opening,journey,ride,expose,view,period,end,rise};
})(...(typeof module==='undefined'?[Paper,Scale,Bottle]:
  [require('../../site/freehand/field.js'),require('../../site/freehand/ruler.js'),require('../ant-sky/freehand/bottle.js')]));
if(typeof module!=='undefined')module.exports=Eclipse;
