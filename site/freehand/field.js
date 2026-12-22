// The two lists are in order of release. A piece has an identity while
// on the paper. A hand can lift just one of two otherwise identical slips.
const Paper = ((flight) => {
  'use strict';
  const rules=typeof module==='undefined' ? Slips : require('../slips.js');
  const blank = () => ({tables:[],queue:[]});
  const table = (n,lane,guest=null) => ({n,lane,guest});
  const slip = (pair,lane) => ({pair,lane});
  const high = ([a,b]) => a>b ? a : b;
  const at = (field,n) => field.tables.find(t=>t.n===n);

  function put(field,piece) {
    if (piece.pair) return {...field,queue:[...field.queue,piece]};
    return {...field,tables:[...field.tables,piece]};
  }
  function lift(field,piece) {
    const list = piece.pair ? 'queue' : 'tables';
    return {...field,[list]:field[list].filter(p=>p!==piece)};
  }
  function release(field,piece,lane,flip=false) {
    if (piece.pair && flip) return put(field,slip([piece.pair[1],piece.pair[0]],lane));
    return put(field,{...piece,lane});
  }
  function place(field,n,lane) {
    return put(field,table(n,lane));
  }
  function relocate(field,piece,n,lane) {
    return put(field,table(piece.guest ? piece.n : n,lane,piece.guest));
  }

  // Several hands can lift neighbours and be cancelled in any order.
  // Keep their places until the next call, even if more ink arrives.
  class Holds {
    constructor() { this.order=new Map(); }
    forget() { this.order.clear(); }
    reserved(piece) { return this.order.has(piece); }
    take(field,piece) {
      for (const item of piece.pair ? field.queue : field.tables) {
        if (!this.order.has(item)) this.order.set(item,this.order.size);
      }
      return lift(field,piece);
    }
    cancel(field,piece) {
      if (!this.order.has(piece)) return put(field,piece);
      const key=piece.pair ? 'queue' : 'tables';
      const list=field[key].slice();
      const index=list.findIndex(p=>!this.order.has(p) || this.order.get(p)>this.order.get(piece));
      list.splice(index<0 ? list.length : index,0,piece);
      return {...field,[key]:list};
    }
  }

  // Keep the ends of monotone runs. A reversal writes a second slip
  // on release. Intermediate samples on the same run write nothing.
  function extend(path,n) {
    const i = path.length-1;
    if (path[i]===n) return;
    if (i>0 && (n>path[i])===(path[i]>path[i-1])) path[i]=n;
    else path.push(n);
  }
  // A triangle can name the sum of the last slip instead of its second
  // entry. Keep the turns of the actual stroke, not of the inferred pair.
  function draft(path,lane,target=null) {
    const pieces=[];
    if (!path.length) return {pieces,aimed:false};
    const start=path[path.length-2] ?? path[0];
    const addend=target===null ? 0n : target-start;
    const aimed=addend>0n && addend!==start;
    const end=aimed ? addend : path[path.length-1];
    if (path.length===1 && !aimed) return {pieces,aimed};
    for (let i=1;i<path.length-1;i++) pieces.push(slip([path[i-1],path[i]],lane));
    pieces.push(slip([start,end],lane));
    return {pieces,aimed};
  }
  function write(field,path,lane,target=null) {
    const {pieces}=draft(path,lane,target);
    if (!pieces.length) return field;
    return {...field,queue:field.queue.concat(pieces)};
  }

  function call(field) {
    if (!field.queue.length) return null;
    const [source,...rest] = field.queue;
    const [a,b] = source.pair;
    const seat = at(field,a+b);
    // Give the existing one-table rule just this caller and the oldest
    // matching table. Keep every other slip and table out of the meeting.
    const {word,guest,after} = flight.move({
      queue:[source.pair], table:seat?.n ?? null, seated:seat?.guest ?? null
    });
    let tables = field.tables, made = null;
    if (seat && !seat.guest) {
      made = table(word,seat.lane,guest);
      tables = tables.map(t=>t===seat ? made : t);
    } else if (seat) {
      tables = tables.filter(t=>t!==seat);
      if (after.table) {
        made = table(after.table,seat.lane);
        tables.push(made);
      }
    }
    const out = after.queue.map(pair=>slip(pair,seat?.lane ?? source.lane));
    return {source,seat,word,guest,made,out,field:{tables,queue:rest.concat(out)}};
  }

  // A fragment describes a cut between calls. No renderer state, history
  // or wall time is needed to resume it. Positions are thousandths across.
  const home = () => ({centre:6, zoom:1});
  const limit = 65536;
  function pack(field,view=home()) {
    const tables = field.tables.map(t=>[t.n,t.lane,...(t.guest || [])].join('.'));
    const slips = field.queue.map(p=>[...p.pair,p.lane].join('.'));
    const hash = '#1/'+tables.join(',')+'/'+slips.join(',')+'/'+view.centre+','+view.zoom;
    if (hash.length>limit) throw new Error('Too much ink for one link.');
    return hash;
  }
  function unpack(hash) {
    const bad = () => {throw new Error('This link has an unreadable position.');};
    if (hash.length>limit) bad();
    const parts = hash.split('/');
    if (parts.length!==4 || parts[0]!=='#1') bad();
    const num = s => /^[1-9][0-9]*$/.test(s) ? BigInt(s) : bad();
    const lane = s => /^(0|[1-9][0-9]{0,3})$/.test(s) && Number(s)<=1000 ? Number(s) : bad();
    const rows = s => s ? s.split(',').map(row=>row.split('.')) : [];
    const tables = rows(parts[1]).map(row=>{
      if (row.length!==2 && row.length!==4) bad();
      const n=num(row[0]), x=lane(row[1]);
      if (row.length===2) return table(n,x);
      const a=num(row[2]), b=num(row[3]), y=a<b?a:b;
      if (high([a,b])!==n || !rules.admissible(n,y)) bad();
      return table(n,x,[a,b]);
    });
    const queue = rows(parts[2]).map(row=>{
      if (row.length!==3) bad();
      const a=num(row[0]), b=num(row[1]);
      if (a===b) bad();
      return slip([a,b],lane(row[2]));
    });
    if (!/^[0-9]+(?:\.[0-9]+)?,[0-9]+(?:\.[0-9]+)?$/.test(parts[3])) bad();
    const view = parts[3].split(',').map(Number);
    const [centre,zoom] = view;
    if (view.length!==2 || !(centre>=2 && centre<=320000 && zoom>=.25 && zoom<=1024)) bad();
    return {field:{tables,queue},view:{centre,zoom}};
  }
  return {blank,home,high,at,lift,release,place,relocate,Holds,extend,draft,write,call,pack,unpack};
})(typeof module!=='undefined' ? require('../glider/flight.js') : Flight);
if (typeof module!=='undefined') module.exports = Paper;
