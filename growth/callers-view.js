"use strict";
(() => {
  const {start, present, options, parts, take, events, approach, old, code} = Callers;
  const el = id => document.getElementById(id);
  const book = [];
  function open() {
    book.length = 0;
    book.push({state:start(), seals:{A0:111, A6:19, B0:58, B6:3}, work:[0,0]});
  }
  const current = () => book[book.length-1];
  function advance(event, clock=false) {
    const prev = current();
    if (!clock && !options(prev.state,el("seats").checked).includes(event))
      throw Error("Unavailable switch "+event);
    const seals = {...prev.seals}, work = prev.work.slice();
    for (const key of parts(event)) {
      const r = "AB".indexOf(key[0]);
      seals[code(r,(Number(key[1])+1)%10)] = seals[key];
      delete seals[key];
      work[r]++;
    }
    book.push({state:take(prev.state,event),seals,work,clock});
  }
  function jump(text,clock=false) {
    open();
    for (const e of events(text)) advance(e);
    if (clock) advance("+",true);
    draw();
  }
  function xy(r,i,radius=137) {
    const a = (i-0.5)*Math.PI/5, sign = r===0 ? 1 : -1;
    return [385+sign*(radius*Math.cos(a)-184),196+radius*Math.sin(a)];
  }
  const text = ([x,y],s,c) =>
    '<text x="'+x+'" y="'+y+'" dominant-baseline="central" class="'+c+'">'+s+'</text>';
  const circle = ([x,y],r,c) => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" class="'+c+'"/>';
  function diagram(state, possible, marks) {
    const {work,seals} = current(), named = el("names").checked;
    let tracks="", nodes="", mail="";
    for (const r of [0,1]) {
      const cx = r ? 569 : 201, label = "AB"[r];
      nodes += text([cx,153],"ROAD "+label,"route")+text([cx,192],work[r],"price")+
               text([cx,233],"CHANGES","route");
      for (let i=0;i<10;i++) {
        const key = code(r,i), p = xy(r,i);
        const cross = state.joined && i===1, q = xy(cross ? 1-r : r,i-1);
        const point = t => [q[0]+(p[0]-q[0])*t,q[1]+(p[1]-q[1])*t];
        const spot = point(cross ? .72 : .5);
        tracks += '<path d="M'+q+' L'+p+'" class="track"/>';
        if (marks && i===5) tracks += circle(spot,20,"seat");
        if (present(state,r,i)) {
          mail += circle(spot,named?17:9,"mark");
          if (named) mail += text(spot,seals[key],"name");
        } else if (!cross && i!==5) {
          const angle = Math.atan2(p[1]-q[1],p[0]-q[0])*180/Math.PI;
          tracks += '<path transform="translate('+spot+') rotate('+angle+')" d="M-5 -4 L2 0 L-5 4" class="track"/>';
        }
        const action = i===0 && possible.includes("+") ? "+" : key;
        const active = possible.includes(action);
        nodes += '<g'+(active?' class="choice" data-move="'+action+'"':'')+'>'+
          circle(p,18,"digit")+text(p,el("digits").checked?state.rows[r][i]:"","")+
          text(xy(r,i,171),i,"index")+'</g>';
      }
    }
    el("wiring").innerHTML = tracks+nodes+mail;
  }
  function draw() {
    const {state:s,work,clock} = current(), cost=work[0]+work[1];
    const marks = el("seats").checked && !clock;
    const possible = clock?[]:options(s,marks);
    diagram(s,possible,marks);
    el("seatkey").hidden = !marks;
    el("count").textContent = cost+" switch changes"+(cost===0?" · Split 65":clock?" · Old clock":
      cost===16 && s.rows[0]==="1111000000" && s.rows[1]==="0000111111"?" · Return 69":"");
    el("undo").disabled = book.length===1;
    const choices = el("choices");
    const focus = document.activeElement.parentNode===choices;
    choices.replaceChildren();
    for (const key of possible) {
      const b = document.createElement("button");
      b.textContent = key==="+"?"Serve both & join":key;
      b.dataset.move = key;
      choices.append(b);
    }
    if (focus) (choices.firstChild || el("undo")).focus();
    let title, hint;
    if (clock) {
      title="Two letters missing";
      hint="At 69 the two callers disagreed. The old knock sent both and exchanged the exits. Each new link now has equal ends. Try the return again and let just one through.";
    } else if (s.joined && possible.length) {
      title="The desk is finished";
      hint="The desk hears nothing further. Someone else still has a move. Finish the deliveries.";
    } else if (s.joined) {
      title=marks?"Four letters home":"At the exchange";
      hint=marks?"Compare the seals with the old post. Try giving the other caller the extra passage at the return.":"Two callers went through the desk. Where are the other two today?";
    } else if (possible.includes("+")) {
      title="The switches agree";
      hint="You can make the join now. If another switch can move, try it before or after the join.";
    } else if (possible.includes("A0") && possible.includes("B0") && !s.free.some(Boolean)) {
      title="Who goes first?";
      hint="Both callers are ready. The switches disagree. Try letting A0 or B0 through and watch who comes back.";
    } else if (s.free.some(Boolean)) {
      title=s.free.every(Boolean)?"Two free passages":"One free passage";
      hint="Each opening caller may leave the desk once. Try the switches in any legal order, or skip to the return.";
    } else {
      title="Waiting for two";
      hint=marks?"Keep the mail moving. A caller in a seat can leave when the next one is immediately behind.":"The next service needs two callers at the desk and a free place ahead of each.";
    }
    el("status").textContent = title;
    el("prompt").textContent = hint;
    const now=[];
    for (const r of [0,1]) for (let i=0;i<10;i++)
      if (present(s,r,i)) now.push(code(r,i));
    el("answer").textContent = "Here  "+now.join("   ");
    if (el("names").checked && s.joined && !clock && now.join("")==="A1A5B1B5") {
      const row = values => values.map(n=>String(n).padStart(4)).join("");
      el("answer").textContent = "Place "+row(now)+"\nHere  "+row(now.map(key=>current().seals[key]))+
        "\nAt 70 "+row([19,111,3,58]);
    }
  }
  el("bench").onclick = e => {
    const entry = e.target.closest("[data-move]");
    if (entry) { advance(entry.dataset.move); draw(); }
  };
  el("names").onchange = el("digits").onchange = draw;
  el("seats").onchange = el("split").onclick = el("reset").onclick = () => {open();draw();};
  el("undo").onclick = () => {if (book.length>1) book.pop();draw();};
  el("return").onclick = () => jump(old);
  el("clock").onclick = () => jump(old+" A4 B4",true);
  el("early").onclick = () => {el("seats").checked=true;jump(approach+" +");};
  el("late").onclick = () => {el("seats").checked=true;jump(approach+" A234 B4 +");};
  jump(old);
})();
