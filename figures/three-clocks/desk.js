"use strict";

const $ = id => document.getElementById(id);
const set = (id, s) => { $(id).textContent = s; };
const pressed = (button, value) => button.setAttribute("aria-pressed", String(value));
const pick = items => items[Math.floor(Math.random() * items.length)];
const pad = n => String(n).padStart(2, "0");
const nameOf = {"3":"fixed short", "4":"fixed long", live:"moving"};
const letters = "ABC";
const row = sign => sign === "+" ? "101" : "010";
let key, shown, turn, frame, timer;
const visits = () => edition.rolls[key];
const tape = () => visits().slice(0, shown).map(m => m.ticket).join("");
const cards = document.querySelectorAll("[data-road]");
const clocks = document.querySelectorAll("[data-clock]");

// In this view only the issued prefix goes to the reader. The list of
// admissible words is public. It was printed by the Python observer.
function listen(word, guess) {
  const possible = [...new Set(Object.keys(edition.verdicts).filter(w => w.startsWith(word))
                                  .map(w => edition.verdicts[w]))];
  set("count", pad(word.length) + " / 06");
  $("mail").innerHTML = [...word.padEnd(6,"?")].map((bit,i) => {
    const paid = bit === "1", blank = bit === "?";
    const cls = paid ? "paid" : blank ? "blank" : "";
    const text = blank ? "Unissued" : paid ? "Extra" : "Joined";
    return `<li class="${cls}"><small>${pad(i+1)}</small><strong>${bit}</strong><span>${text}</span></li>`;
  }).join("");
  $("sixth").disabled = word.length === 6;
  set("sixth", word.length === 6 ? "All six delivered" : "Take ticket 6 →");
  for (const b of cards) pressed(b, b.dataset.road === guess);
  if (word.length === 5 && !guess) {
    set("verdict", "Would you ask for one more?");
    set("note", "Each extra trip punches a 1. You get no dates and no names. Try a road, or take the last ticket.");
  } else if (word.length === 6 && !guess) {
    set("verdict", "All six are in.");
    set("note", "Try covering the first two. Look for a pair of 1s side by side and a 0 on the same strip.");
  } else if (possible.length > 1) {
    set("verdict", possible.includes(guess) ? "It could be. So could another." : "That road is out.");
    set("note", "The roads still in play are " + possible.map(k => nameOf[k]).join(" and ") + ". Try the sixth ticket.");
  } else {
    const answer = possible[0];
    set("verdict", (answer === guess ? "Yes. The " : "It’s the ") + nameOf[answer] + " road.");
    set("note", word.length === 5 ? "This opening gives the game away in five. Try another hand." :
        "The last four read " + word.slice(2) + ". " + ({
          "3":"The extra trip comes every other time.",
          "4":"The post makes an extra trip on every visit.",
          live:"Only the moving road can give both a 0 and two consecutive 1s here."
        })[answer]);
  }
}
function deal(first) {
  key = first ? pick(["++-/3/0/0", "++-/3/1/0"]) :
        pick(Object.keys(edition.rolls).filter(k => k.endsWith("/0") && k !== key));
  shown = 5;
  turn = frame = 0;
  listen(tape());
}
$("again").onclick = () => deal(false);
$("sixth").onclick = () => { shown = 6; listen(tape()); };
for (const b of cards) b.onclick = () => listen(tape(), b.dataset.road);

// A film has three arrivals, up to three private copies, a crossing,
// six joined copies and a split. All rows and receipts are from the roll.
function stages(m) {
  const [a,b,c] = m.desk;
  const opening = n => row(m.signs[letters.indexOf(n)]);
  const bits = opening(a) + opening(b);
  const [start,read,last] = m.letters;
  const events = [
    {bits, title:"Open the post", note:`${a} and ${b} are held at vacant cuts. ${c} waits. Send one letter straight and one round the other two sides.`},
    {bits, title:"First arrival", note:`At ${start[0]}, the straight letter closes both contacts on the same shear. Send it straight back for one more passage.`},
    {bits, title:m.bright ? "Light at the receiver" : "Dark at the receiver", note:`At ${read[0]}, the ${read[1]} door opens second. ` +
        (m.bright ? "The ends agree. Both clocks can join." : `The ends differ. The ${read[1]} door selects ${m.payer} for a separate trip.`)},
    {bits, title:"Empty the road", note:`The last letter comes through the ${last[1]} door at ${last[0]}. ` +
        (m.payer ? `Open ${m.payer}’s last switch once. The other clock stays shut.` : "Keep both last switches shut until the cuts cross.")}
  ];
  let joined = false;
  let returns = "";
  for (const [bits, i] of edition.films[m.film]) {
    if (i === null) {
      joined = true;
      events.push({bits, joined, title:"Cross the cuts", note:"Join the two vacant links. Give each last switch one release. Watch for a return on each first wire."});
      continue;
    }
    const clock = m.desk[Math.floor(i/3)], n = i%3;
    let title = `${clock}${n} copies`;
    let note = "One letter advances. The switch copies its predecessor and the vacancy goes back one place.";
    if (n === 2) note = `${clock} spends its one release. Its last switch is now shut until the next permission.`;
    if (n === 0) {
      title = `${clock} returns`;
      if (joined) {
        returns += clock;
        note = returns.length === 1 ? "The first crossed receipt is in. The desk must wait for the other wire." :
          "Both crossed receipts are in. The desk can separate the clocks.";
      } else {
        note = "Punch a 1 on the ticket." + (key.split("/")[2] === "1" ? " Change the road." : " The road is locked.") +
          (key.endsWith("/0") ? ` Keep ${clock} for the next meeting.` : " The next pair is fixed.");
      }
    }
    events.push({bits, i, joined, title, note});
  }
  events.push({bits:events[events.length-1].bits, title:`Ticket ${m.ticket} issued`,
    note:`Separate the clocks. ${m.next[0]} stays to meet ${m.next[1]}. ${m.next[2]} waits. The field keeps decaying between visits.`});
  return events;
}

function drawing(m, scene) {
  const switches = scene.bits + row(m.signs[letters.indexOf(m.desk[2])]);
  const pts = [[198,70],[54,150],[198,230],[324,70],[468,150],[324,230],
               [666,70],[810,150],[666,230]];
  const exit = [1,2,0,4,5,3,7,8,6];
  if (scene.joined) { exit[2]=3; exit[5]=0; }
  let art = '<path stroke="#769994" stroke-dasharray="3 7" d="M572 20v260"/>';
  [150,372,714].forEach((x,n)=>{
    art += `<g transform="translate(${x},150)" fill="none" stroke="#9cd5c533">
       <circle r="112"/><circle r="105" stroke-width="4" stroke-dasharray="1 10"/>
       <circle r="68" stroke-dasharray="2 6"/><text y="10" fill="#fff6df" text-anchor="middle" stroke="none" font-family="Georgia,serif" font-size="43">${m.desk[n]}</text></g>`;
  });
  for (let i=0; i<9; i++) {
    const j=exit[i], [x,y]=pts[i], [u,v]=pts[j];
    const busy=switches[i]!==switches[j];
    const color=busy?"#8ce3d1":"#83a8a2";
    art+=`<g transform="translate(${x},${y}) rotate(${Math.atan2(v-y,u-x)*180/Math.PI})">
      <path d="M0 0H${Math.hypot(u-x,v-y)}" stroke="#0e3236" stroke-width="10"/>
      <path d="M0 0H${Math.hypot(u-x,v-y)}" stroke="${color}" stroke-width="${busy?3:1.5}"/>
      <path d="M${Math.hypot(u-x,v-y)-53} -6l12 6-12 6Z" fill="${color}"/>
      ${busy ? '<circle cx="67" r="8" fill="#8ce3d1" stroke="#123536" stroke-width="2"/>' : ""}</g>`;
  }
  for (let i=0; i<9; i++) {
    const [x,y]=pts[i], current=i===scene.i;
    art+=`<g transform="translate(${x},${y})" text-anchor="middle">
      <circle r="24" stroke="${current ? "#ffbf6a" : "#d3e2d5"}" stroke-width="2" fill="${current ? "#ffbf6a" : "#0d3033"}"/>
      <text y="9" font-size="28" fill="${current ? "#08292e" : "#f5efde"}">${switches[i]}</text>
      <text y="${i%3===0 ? -32:44}" font-size="17" fill="#b9d9cf">${m.desk[Math.floor(i/3)]}${i%3}</text></g>`;
  }
  art+=`<g fill="#b9d9cf" font-size="16" text-anchor="middle"><text x="260" y="293">${scene.joined?"JOINED":"SEPARATE"}</text><text x="715" y="293">WAITING</text></g>`;
  $("clocks").innerHTML = art;
  $("clocks").setAttribute("aria-label", m.desk.split("").map((n,i)=>n+" "+switches.slice(i*3,i*3+3)).join(", ") + (scene.joined ? ", joined" : ", separate"));
}

function paint() {
  const m = visits()[turn], list = stages(m), scene=list[frame];
  drawing(m, scene);
  set("stage", `Event ${pad(frame+1)} / ${list.length}`);
  set("pair", `${pad(turn+1)}     ${m.desk[0]} + ${m.desk[1]}`);
  set("transit", `Straight ${m.road}   /   detour ${13-m.road}`);
  set("event", scene.title);
  set("description", scene.note);
  $("step").max=list.length-1;
  $("step").value=frame;
  $("prev").disabled = frame===0 && turn===0;
  $("next").disabled = frame===list.length-1 && turn===visits().length-1;
  $("ink").style.width=(frame<2?0:100*m.low/edition.scale)+"%";
  $("threshold").style.left=edition.threshold*100+"%";
  set("speed", frame<2?"Awaiting letter":(m.low/edition.scale).toFixed(9));
  $("speed").title = frame<2 ? "" : "Upper bound " + (m.high/edition.scale).toFixed(9);
  for (const b of $("log").children) pressed(b, Number(b.dataset.index)===turn);
}

function stop() {
  clearInterval(timer);
  timer=null;
  set("play","Play");
}
function select(i) {
  stop();
  turn=i;
  frame=0;
  paint();
}
function setup() {
  const [signs,direct,live,cycle] = key.split("/");
  clocks.forEach((b,i) => {
    b.textContent = letters[i]+" "+signs[i];
    b.setAttribute("aria-label", "Turn clock "+letters[i]+", now "+row(signs[i]));
  });
  $("route").value=direct+"/"+live;
  $("invitation").value=cycle;
  $("log").innerHTML=visits().map((m,i)=>`<button data-index="${i}" aria-label="Meeting ${i+1}, ${m.desk.slice(0,2)}, ticket ${m.ticket}"><small>${pad(i+1)}</small>${m.desk.slice(0,2)}<b>${m.ticket}</b></button>`).join("");
  const bills = visits().filter(m=>m.payer).length;
  set("balance", `${bills} extras · ${6*visits().length + 3*bills} copies`);
  select(0);
}
function change(signs) {
  key=signs+"/"+$("route").value+"/"+$("invitation").value;
  shown=6;
  setup();
}
function advance(step) {
  frame+=step;
  if (frame<0) {
    turn--;
    frame=stages(visits()[turn]).length-1;
  } else if (frame>=stages(visits()[turn]).length) {
    turn++;
    frame=0;
  }
  paint();
  if ($("next").disabled) stop();
}
function view(inside) {
  stop();
  $("game").hidden=inside;
  $("bench").hidden=!inside;
  pressed($("look"),inside);
  pressed($("listen"),!inside);
  if (inside) setup();
  else listen(tape());
}
$("look").onclick = $("reveal").onclick = () => view(true);
$("listen").onclick = $("back").onclick = () => view(false);
$("example").onclick=()=>{ key="+-+/3/1/0"; shown=6; setup(); };
$("route").onchange=$("invitation").onchange=()=>change(key.slice(0,3));
clocks.forEach((b,i)=>b.onclick=()=>{
  const signs=key.slice(0,3).split("");
  signs[i]=signs[i]==="+"?"-":"+";
  change(signs.join(""));
});
$("log").onclick=e=>{
  const b=e.target.closest("button");
  if (b) select(Number(b.dataset.index));
};
$("step").oninput=e=>{stop();frame=Number(e.target.value);paint();};
$("prev").onclick=()=>{stop();advance(-1);};
$("next").onclick=()=>{stop();advance(1);};
$("play").onclick=()=>{
  if (timer) return stop();
  if ($("next").disabled) select(0);
  set("play","Pause");
  timer=setInterval(()=>advance(1),720);
};
document.addEventListener("keydown",e=>{
  if ($("bench").hidden || e.target.closest("input,button,select,a") || e.altKey || e.ctrlKey || e.metaKey) return;
  if (e.key==="ArrowRight") $("next").click();
  else if (e.key==="ArrowLeft") $("prev").click();
  else if (e.key===" ") $("play").click();
  else return;
  e.preventDefault();
});
deal(true);
view(false);
