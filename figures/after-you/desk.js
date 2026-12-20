"use strict";
const $ = id => document.getElementById(id);
const set = (id, value) => { $(id).textContent = value; };
const pair = ([a,b]) => "(" + a + ", " + b + ")";
const sum = ([a,b]) => a + b;
const join = ([a,b],[c,d]) => [a + c, b + d];
const opening = [[3,5], [5,3]];

function move([a,b]) {
  if (a === b) return null;
  return a < b ? [a+b,b] : [a,a+b];
}

function write(start, strokes) {
  let hand = start;
  for (const c of strokes) {
    if (c === "+") hand = join(hand, [1,1]);
    hand = move(hand);
  }
  return hand;
}

const spelling = bits => [...bits].map(b => b === "0" ? ".." : ".+.").join("") + "+.";
const ink = text => text.replaceAll(".", "·").replaceAll("+", "<b>+</b>");

let word = "", extra = 0, hands = [], receipts = [], publicNumber = null;
const privateLimit = Math.floor(edition.extra / 2);
const foldedLimit = edition.extra - privateLimit;
const stages = ["First slip", "Second slip"];

function title(status, prompt) {
  set("status", status);
  set("prompt", prompt);
}

function compose() {
  $("editor").hidden = false;
  $("sample").hidden = hands.length > 0;
  $("delivery").hidden = true;
  const first = hands.length === 0;
  title(stages[hands.length] + " · private", first
    ? "Write a secret word of up to four digits. Keep adding after you finish. Can your partner still read what you wrote?"
    : "Your partner’s slip is folded. Write your own letter and choose how much further to go before you meet.");
  set("seal", first ? "Fold & pass →" : "Fold the second slip →");
  draw();
}

function draw() {
  const start = opening[hands.length];
  const marks = word ? spelling(word) : "";
  const hand = write(start, marks + ".".repeat(extra));
  set("start", "From " + pair(start));
  set("total", "Total " + sum(hand));
  set("a", hand[0]);
  set("b", hand[1]);
  $("a").classList.toggle("small", hand[0] < hand[1]);
  $("b").classList.toggle("small", hand[0] > hand[1]);
  $("a").parentElement.dataset.size = sum(hand) > 9999 ? "long" : "";
  $("word").innerHTML = [...word.padEnd(edition.bits)].map(b =>
      b === " " ? "<span></span>" : '<span class="filled">' + b + "</span>").join("");
  $("tape").innerHTML = marks ? ink(marks) + "<span>" + "·".repeat(extra) + "</span>"
    : "<small>Choose a digit to begin</small>";
  set("cost", "Slips of ones  " + (marks.split("+").length - 1));
  set("moves", "Moves  " + (marks.length + extra));
  set("more", extra);
  $("one").disabled = $("zero").disabled = word.length >= edition.bits;
  $("undo").disabled = $("seal").disabled = !word;
  $("less").disabled = !extra;
  $("plus").disabled = !word || extra >= privateLimit;
}

function present(station, number, detail, buttons) {
  $("editor").hidden = true;
  $("sample").hidden = true;
  $("delivery").hidden = false;
  set("station", station);
  set("number", number);
  set("detail", detail);
  $("actions").replaceChildren();
  for (const [label, action, disabled] of buttons) {
    const button = document.createElement("button");
    button.textContent = label;
    button.onclick = action;
    button.disabled = Boolean(disabled);
    $("actions").append(button);
  }
  $("delivery").focus();
}

function fold() {
  const slip = write(opening[hands.length], spelling(word) + ".".repeat(extra));
  // Clear the composing desk. There is no stored transcript in the folded hand.
  word = "";
  extra = 0;
  draw();
  hands.push(slip);
  if (hands.length === 2) return folded([0, 0]);
  title("Pass the screen", "Give the other player the screen before opening the next slip.");
  present("First slip folded", "Over to you", "The first slip now holds just two integers.",
          [["Open second slip →", compose]]);
}

function folded(counts) {
  title("Together", "Both letters are folded. Can you change either calculation without changing its message?");
  const advance = i => {
    hands[i] = move(hands[i]);
    counts[i]++;
    folded(counts);
  };
  present("Additions under the cover", counts.join("  /  "),
          "Give either slip up to " + foldedLimit + " more plain additions, or join them now.",
          [["Join the slips →", meet],
           ["Move first slip", () => advance(0), counts[0] >= foldedLimit],
           ["Move second slip", () => advance(1), counts[1] >= foldedLimit]]);
}

function meet() {
  receipts = hands.map(([a,b]) => join([a,b], [b,a]));
  const replacement = move(join(...hands));
  publicNumber = replacement && Math.max(...replacement);
  showReply();
}

function showReply() {
  title("Together", "At the join you keep your own total. See what reaches the two of you.");
  if (publicNumber === null) {
    present("Waiting", "…", "No number has arrived. Silence alone can’t tell a player why.",
            [["Lift the cover →", reveal], ["New letters", reset]]);
  } else {
    present("First replacement", publicNumber, "Read in turn. Open only your own total, then cover it for your partner.",
            [["First reader", () => read(0)], ["Second reader", () => read(1)], ["Lift the cover", reveal]]);
  }
}

function read(i) {
  const total = receipts[i][0];
  title(stages[i] + " · private", "Which word did your partner send?");
  const other = publicNumber - total;
  present("First replacement − your total", publicNumber + " − " + total,
          "The other slip totals " + other + ". Try reading it before turning the letter over.",
          [["Read the letter →", () => {
            // The public book is printed by swirl.dido, before either player writes.
            const [message, recovered] = edition.book[other];
            present("Your partner wrote", message,
                    "From " + publicNumber + " and " + total + " you can recover every stroke.\n" +
                    recovered.replaceAll(".", "·"),
                    [["Cover & pass →", showReply]]);
          }], ["Cover & pass", showReply]]);
}

function reveal() {
  const joined = join(...hands);
  title("Under the cover", "Here are both slips just before the join.");
  const explanation = publicNumber === null
    ? "Equal entries. Neither is smaller, so there is no legal move."
    : "Replace the smaller entry by " + publicNumber + ". The two private totals were " +
      hands.map(sum).join(" and ") + ".";
  present("Left to left · right to right", pair(joined), hands.map(pair).join(" + ") + "\n" + explanation,
          [["New letters →", reset], ["Back to the join", showReply]]);
}

function reset() {
  word = "";
  extra = 0;
  hands = [];
  receipts = [];
  publicNumber = null;
  $("actions").replaceChildren();
  set("number", "");
  set("detail", "");
  compose();
  mode(false);
}

$("zero").onclick = () => { word += "0"; draw(); };
$("one").onclick = () => { word += "1"; draw(); };
$("undo").onclick = () => { word = word.slice(0, -1); if (!word) extra = 0; draw(); };
$("less").onclick = () => { extra--; draw(); };
$("plus").onclick = () => { extra++; draw(); };
$("seal").onclick = fold;
$("reset").onclick = reset;
$("sample").onclick = () => {
  reset();
  hands = [write(opening[0], spelling("0")), write(opening[1], spelling("1") + ".")];
  meet();
};

// On the public bench both players can inspect every stroke and try illegal spellings.
const cases = [
  [".", ".", "You’ve both written eight. Give one slip another move. Now give the other the same move."],
  ["+.", "..", "Only one of you spent a slip of ones. Can any number of further plain additions stop the game?"],
  ["+..", ".++", "The entries match in reverse order. Take back the last move on each to find where the two spellings differed."],
  ["..+.", ".+.+..", "One slip says 0. The other says 1 and goes one addition further. Try moving either again."],
  ["..+.", ".+..+.+..", "The first slip says 0 and the second says 11. Keep the first slip’s total in mind. Now try the other way of getting 788."],
  ["..+...", "....+....", "The first slip still says 0. The second now says 00. Even the joined entries agree with the other 788. Which private total changed?"]
];
let paths = [];

function showCase(index) {
  paths = cases[index].slice(0,2);
  set("challenge", cases[index][2]);
  for (const button of document.querySelectorAll("[data-case]")) {
    button.setAttribute("aria-pressed", Number(button.dataset.case) === index);
  }
  bench();
}

function bench() {
  const current = paths.map((path, i) => write(opening[i], path));
  const together = join(...current);
  const next = move(together);
  set("equation", "Joined " + pair(together) + (next ? "   →   " + Math.max(...next) : "   ·   No move"));
  paths.forEach((path, i) => {
    const row = $("hands").children[i];
    row.querySelector("strong").textContent = pair(current[i]);
    row.querySelector("span").innerHTML = path ? ink(path) : "—";
    for (const button of row.querySelectorAll("button")) {
      button.disabled = button.dataset.step === "undo" ? !path : path.length >= 18;
    }
  });
}

for (let i = 0; i < 2; i++) {
  const row = document.createElement("div");
  row.className = "hand";
  row.innerHTML = '<strong></strong><span></span><div></div>';
  for (const [step, label] of [[".", "· Plain"], ["+", "+ Mark"], ["undo", "Undo"]]) {
    const button = document.createElement("button");
    button.dataset.step = step;
    button.textContent = label;
    button.setAttribute("aria-label", stages[i] + " " + label);
    button.onclick = () => {
      paths[i] = step === "undo" ? paths[i].slice(0, -1) : paths[i] + step;
      bench();
    };
    row.querySelector("div").append(button);
  }
  $("hands").append(row);
}
for (const button of document.querySelectorAll("[data-case]")) {
  button.onclick = () => showCase(Number(button.dataset.case));
}
function mode(lab) {
  $("lab").hidden = !lab;
  $("game").hidden = lab;
  $("letters").setAttribute("aria-pressed", !lab);
  $("bench").setAttribute("aria-pressed", lab);
}
$("letters").onclick = () => mode(false);
$("bench").onclick = () => mode(true);
showCase(0);
reset();
