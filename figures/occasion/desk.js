'use strict';
(() => {
  const by = id => document.getElementById(id);
  // Engraving on the two controls. A petal has no computational role.
  for(let i=0;i<18;i++) {
    const petal=document.createElementNS('http://www.w3.org/2000/svg','ellipse');
    petal.setAttribute('rx',13);
    petal.setAttribute('ry',45);
    petal.setAttribute('transform','rotate('+i*10+')');
    petal.setAttribute('stroke-width','.72');
    by('petals').appendChild(petal);
  }
  const pick=()=>Occasion.openings[Math.floor(Math.random()*4)];
  let machine, hear;
  const say=(title,reason)=>{
    by('verdict').textContent=title;
    by('reason').textContent=reason;
  };
  function tickets(readings) {
    ['first','second'].forEach((id,i)=>{
      const ticket=by(id), marks=readings[i];
      ticket.classList.toggle('heard',Boolean(marks));
      ticket.querySelectorAll('b').forEach((mark,j)=>{
        mark.classList.toggle('hit',Boolean(marks?.[j]));
        mark.classList.toggle('shared',readings.length===2 && readings.every(r=>r[j]));
      });
      ticket.querySelector('.caption').textContent=marks ?
        ['No mark','Twos','Threes','Twos and threes'][Number(marks[0])+2*Number(marks[1])] : 'Unheard';
    });
  }
  function route(action) {
    const a=machine.has('aOut'), b=machine.has('bOut'), road=machine.has('road');
    for(const [id,left,ready] of [['a','left',a],['b','right',b]]) {
      by('s'+id).disabled=by('w'+id).disabled=!ready;
      by('s'+id).textContent=ready?'Send '+left:'Sent';
      by('ink'+id.toUpperCase()).classList.toggle('sent',!ready);
    }
    by('knot').classList.toggle('joined',road);
    by('road').hidden=!road;
    by('dispatch').textContent=action || (a && b ? 'Both travellers are free to move.' :
      a || b ? 'One slip at the join. The other is still free.' :
      road ? 'One slip leaves the join.' : 'Dido has the slip.');
    if(hear) return;
    by('listen').disabled=!road;
    by('listen').textContent='Take the slip & move';
    if(road) say('A slip has arrived.', 'Take it whenever you like. One unmarked call settles the matter.');
    else say('Nothing in hand.', 'Only a slip from the join lets Dido make a move.');
  }
  function deal() {
    machine=Occasion.press();
    // Supply both approaches up to their free ends. The visitor may be
    // first at one private join and the quiet slip first at the other.
    machine.offer('a',pick());
    machine.offer('spareB',Occasion.supply.spareB);
    machine.offer('b',pick());
    machine.offer('spareA',Occasion.supply.spareA);
    hear=null;
    tickets([]);
    route();
  }
  by('fresh').onclick=deal;
  for(const id of ['a','b']) {
    by('s'+id).onclick=()=>{
      machine.send(id+'Out');
      route();
      if(machine.has('road')) by('listen').focus({preventScroll:true});
    };
    by('w'+id).onclick=()=>{
      machine.wander(id+'Out');
      route('The '+(id==='a'?'left':'right')+' traveller made an extra move.');
    };
  }
  by('road').onclick=()=>{
    machine.wander('road');
    route('One more call missed.');
  };
  by('listen').onclick=()=>{
    if(!hear) {
      hear=Occasion.reader(machine.take());
      route();
    }
    const {readings,answer}=hear();
    tickets(readings);
    if(answer===null) {
      say('One call in hand.', 'Dido holds the slip. Her next move will use this one’s result.');
      by('listen').textContent='Make the second move';
    } else {
      const common=['twos','threes'].filter((_,j)=>readings.every(r=>r[j]));
      if(readings.length===1) {
        by('second').querySelector('.caption').textContent='Unneeded';
        say('They differed.', 'Dido made a move and got neither mark. No second call can share one.');
      }
      else if(answer) say('They agreed.', 'Both calls divide evenly into '+common.join(' and ')+'.');
      else say('They differed.', 'The calls share neither mark. One stranger called 33 and the other 34.');
      by('listen').textContent='Listen again';
    }
  };
  const examples={
    ok:['Both start with (7,6) and call 33. Give the right traveller one detour.',
        'Both calls are even. Dido correctly reports agreement.'],
    blank:['Start with (7,6) and (8,5). They call 33 and 34. Send both directly.',
           'Neither mark. Dido can already say they differed. She knows a move took place because she holds the slip it produced.'],
    shift:['Both still call 33. Move the left quiet addition from after four moves to after five. Keep the right detour.',
           'No shared mark. Dido reports disagreement. The fourth place on the road was counting for us.'],
    skip:['Start with (7,6) and (6,7). Both call 33. Omit the required move after the left addition. Send both directly.',
          'The entries are equal. A slip has arrived, but it cannot supply even one call.'],
    interrupt:['One called 33, the other 34. Give the right traveller one detour and the joined slip another. Between Dido’s moves take two away from her.',
               'She missed 869 and 1407. Both surviving calls are even. She reports agreement in error.']
  };
  function sample(key) {
    const {hand,words}=Occasion.trial(key);
    const [order,lesson]=examples[key];
    by('order').textContent=order;
    by('receipt').textContent=words.length ? words.join('  ·  ') : '('+hand.join(', ')+')';
    by('lesson').textContent=lesson;
    for(const button of document.querySelectorAll('[data-case]'))
      button.setAttribute('aria-pressed',String(button.dataset.case===key));
  }
  for(const button of document.querySelectorAll('[data-case]'))
    button.onclick=()=>sample(button.dataset.case);
  sample('ok');
  deal();
})();
