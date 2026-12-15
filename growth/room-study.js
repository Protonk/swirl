"use strict";
// From the repository root, run node growth/room-study.js [output-directory].
// Only Node's built-in modules. The same Room drives the offline player.
const {release,classify,Room,pack}=require("./room.js");
const assert=require("node:assert/strict");
const fs=require("node:fs"),path=require("node:path");

function measure(room) {
  const {cells,peak,squares,foldSquares,home,radius,r90,r99}=room.measure();
  return [room.touched.size,cells.size,peak,squares,foldSquares,home,radius,r90,r99,room.fresh];
}
function shellStudy(room,rows) {
  const {map,rule}=room;
  const bins=new Map();
  for(let r=8;r<=1024;r*=2) bins.set(r,[0,0,0,0,0]);
  const lit=new Set();
  function bin(x,y,z,mark) {
    const d=Math.max(x-2,1-x,y-2,1-y,z-2,1-z);
    // The axial tube, slab and box contain exactly the same readings.
    assert(Math.max(y-2,1-y,z-2,1-z)<8);
    if(d<8 || d>=2048) return;
    const row=bins.get(2**Math.floor(Math.log2(d)));
    if(!mark) {row[4]++;return;}
    row[x<2?0:1]++;
    const cell=pack([x,y,z]);
    if(!lit.has(cell)) row[x<2?2:3]++;
    lit.add(cell);
  }
  for(const key of room.touched) {
    const i=key%map.base.length;
    const [x,y,z]=room.offsets[Math.floor(key/map.base.length)];
    bin(x+map.x[i],y+map.y[i],z+map.z[i],true);
  }
  for(let tag=1;tag<=room.count;tag++) bin(...room.point(tag),false);
  for(const [r,counts] of bins) {
    const [minus,plus,left,right]=counts;
    assert.deepEqual([minus,plus,left,right],[40*r,13*r,19*r,15*r/2]);
    rows.push([rule,room.time,r,...counts,512*r,192*r*r,56*r**3]);
  }
}

function study(folder) {
  const history=[["side","seed","warm","switch","cut","digest","open","lines","passengers",
    "finite_slots","rule","elapsed","touched","cells","peak","squares","fold_squares","home",
    "radius","r90","r99","fresh"]];
  const shells=[["rule","elapsed","R","slots_minus","slots_plus","cells_minus","cells_plus",
    "letters_now","tube_volume","slab_volume","box_volume"]];
  function run(n,seed,warm,end,rules,series=false,cut=[0,0,0],sigma=1) {
    const map=release(n,seed,warm,sigma,cut);
    const {open,leaders,passengers,bounded}=classify(map);
    const meta=[n,seed,warm,sigma,cut.join("."),map.digest,open,leaders.length,passengers,bounded];
    for(const rule of rules) {
      const room=new Room(map,rule);
      for(let t=0;t<=end;t++) {
        if(t===end || (series && (t&(t-1))===0)) history.push([...meta,rule,t,...measure(room)]);
        if(t<end) room.step();
      }
      if(end===65536) shellStudy(room,shells);
    }
  }
  for(const warm of [0,64,79,80,89,90,91]) {
    run(4,4,warm,warm===80?65536:2048,["local","held"],true);
    run(4,4,warm,2048,["shared"],true);
  }
  // All other placements of the opening cut. The unshifted case is above.
  for(let i=1;i<64;i++) run(4,4,80,2048,["local","held"],false,[i%4,(i>>2)%4,i>>4]);
  // Same sequence of seeds as the first post survey. No selection on winding.
  for(let i=0;i<12;i++) {
    const seed=(25+Math.imul(i,0x9e3779b9))>>>0;
    for(const warm of [0,80,256]) run(4,seed,warm,2048,["local","held"]);
    if(i<3) for(const warm of [0,64,256]) run(8,seed,warm,1024,["local","held"]);
  }
  for(const sigma of [1,-1]) run(16,25,96,256,["local","held"],false,[0,0,0],sigma);
  fs.mkdirSync(folder,{recursive:true});
  for(const [name,rows] of [["releases",history],["shells",shells]]) {
    fs.writeFileSync(path.join(folder,name+".csv"),rows.map(row=>row.join(",")+"\n").join(""));
    console.log(name,rows.length-1,"measurements");
  }
}
if(require.main===module) study(process.argv[2]||path.join(__dirname,"room-data"));
module.exports={measure};
