// A pulse visits neighbours in their wired order. No relay knows a range,
// elapsed time, or another lane. The recorder sees only mail at its ports.
const Wells=(()=>{
  'use strict';
  const ports=256,limit=192,contacts=40;
  const stepPair=(typeof module==='undefined' ? Slips : require('../../site/slips.js')).move;
  const high=([a,b])=>a>b?a:b;
  const low=([a,b])=>a<b?a:b;
  function seed(field){
    if(field===null)return [3n,5n];
    const traveller=field.queue?.[0]?.pair;
    const pair=traveller??field.tables?.find(t=>t.guest)?.guest;
    if(!Array.isArray(pair)||pair.length!==2||
      pair.some(n=>typeof n!=='bigint'||n<=0n||n.toString().length>1024)||pair[0]===pair[1])
      throw new Error('Choose an unequal positive traveller or guest with at most 1,024 digits per entry.');
    return traveller?stepPair(pair):pair.slice();
  }
  function relay(pair,feedback){
    const first=stepPair(pair),word=high(first);
    // Install a table at the entry, first word, or second word. These
    // are initial material, not moves paid by a pulse.
    const table=word%5n===0n?high(pair):word%3n===0n?high(stepPair(first)):word;
    return {pair,table,raise:feedback&&3n*low(pair)>2n*high(pair),
      echo:word%7n!==0n,due:false,serial:0,job:null};
  }
  function lane(port,[a,b],feedback){
    const relays=Array.from({length:contacts},(_,i)=>{
      // Two strips are numbered in opposite senses along the entrance
      // and the lane. Their odd/even marks ensure an unequal pair.
      const left=2n*a*BigInt(port+1)+1n,right=2n*b*BigInt(ports-port+2*(i+1));
      return relay([left,right],feedback);
    });
    return {relays,out:new Array(contacts),back:new Array(contacts+1)};
  }
  function begin(ant,packet){
    ant.serial=packet.serial;
    ant.job={packet,pair:ant.pair,past:false};
    // A table already reached needs no paid move. An appointment for one
    // further word is met on the following footfall instead.
    if(high(ant.pair)!==ant.table)return false;
    ant.job.past=ant.due;
    return !ant.due;
  }
  function pay(ant){
    const job=ant.job;
    job.pair=stepPair(job.pair);
    if(job.packet.work!==undefined)job.packet={...job.packet,work:job.packet.work+1};
    const word=high(job.pair);
    if(job.past){
      // The next table is made from an actually spoken word.
      ant.table=word;
      return true;
    }
    if(word!==ant.table)return false;
    job.past=ant.due;
    return !ant.due;
  }
  function finish(ant){
    const packet=ant.job.packet;
    ant.job=null;
    ant.due=ant.raise;
    return packet;
  }
  function make({field=null,feedback=true}={}){
    const pair=seed(field);
    const lanes=Array.from({length:ports},(_,port)=>lane(port,pair,feedback));
    let age=0,number=0,receipts=false,arrivals=[];
    function knock(options={}){
      if(number&&age<limit)return false;
      number++;age=0;receipts=!!options.receipts;arrivals=[];
      // The observer inserts mail on the first edge of each lane.
      for(const path of lanes)path.out[0]=receipts?{serial:number,work:0}:{serial:number};
      return true;
    }
    function step(){
      if(!number||age>=limit)return false;
      age++;
      for(let port=0;port<ports;port++){
        const path=lanes[port];
        const nextOut=new Array(contacts),nextBack=new Array(contacts+1);
        // Backwards edges can hold one envelope. When overlapping serials
        // meet, the newer one supersedes the older one locally.
        function postBack(place,packet){
          if(!nextBack[place]||nextBack[place].serial<packet.serial)nextBack[place]=packet;
        }
        const received=path.back[0];
        if(received?.serial===number){
          const arrival={port,age};
          if(receipts)arrival.work=received.work;
          arrivals.push(arrival);
        }
        for(let i=0;i<contacts;i++){
          const ant=path.relays[i],incoming=path.out[i];
          let complete=false;
          if(incoming&&incoming.serial>ant.serial)complete=begin(ant,incoming);
          else if(ant.job)complete=pay(ant);
          const returning=path.back[i+1];
          if(returning&&returning.serial>=ant.serial)postBack(i,returning);
          if(complete){
            const packet=finish(ant);
            if(ant.echo)postBack(i,packet);
            if(i+1<contacts)nextOut[i+1]=packet;
          }
        }
        path.out=nextOut;path.back=nextBack;
      }
      return true;
    }
    function read(){
      return {age,number,receipts,arrivals:arrivals.map(a=>({...a}))};
    }
    return {knock,step,read};
  }
  return {ports,limit,make};
})();
if(typeof module!=='undefined')module.exports=Wells;
