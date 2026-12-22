// Alice's public record is all she can see or receive. The two instruments
// view the same road through different detector cuts.
const Pointing=(AntSky=>{
  'use strict';
  const marks=AntSky.directions,wrap=k=>k&AntSky.mask;
  const modulo=(n,m)=>((n%m)+m)%m;
  const sortPair=(a,b)=>a<=b?[a,b]:[b,a];
  const samePair=(a,b)=>a[0]===b[0]&&a[1]===b[1];
  const occupancy=([a,b])=>a&&b?'both':a||b?'one':'dark';
  const clone=value=>JSON.parse(JSON.stringify(value));

  // Browser counterparts of pointing_forecast and pointing_count_forecast.
  // These take only what Alice has on the page before she fits the blade.
  function forecasts(sections,count){
    return {letter:occupancy(sections),local:count===0?'dark':count===1?'one':'both',count};
  }

  // q = 64*side/r in Alice's mark units. Her slot is floor(q+1/2).
  // Dido's reflected compass reads -q+37+1/4. A tie goes to the
  // next mark in either local positive direction.
  function coordinate(side,r,dido){
    const denominator=(dido?4:2)*r;
    const numerator=dido?151*r-256*side:128*side+r;
    const integer=Math.floor(numerator/denominator);
    return {mark:modulo(integer,marks),remainder:numerator-integer*denominator,denominator};
  }
  function count(place,dido){
    if(!dido)return AntSky.look(place);
    const row=new Uint16Array(marks);
    AntSky.look(place,(_,id,side,r)=>{row[coordinate(side,r,true).mark]++});
    return row;
  }
  function adjacent(row,mark){
    return sortPair(row[modulo(mark-1,marks)],row[modulo(mark+1,marks)]);
  }
  function measure(place,dido,mark,blade){
    const sections=[0,0];
    AntSky.look(place,(_,id,side,r)=>{
      const q=coordinate(side,r,dido);
      if(q.mark!==mark)return;
      // The opaque blade is mounted in the positive local direction.
      // The cut itself belongs to the section on its right.
      const section=+(q.remainder*blade[1]>=q.denominator*blade[0]);
      sections[section]++;
    });
    return sections;
  }
  function make({start=0,blade='random'}={}){
    if(!Number.isInteger(start)||start<0||start>=AntSky.size)
      throw new Error('Choose a starting place on the road.');
    if(blade==='random')blade=Math.random()<.5?'third':'two-thirds';
    const cuts=new Map([['third',[1,3]],['two-thirds',[2,3]],['half',[1,2]]]);
    if(!cuts.has(blade))throw new Error('Choose a third, two-thirds or half aperture.');
    const splitter=Object.freeze(cuts.get(blade));
    const place={alice:start,dido:wrap(start+1)};
    let age=0,stage='ready',owner='dido',mail=null;
    let row=count(place.alice,false),question=null,reply=null,prediction=null,check=null;
    let didoNote=null,backTask=null,backQuestion=null,backReply=null;
    const record=[];
    function write(type,entry={}){
      record.push({type,age,...entry});
    }
    function dispatch(from,to,envelope){
      if(mail||from===to||wrap(place.alice+1)!==place.dido)
        throw new Error('The letter must travel between adjacent ants.');
      mail={from,to,envelope};
    }
    function ask(mark,{neighbours=false}={}){
      if(stage!=='ready'||owner!=='dido'||!Number.isInteger(mark)||mark<0||mark>=marks||!row[mark])
        return false;
      const description={count:row[mark]};
      if(neighbours)description.neighbours=adjacent(row,mark);
      question={mark,age,...description};
      reply=null;prediction=null;check=null;backQuestion=null;backReply=null;
      stage='waiting';
      // The local mark and age remain in Alice's notebook, not the letter.
      dispatch('alice','dido',{type:'question',description});
      write('ask',{question});
      return true;
    }
    function receiveQuestion(description){
      if(owner!=='dido')throw new Error('Dido needs her aperture to answer.');
      const own=count(place.dido,true);
      const candidates=[];
      for(let mark=0;mark<marks;mark++)
        if(own[mark]===description.count&&
          (!description.neighbours||samePair(description.neighbours,adjacent(own,mark))))
          candidates.push(mark);
      let answer;
      if(candidates.length===1){
        const [a,b]=measure(place.dido,true,candidates[0],splitter);
        didoNote={mark:candidates[0],sections:[a,b]};
        answer={kind:'unique',sections:sortPair(a,b)};
        owner='mail';
        dispatch('dido','alice',{type:'reply',answer,aperture:splitter});
      }else{
        answer={kind:candidates.length?'which':'lost',matches:candidates.length};
        dispatch('dido','alice',{type:'reply',answer});
      }
    }
    function receiveReply(envelope){
      reply={...envelope.answer,age};
      if(envelope.aperture){
        if(owner!=='mail'||envelope.aperture!==splitter)throw new Error('The lent aperture must arrive.');
        owner='alice';stage='borrowed';
      }else stage='ready';
      write('reply',{reply});
    }
    function predict(value){
      if(stage!=='borrowed'||prediction||!['one','both','dark'].includes(value))return false;
      prediction={value,age};
      write('predict',{prediction});
      return true;
    }
    function predictWithRules(){
      if(stage!=='borrowed'||prediction)return false;
      prediction={rules:forecasts(reply.sections,row[question.mark]),age};
      write('predict',{prediction});
      return true;
    }
    function fit(){
      if(stage!=='borrowed'||owner!=='alice'||!prediction)return false;
      stage='fitted';
      write('fit');
      return true;
    }
    function test(){
      const sections=measure(place.alice,false,question.mark,splitter);
      const observed=occupancy(sections);
      check={mark:question.mark,age,sections,observed,
        exact:samePair(sortPair(...sections),reply.sections),
        didoAgrees:occupancy(reply.sections)===observed};
      if(prediction.rules)check.rules=prediction.rules;
      else Object.assign(check,{predicted:prediction.value,agrees:prediction.value===observed});
      stage='checked';
      write('check',{check});
    }
    function returnSplitter({question:askBack=false}={}){
      if(!['borrowed','checked'].includes(stage)||owner!=='alice'||(askBack&&!check))return false;
      owner='mail';stage='returning';
      const envelope={type:'return',aperture:splitter};
      if(askBack){
        backQuestion={age,observed:check.observed};
        envelope.occupancy=check.observed;
      }
      dispatch('alice','dido',envelope);
      write('return',askBack?{used:true,backQuestion}:{used:!!check});
      return true;
    }
    function receiveReturn(envelope){
      if(owner!=='mail'||envelope.aperture!==splitter||!didoNote)
        throw new Error('The returned aperture must arrive at Dido’s note.');
      owner='dido';
      if(envelope.occupancy!==undefined){
        // Dido opens her own note and commits to Alice’s measured category
        // before her next footfall. The letter contains no mark address.
        backTask={mark:didoNote.mark,predicted:envelope.occupancy};
        stage='waitingBack';
      }else{
        stage='ready';
        write('ready');
      }
      didoNote=null;
    }
    function testBack(){
      if(owner!=='dido'||!backTask)throw new Error('Dido needs her fitted aperture.');
      const sections=sortPair(...measure(place.dido,true,backTask.mark,splitter));
      const observed=occupancy(sections),predicted=backTask.predicted;
      dispatch('dido','alice',{type:'back-reply',answer:{sections,predicted,observed,agrees:predicted===observed}});
      backTask=null;
    }
    function receiveBack(envelope){
      backReply={...envelope.answer,age};
      stage='ready';
      write('backReply',{backReply});
    }
    function step(){
      const letter=mail,armed=stage==='fitted',backArmed=!!backTask;
      mail=null;
      age++;
      place.alice=wrap(place.alice+1);
      place.dido=wrap(place.dido+1);
      row=count(place.alice,false);
      if(letter){
        if(wrap(place.alice+1)!==place.dido)throw new Error('The recipient is out of reach.');
        const envelope=letter.envelope;
        if(letter.from==='alice'&&letter.to==='dido'){
          if(envelope.type==='question')receiveQuestion(envelope.description);
          else receiveReturn(envelope);
        }else if(letter.from==='dido'&&letter.to==='alice'){
          if(envelope.type==='back-reply')receiveBack(envelope);
          else receiveReply(envelope);
        }
        else throw new Error('The letter has no adjacent recipient.');
      }
      if(armed)test();
      if(backArmed)testBack();
      return true;
    }
    function read(){
      // During either transit beat Alice cannot tell whether a lent blade
      // is on its way or Dido is sending a refusal.
      const custody=stage==='waiting'?'away':stage==='returning'?'toDido':owner;
      return clone({age,counts:Array.from(row),stage,custody,question,reply,prediction,check,backQuestion,backReply,record});
    }
    return {ask,step,predict,predictWithRules,fit,returnSplitter,read};
  }
  return {make,marks,forecasts};
})(typeof module==='undefined'?AntSky:require('../ant-sky/road.js'));
if(typeof module!=='undefined')module.exports=Pointing;
