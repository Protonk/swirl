// Replay reports at integer readings. The search sees counts; splits and
// neighbouring marks are held out until a candidate has been selected.
const FilamentFind=((AntSky,Paper,Bottle,Scale)=>{
  'use strict';
  const wrap=k=>((k%AntSky.size)+AntSky.size)%AntSky.size;
  function gcd(a,b){return b?gcd(b,a%b):a}
  // A boundary belongs to the bin on its right. For the original use the
  // rational numerator and denominator before division, avoiding rounding.
  function bins(reports,parts){
    const counts=Array(parts).fill(0);
    for(const p of reports){
      const index=p.r===undefined?Math.floor(parts*p.offset):
        Math.floor(parts*((128*p.side+p.r)%(2*p.r))/(2*p.r));
      counts[Math.max(0,Math.min(parts-1,index))]++;
    }
    return counts;
  }
  function compareBins(target,match,parts){
    const a=target.map(r=>bins(r.reports,parts));
    const b=match.map(r=>bins(r.reports,parts));
    const errors=a.map((row,i)=>row.reduce((sum,n,j)=>sum+Math.abs(n-b[i][j]),0));
    return {a,b,errors,disagree:errors.filter(n=>n>0).length,first:errors.findIndex(n=>n>0)};
  }
  function windowOf(source,aim,mark,start,length){
    const marks=source?Bottle.marks(aim):AntSky.directions;
    return Array.from({length},(_,i)=>{
      const k=wrap(start+i),reports=[];
      const row=source?source.look(k,(s,id,offset)=>{
        if(s===mark)reports.push({id,offset});
      },aim):AntSky.look(k,(s,id,side,r)=>{
        if(s!==mark)return;
        const roadPlace=wrap(k+id),dx=AntSky.x[roadPlace]-AntSky.x[k],dy=AntSky.y[roadPlace]-AntSky.y[k];
        const g=gcd(Math.abs(dx),Math.abs(dy));
        reports.push({id,roadPlace,ray:[dx/g,dy/g],side,r,
          offset:((128*side+r)%(2*r))/(2*r)});
      });
      const [left,right]=bins(reports,2);
      return {k,count:row[mark],left,right,reports,
        before:mark>0?row[mark-1]:aim==='all'?row[marks-1]:null,
        after:mark<marks-1?row[mark+1]:aim==='all'?row[0]:null};
    });
  }
  function papers(){
    const list=[];
    for(const [n,b] of [[36,31],[44,26],[89,86],[13,8],[21,13],[34,20],[55,34],
      [8,5],[10,6],[12,7],[17,10],[21,17],[26,19],[31,23],[34,29],
      [36,24],[36,29],[44,30],[44,40],[50,37],[55,43],[60,41],[65,50],
      [72,53],[89,55],[89,68],[89,80],[100,71],[121,93],[144,100],[144,139]]){
      let field=Paper.place(Paper.blank(),BigInt(n),500);
      field=Paper.write(field,[BigInt(n-b),BigInt(b)],500);
      field=Paper.call(field).field;
      list.push({field,build:'Table '+n+' · traveller '+(n-b)+' → '+b+' · Call once.',
        hash:Paper.pack(field,{centre:Math.floor(Scale.rank(BigInt(n))),zoom:1})});
    }
    for(const [n,a,b] of [[13,5,3],[21,5,8],[34,8,13]]){
      const field=Paper.write(Paper.place(Paper.blank(),BigInt(n),500),[BigInt(a),BigInt(b)],400);
      list.push({field,build:'Table '+n+' · traveller '+a+' → '+b+' · Leave uncalled.',
        hash:Paper.pack(field,{centre:Math.floor(Scale.rank(BigInt(n))),zoom:1})});
    }
    return list;
  }
  function score(target,counts,start){
    let loss=0;
    for(let j=0;j<target.length;j++)loss+=Math.abs(target[j]-counts[wrap(start+j)]);
    return loss;
  }
  // Keep one best alignment per paper. On ties choose the earliest reading.
  function candidate(paper,aim,mark,target){
    const source=Bottle.record(paper.field,{alignment:'oldest'});
    const counts=Uint16Array.from({length:AntSky.size},(_,k)=>source.look(k,null,aim)[mark]);
    let best=Infinity,start=0;
    for(let k=0;k<AntSky.size;k++){
      const loss=score(target,counts,k);
      if(loss<best){best=loss;start=k}
    }
    return {...paper,source,start,score:best};
  }
  function heldOut(target,match){
    let split=0,neighbours=0;
    for(let i=0;i<target.length;i++){
      const a=target[i],b=match[i];
      split+=Math.abs(a.left-b.left)+Math.abs(a.right-b.right);
      neighbours+=Math.abs(a.before-b.before)+Math.abs(a.after-b.after);
    }
    return {split,neighbours};
  }
  return {wrap,windowOf,papers,score,candidate,heldOut,bins,compareBins};
})(...(typeof module==='undefined'?[AntSky,Paper,Bottle,Scale]:[
  require('../road.js'),require('../../../site/freehand/field.js'),
  require('../freehand/bottle.js'),require('../../../site/freehand/ruler.js')
]));
if(typeof module!=='undefined')module.exports=FilamentFind;
