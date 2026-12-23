// Ports name ends of wires. An arrival tries just its own destination.
'use strict';
const Occasion = (() => {
  const node = typeof module !== 'undefined';
  const {move, join} = node ? require('../../site/slips.js') : Slips;
  const layout = node ? require('../../notes/occasion/press.json') :
    JSON.parse(document.getElementById('wiring').textContent);
  const {openings,supply,sum,marks,compare,reader} = node ? require('./ear.js') : QuietEar;
  const ends = ['aOut','bOut'];

  function press(wires=layout) {
    const supplied=new Set(), seated=new Map(), free=new Map();
    const destination=new Map();
    for (const [out,inputs] of Object.entries(wires)) {
      for (const wire of inputs) {
        if (destination.has(wire)) throw Error('A wire may be spent only once');
        destination.set(wire,out);
      }
    }
    function arrive(wire,slip) {
      const out=destination.get(wire);
      if (!out || seated.has(wire)) throw Error('Unavailable inlet');
      seated.set(wire,slip);
      const ports=wires[out];
      if (!ports.every(key=>seated.has(key))) return;
      const inputs=ports.map(key=>seated.get(key));
      const result=inputs.length===2 ? join(...inputs) : move(inputs[0]);
      if (!result) return;
      for (const key of ports) seated.delete(key);
      if (ends.includes(out) || out==='road') free.set(out,result);
      else arrive(out,result);
    }
    function offer(port,slip) {
      if (!['a','b','spareA','spareB'].includes(port) || supplied.has(port))
        throw Error('Source spent or unknown');
      supplied.add(port);
      arrive(port,slip);
    }
    function wander(place) {
      if (!free.has(place)) return false;
      const next=move(free.get(place));
      if (!next) return false;
      free.set(place,next);
      return true;
    }
    function send(place) {
      if (!ends.includes(place) || !free.has(place)) return false;
      const slip=free.get(place);
      free.delete(place);
      arrive(place,slip);
      return true;
    }
    function take() {
      const slip=free.get('road');
      free.delete('road');
      return slip;
    }
    return {offer,wander,send,take,has:place=>free.has(place)};
  }

  // Fixed public examples on a separate machine. No peek into a live deal.
  function trial(change) {
    const wires={...layout};
    if (change==='shift') {
      wires.extra=['a4'];
      wires.aJoin=['extra','spareA'];
    }
    if (change==='skip') {
      wires.aOut=wires.aJoin;
      delete wires.aJoin;
    }
    const bench=press(wires);
    const right=change==='skip'?1:['blank','interrupt'].includes(change)?2:0;
    bench.offer('a',openings[0]);
    bench.offer('spareA',supply.spareA);
    bench.offer('b',openings[right]);
    bench.offer('spareB',supply.spareB);
    if (!['skip','blank'].includes(change)) bench.wander('bOut');
    bench.send('aOut');
    bench.send('bOut');
    if (change==='interrupt') bench.wander('road');
    const hand=bench.take();
    if (!move(hand)) return {hand,words:[],answer:null};
    const result=compare([marks(sum(hand))]);
    if (result!==null) return {hand,words:[sum(hand)],answer:result};
    let next=move(hand);
    if (change==='interrupt') next=move(move(next));
    const words=[sum(hand),sum(next)];
    return {hand,words,answer:compare(words.map(marks))};
  }

  return {openings,supply,press,reader,marks,compare,trial};
})();
if (typeof module!=='undefined') module.exports=Occasion;
