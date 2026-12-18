"use strict";
(() => {
  const {observe,films,busy,actions,take,forecast} = Clearance;
  const el = id => document.getElementById(id);
  const pressed = (node,on) => node.setAttribute("aria-pressed",String(on));
  let local = false;
  function expose() {
    const n = Number(el("size").value), i = Number(el("site").value);
    const pair = films(n/3,el("sharp").checked);
    const reports = pair.map(f => observe(f.rows,i));
    for (const [j,r] of reports.entries()) {
      const samples = local ? r.local : r.all;
      el("strip"+j).replaceChildren(...samples.map((lit,t) => {
        const cell = document.createElement("i");
        if (lit) cell.className = "light";
        cell.title = (local ? r.journal[t+1] : "Copy at "+pair[j].order[t])+
                     (lit ? " · lit" : " · dark");
        return cell;
      }));
      el("light"+j).textContent = samples.filter(Boolean).length+" / "+samples.length;
    }
    const label = document.createElement("span");
    label.textContent = "Both journals at "+i;
    el("same").replaceChildren(label, reports[0].journal.join(" → "));
    pressed(el("all"),!local);
    pressed(el("local"),local);
    el("explain").textContent = local ?
      "One sample each time the camera’s view changes. The opening sets the reference." :
      "One sample after every copy anywhere. Switch 0 moves early in the first run and late in the second.";
  }
  function size() {
    el("site").replaceChildren(...Array.from({length:Number(el("size").value)},(_,i) => new Option(i,i)));
    expose();
  }
  el("size").onchange = size;
  el("site").onchange = el("sharp").onchange = expose;
  el("all").onclick = () => {local=false; expose();};
  el("local").onclick = () => {local=true; expose();};

  // Numbers on the outer rim are addresses. The inner digits are switches.
  const sites = Array.from({length:9},(_,i) => i);
  const has = (mask,i) => Boolean(mask & (1 << i));
  const dot = (i,r) => [220+r*Math.sin(2*i*Math.PI/9),208-r*Math.cos(2*i*Math.PI/9)];
  const disc = ([x,y],r,c) => '<circle cx="'+x+'" cy="'+y+'" r="'+r+'" class="'+c+'"/>';
  const text = ([x,y],s,c="") => '<text x="'+x+'" y="'+y+'" class="'+c+'">'+s+'</text>';
  let requests = 0;
  const stack = [];
  function wheel(row,choices) {
    const x = sites.map(i => {
      const p = dot(i,150), q = dot(i+1,150);
      const mid = p.map((v,j) => (v+q[j])/2);
      const angle = (i+.5)*40;
      return '<path class="route" d="M'+p+' L'+q+'"/>'+
        (busy(row,i) ? disc(mid,10,"letter") : '<path class="route" transform="translate('+mid+
          ') rotate('+angle+')" d="M-4 -5 L3 0 L-4 5"/>');
    });
    for (const i of sites) {
      const p = dot(i,150), copy = choices.includes(String(i));
      x.push(text(dot(i,189),i,"number"));
      if (has(requests,i)) x.push(disc(p,29,"request"));
      x.push('<g'+(copy ? ' class="open" data-copy="'+i+'"' : '')+'>'+
        disc(p,22,"post")+text(p,row[i])+'</g>');
    }
    const copies = choices.some(c => c[0]!=="+");
    x.push(text([220,197],!choices.length ? "At rest" : copies ? "May copy" : "May offer","message"));
    x.push(text([220,227],"clockwise ↻","number"));
    el("wheel").innerHTML = x.join("");
    el("wheel").setAttribute("aria-label","Digits clockwise from zero: "+row+
      ". Waiting switches: "+(sites.filter(i => has(requests,i)).join(", ") || "none")+".");
  }
  function account({row,offers,copies,written}) {
    const work = forecast(row,requests);
    el("spent").textContent = "Spent · "+copies+" copies · "+written+" offers";
    el("work").replaceChildren();
    if (!work) {
      el("due").textContent = "Every order keeps moving.";
      return;
    }
    let due=0, extra=0;
    for (const [i,k] of work.entries()) {
      due += k;
      if (has(requests,i)) extra += k-Number(has(offers,i));
      const column = document.createElement("span");
      column.innerHTML = "<i></i>".repeat(k)+i;
      el("work").append(column);
    }
    el("due").textContent = "Still due · "+due+" copies · "+extra+" offers. Each bar is one copy at the switch below it.";
  }
  function draw() {
    const now = stack[stack.length-1], {row,offers} = now;
    const choices = actions(row,requests,offers);
    wheel(row,choices);
    for (const b of el("requests").children) pressed(b,has(requests,Number(b.textContent)));
    for (const b of document.querySelectorAll("[data-sites]"))
      pressed(b,b.dataset.sites === sites.filter(i => has(requests,i)).join(""));
    const focus = el("choices").contains(document.activeElement);
    el("choices").replaceChildren();
    for (const action of choices) {
      const b = document.createElement("button");
      const i = Number(action.slice(-1));
      b.textContent = action.startsWith("+") ? (i+1)%9+" offers to "+i : "Copy "+i;
      b.onclick = () => advance(action);
      el("choices").append(b);
    }
    if (!choices.length) el("choices").textContent = "No action remains.";
    el("offers").textContent = "Offers held · "+(sites.filter(i => has(offers,i)).join(", ") || "none");
    el("undo").disabled = stack.length===1;
    if (focus) (el("choices").firstElementChild || el("undo")).focus();
    if (el("reveal").open) account(now);
  }
  function advance(action) {
    const now = stack[stack.length-1];
    const [row,offers] = take(now.row,now.offers,action);
    const offer = action.startsWith("+");
    stack.push({row,offers,copies:now.copies+Number(!offer),written:now.written+Number(offer)});
    draw();
  }
  function restart() {
    const row = [...el("ends").value].map(bit => bit==="1" ? "101" : "010").join("");
    stack.length = 0;
    stack.push({row,offers:0,copies:0,written:0});
    draw();
  }
  for (const i of sites) {
    const b = document.createElement("button");
    b.textContent = i;
    b.onclick = () => {requests ^= 1 << i; restart();};
    el("requests").append(b);
  }
  for (const b of document.querySelectorAll("[data-sites]")) b.onclick = () => {
    requests = 0;
    for (const i of b.dataset.sites) requests |= 1 << Number(i);
    restart();
  };
  el("wheel").onclick = e => {
    const hit = e.target.closest("[data-copy]");
    if (hit) advance(hit.dataset.copy);
  };
  el("reveal").ontoggle = () => {if (el("reveal").open) account(stack[stack.length-1]);};
  el("ends").onchange = el("reset").onclick = restart;
  el("undo").onclick = () => {if (stack.length>1) stack.pop(); draw();};

  let pin=false, sixth=false;
  function compare() {
    const pair = Clearance.atTwo(pin);
    for (const [i,id] of ["agree","mixed"].entries()) {
      el(id).textContent = pair[i].slice(0,5).join(" ");
      const mark = document.createElement("b");
      mark.textContent = sixth ? pair[i][5] : "···";
      el(id).append(mark);
    }
    pressed(el("free"),!pin);
    pressed(el("pin"),pin);
    el("more").textContent = sixth ? "Cover the sixth entry" : "Read the sixth entry";
    const rule = pin ?
      "Zero stays shut if its incoming place was vacant at the join. It tells nobody. " :
      "Every switch uses the ordinary rule. ";
    el("verdict").textContent = rule + (!sixth ? "The first five entries match." : pin ?
      "Three like digits certify agreement. The opening digit between two opposites certifies mixed ends." :
      "The journals still match. In these runs they will agree for ever.");
  }
  el("pin").onclick = () => {pin=true; compare();};
  el("free").onclick = () => {pin=false; compare();};
  el("more").onclick = () => {sixth=!sixth; compare();};
  compare();
  size();
  document.querySelector('[data-sites="024"]').click();
})();
