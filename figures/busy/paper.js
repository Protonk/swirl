// Two ordered slips. A paper record stores only the actions the reader
// took, and the cursor from which they are looking at those actions.
const Busy=(()=>{
  'use strict';
  const rules=typeof module==='undefined' ? Slips : require('../../site/slips.js');
  const maxMoves=3;
  const example=()=>({actions:'ym',at:2});
  const fresh=()=>({actions:'',at:0});
  const slip=pair=>({pair,before:null,operation:null,words:[]});
  const opening=()=>({you:slip([3,5]),me:slip([5,3]),wait:'you'});

  function move(pair){
    const next=rules.move(pair);
    if(!next)return null;
    const side=next[0]!==pair[0]?0:1;
    return {before:pair.slice(),pair:next,sum:next[side],side};
  }
  function add(paper){
    if(paper.words.length>=maxMoves)return null;
    const next=move(paper.pair);
    if(!next)return null;
    return {pair:next.pair,before:next.before,
      operation:{kind:'move',sum:next.sum,side:next.side},words:[...paper.words,next.sum]};
  }
  function flip(paper){
    return {...paper,before:paper.pair.slice(),pair:[paper.pair[1],paper.pair[0]],operation:{kind:'flip'}};
  }
  function apply(state,action){
    if(action==='y'||action==='m'){
      const who=action==='y'?'you':'me',paper=add(state[who]);
      return paper?{...state,[who]:paper}:null;
    }
    if(action==='f')return {...state,me:flip(state.me)};
    if(action==='Y'||action==='M'){
      const wait=action==='Y'?'you':'me';
      return wait===state.wait?null:{...state,wait};
    }
    return null;
  }
  function replay(actions,at=actions.length){
    let state=opening();
    for(const action of actions.slice(0,at)){
      state=apply(state,action);
      if(!state)return null;
    }
    return state;
  }
  function snapshot(record){return replay(record.actions,record.at)}
  function append(record,action){
    if(!apply(snapshot(record),action))return record;
    if(record.actions[record.at]===action)return jump(record,record.at+1);
    const actions=record.actions.slice(0,record.at)+action;
    return {actions,at:actions.length};
  }
  function jump(record,at){
    return {...record,at:Math.min(record.actions.length,Math.max(0,at))};
  }
  function join(you,me){
    const pair=rules.join(you,me);
    return {you:you.slice(),me:me.slice(),pair,next:move(pair)};
  }
  function compare(state){
    const {you,me,wait}=state;
    const extra=move(state[wait].pair);
    const later=wait==='you'?join(extra.pair,me.pair):join(you.pair,extra.pair);
    return {now:join(you.pair,me.pair),later,extra,wait};
  }
  function encode(record){return '#busy='+record.actions+'&at='+record.at}
  function decode(hash){
    const params=new URLSearchParams(hash.replace(/^#/,'')),actions=params.get('busy');
    if(actions===null||!/^[ymfYM]*$/.test(actions)||!replay(actions))return fresh();
    const at=params.has('at')?Number(params.get('at')):actions.length;
    if(!Number.isInteger(at)||at<0||at>actions.length)return fresh();
    return {actions,at};
  }
  return {maxMoves,example,fresh,opening,move,apply,snapshot,append,jump,join,compare,encode,decode};
})();
if(typeof module!=='undefined')module.exports=Busy;
