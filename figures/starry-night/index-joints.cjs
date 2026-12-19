// Exhaustive preparation. No browser, packages or other repository required.
const {readFileSync,writeFileSync}=require('node:fs');
const {join}=require('node:path');
const assert=require('node:assert/strict');
const {scope,flow,routes}=require('./field.js');
const {possible}=require('./envelope.cjs');

function source(keys) {
  // Store differences of consecutive addresses in the register.
  const gaps=keys.map((key,i)=>key-(keys[i-1] || 0));
  const lines=[];
  for (let i=0;i<gaps.length;i+=32) lines.push('    '+gaps.slice(i,i+32).join(','));
  return `// Joint addresses only. Rebuild with node index-joints.cjs --write.
const Joints = (() => {
  let key=0;
  return [
${lines.join(',\n')}
  ].map(gap=>key+=gap);
})();
if (typeof module !== 'undefined') module.exports=Joints;
`;
}

if (require.main===module) {
  const counts=new Map(), {visit,list}=routes.ordinary(...scope.eyes);
  const key=(i,j)=>i*(2*flow.END+1)+flow.END+j;
  let total=0;
  for (let n=0;n<=flow.LAST;n++) {
    total+=visit(n,true,(_x,_y,_z,i,j)=>{
      const k=key(i,j);
      counts.set(k,(counts.get(k)||0)+1);
    });
  }
  // Keep the complete passage and a superset for all future readings.
  const keys=new Set(counts.keys());
  assert.equal(counts.size,30684);
  assert.equal(total,4444183);
  for (const p of list) if (possible(p)) keys.add(key(p.i,p.j));
  const text=source([...keys].sort((a,b)=>a-b));
  const path=join(__dirname,'joints.js');
  if (process.argv.includes('--write')) writeFileSync(path,text);
  else assert(readFileSync(path,'utf8')===text,'Regenerate the joint index');
  const permanent=[...counts.values()].filter(v=>v===flow.LAST+1).length;
  console.log({total,joints:counts.size,permanent,index:keys.size});
}
module.exports=source;
