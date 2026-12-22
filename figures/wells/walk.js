// The road address belongs to the contact. An appointment carries a dial
// setting and a private one- or two-footfall latch.
const Footfall=((road)=>{
  'use strict';
  function make(random=Math.random){
    function ant(place){return {place:place&road.mask,latches:[],outbox:[],notebook:null}}
    let holder=ant(Math.floor(random()*road.size));
    let follower=ant(holder.place-1);
    holder.notebook={mark:110,latest:null};

    function contact(walker,dial){
      let count=0;
      road.look(walker.place,s=>{if(s===dial)count++});
      return {mark:dial,count};
    }
    function leave(walker,wait,dial,kind){
      walker.latches.push({wait,dial,kind});
    }
    function footfall(walker){
      walker.place=(walker.place+1)&road.mask;
      walker.latches=walker.latches.filter(latch=>{
        if(--latch.wait!==0)return true;
        walker.outbox.push({kind:latch.kind,report:contact(walker,latch.dial)});
        return false;
      });
    }
    function together(){
      // Each ant advances on its own footfalls. No clock or road address
      // is written on a request or a receipt.
      footfall(holder);
      footfall(follower);
    }
    function meet(a,b){
      if(((a.place-b.place)&road.mask)!==1)throw Error('Those ants cannot make this contact.');
    }
    function read(){
      holder.notebook.latest=contact(holder,holder.notebook.mark);
      return {...holder.notebook.latest};
    }
    function dial(next){
      if(!Number.isInteger(next)||next<0||next>=road.directions)throw RangeError('Choose a compass mark from 0 to 255.');
      holder.notebook.mark=next;
      return read();
    }
    function appoint(kind){
      if(!['carry','hand-one','hand-two'].includes(kind))throw RangeError('Choose an appointment.');
      const before=holder.notebook.latest||read(),mark=holder.notebook.mark;
      const hand=kind!=='carry',wait=kind==='hand-two'?2:1;
      const receiver=hand?follower:holder;
      if(hand){
        meet(holder,follower);
        follower.notebook=holder.notebook;
        holder.notebook=null;
      }
      leave(receiver,wait,mark,kind);
      for(let n=0;n<wait;n++)together();
      const received=receiver.outbox.shift().report;
      receiver.notebook.latest=received;
      if(hand){
        holder=follower;
        follower=ant(holder.place-1);
      }
      return {kind,before:{...before},received:{...received}};
    }
    function compare(){
      const before=holder.notebook.latest||read(),mark=holder.notebook.mark;
      meet(holder,follower);
      leave(holder,1,mark,'carry');
      leave(follower,1,mark,'hand-one');
      leave(follower,2,mark,'hand-two');
      together();together();
      // Both envelopes remain in the follower's outbox until they can
      // be handed to the ant ahead. This is the only cross-ant read.
      meet(holder,follower);
      holder.outbox.push(...follower.outbox.splice(0));
      const replies=Object.fromEntries(holder.outbox.splice(0).map(({kind,report})=>[kind,report]));
      const received=read();
      return {before:{...before},replies,received};
    }
    return {read,dial,appoint,compare};
  }
  return {make};
})(typeof module==='undefined'?AntSky:require('../ant-sky/road.js'));
if(typeof module!=='undefined')module.exports=Footfall;
