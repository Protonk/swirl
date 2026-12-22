// Entries at a port are ordered by its preceding and following triangle
// corners in the station's circular list.
const Corners=(()=>{
  'use strict';
  function slots(ring,port){
    const i=ring.indexOf(port);
    if(i<0)throw Error('Unknown port');
    return [ring[(i+ring.length-1)%ring.length],ring[(i+1)%ring.length]];
  }
  function arc(ring,from,to,direction){
    const start=ring.indexOf(from),end=ring.indexOf(to);
    if(start<0||end<0||start===end||![1,-1].includes(direction))
      throw Error('Distinct ports and a ring direction required');
    const path=[from];
    for(let i=start;i!==end;){
      i=(i+direction+ring.length)%ring.length;
      path.push(ring[i]);
    }
    return path;
  }
  // Match each entry to the far end of its own arc.
  function turn(ring,from,to,pair){
    const target=slots(ring,to),result=[];
    for(const [i,direction] of [-1,1].entries()){
      const path=arc(ring,from,to,direction);
      result[target.indexOf(path.at(-2))]=pair[i];
    }
    return result;
  }
  function cross(rings,a,b,pair){
    const source=slots(rings[a],b),target=slots(rings[b],a);
    return target.map(c=>{
      const i=source.indexOf(c);
      if(i<0)throw Error('Unmatched incident triangle');
      return pair[i];
    });
  }
  function carry(rings,route,pair,via=null){
    if(route.length<3||route[0]!==route.at(-1))throw Error('Closed route required');
    let entries=pair.slice();
    for(let i=1;i<route.length;i++){
      const a=route[i-1],b=route[i],c=route[i+1]??route[1];
      entries=cross(rings,a,b,entries);
      if(b===via){
        const ring=rings[b],start=ring.indexOf(a),end=ring.indexOf(c);
        if(start<0||end<0||start===end)throw Error('Distinct ports required');
        // Follow consecutive ports in the listed direction without
        // leaving this junction.
        for(let j=start;j!==end;j=(j+1)%ring.length)
          entries=turn(ring,ring[j],ring[(j+1)%ring.length],entries);
      }else{
        entries=turn(rings[b],a,c,entries);
      }
    }
    return entries;
  }
  function opposite(rings,home,first){
    const route=[home,first],seen=new Set();
    while(route.at(-1)!==home){
      const a=route.at(-2),b=route.at(-1),ring=rings[b],i=ring.indexOf(a);
      if(i<0||ring.length%2)throw Error('No opposite port');
      const key=a+','+b;
      if(seen.has(key))throw Error('No first return');
      seen.add(key);
      route.push(ring[(i+ring.length/2)%ring.length]);
    }
    return route;
  }
  return {slots,arc,turn,cross,carry,opposite};
})();
if(typeof module!=='undefined')module.exports=Corners;
