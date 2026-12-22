// This instrument reads the same reports as the sky. No ink or pixels enter
// either the measurements or the search score.
const Filament=(()=>{
  'use strict';
  const {windowOf,papers,candidate,heldOut,bins,compareBins}=FilamentFind;
  const svgNS='http://www.w3.org/2000/svg';
  let dialog,state,epoch=0;
  let resolution=0;
  const el=id=>dialog.querySelector('#fil-'+id);
  function node(tag,text,cls){
    const n=document.createElement(tag);
    if(text!==undefined)n.textContent=text;
    if(cls)n.className=cls;
    return n;
  }
  function svg(tag,attrs){
    const n=document.createElementNS(svgNS,tag);
    for(const [key,value] of Object.entries(attrs))n.setAttribute(key,value);
    return n;
  }
  function originalLink(){
    const url=new URL(location.href);
    url.search='?inspect=110,256,57';url.hash='';
    return url.href;
  }
  function matchLink(match){
    const url=new URL(SkyLink.sky(location.href,match.hash,state.aim,{ant:match.start,alignment:match.source.alignment}));
    const params=url.searchParams;
    params.delete('freehand');
    params.set('inspect',[state.mark,match.start,state.length].join(','));
    params.set('freehand','');
    return url.href;
  }
  function build(){
    dialog=document.getElementById('inspector');
    dialog.innerHTML=`
      <header><div><h2>Inspect a filament</h2><p id="fil-origin"></p></div>
      <button type="button" id="fil-close" aria-label="Close inspector">×</button></header>
      <form id="fil-window"><label>Mark<input id="fil-mark" type="number" min="0" required></label>
        <label>First reading<input id="fil-start" type="number" min="0" max="2047" required></label>
        <label>Readings<input id="fil-length" type="number" min="1" max="128" required></label>
        <button type="submit">Read window</button></form>
      <div class="fil-options"><label><input type="checkbox" id="fil-neighbours"> Adjacent marks</label>
        <a id="fil-example">Try mark 110</a></div>
      <div class="fil-options fil-findbar"><button type="submit" form="fil-window" id="fil-find">Find in Freehand</button>
        <button type="button" id="fil-cancel" hidden>Cancel</button><output id="fil-status" aria-live="polite"></output></div>
      <div id="fil-active" hidden></div>
      <figure><figcaption>Reports per reading <span id="fil-legend"></span></figcaption>
        <div id="fil-counts" class="fil-chart"></div></figure>
      <figure><figcaption>Reports within the mark
          <label>Resolution <select id="fil-resolution" aria-label="Detector resolution">
            <option value="0">Bearings</option><option value="2">Halves</option><option value="4">Quarters</option>
          </select></label></figcaption>
        <div class="fil-options"><span id="fil-split-legend"></span><button type="button" id="fil-difference" hidden></button></div>
        <div id="fil-bearing" class="fil-chart"></div>
        <div id="fil-bin-reading" hidden></div></figure>
      <div class="fil-ruler"><button type="button" id="fil-prev" aria-label="Previous reading">←</button>
        <label><span id="fil-reading"></span><input type="range" id="fil-row" min="0" aria-label="Select reading"></label>
        <button type="button" id="fil-next" aria-label="Next reading">→</button></div>
      <p id="fil-summary"></p>
      <details open><summary>Recorded reports at this reading</summary><div id="fil-reveal"></div></details>
      <section class="fil-search">
        <h3>Find in Freehand</h3><p>Search 34 small papers in the earlier oldest-table drawing, every reading in their 2,048-reading exposures. Match the counts at this mark. Compare the split and adjacent marks afterward.</p>
        <div id="fil-results"></div>
      </section>`;
    el('close').onclick=()=>dialog.close();
    dialog.addEventListener('close',()=>{epoch++;});
    window.addEventListener('resize',()=>{if(dialog.open)render()});
    el('window').onsubmit=e=>{
      e.preventDefault();
      // Searching directly after editing a field must use the new readings.
      const mark=el('mark').valueAsNumber,start=el('start').valueAsNumber,length=el('length').valueAsNumber;
      if(mark!==state.mark||start!==state.start||length!==state.length){
        Object.assign(state,{mark,start,length});
        reload();
      }
      if(e.submitter===el('find'))search();
    };
    el('example').href=originalLink();
    el('example').onclick=e=>{
      if(state.source)return;
      e.preventDefault();
      open({mark:110,start:256,length:57,aim:'all'});
    };
    el('neighbours').onchange=render;
    el('resolution').onchange=()=>{resolution=Number(el('resolution').value);render()};
    el('row').oninput=()=>select(Number(el('row').value));
    el('prev').onclick=()=>select(state.selected-1);
    el('next').onclick=()=>select(state.selected+1);
    el('cancel').onclick=()=>{
      epoch++;el('cancel').hidden=true;el('find').disabled=false;
      el('status').textContent='Search cancelled.';
    };
  }
  function open({source,aim,mark,start,length}){
    if(source?.alignment==='meeting')return;
    if(!dialog)build();
    state={source,aim:source?aim:'all',mark,start,length};
    const marks=source?Bottle.marks(aim):AntSky.directions;
    el('origin').textContent=source?'Freehand · '+(source.alignment==='oldest'?'earlier drawing':'fixed alignment')+' · '+(aim==='all'?'360°':aim):'Original · 360°';
    el('mark').max=marks-1;
    el('mark').value=mark;
    el('start').value=start;
    el('length').value=length;
    if(!dialog.open)dialog.showModal();
    reload();
    dialog.scrollTop=0;
  }
  function reload(){
    epoch++;
    state.rows=windowOf(state.source,state.aim,state.mark,state.start,state.length);
    state.selected=0;
    state.match=null;renderMatch();
    el('row').max=state.length-1;
    el('find').disabled=false;el('cancel').hidden=true;
    el('status').textContent='';
    el('results').replaceChildren();
    render();
  }
  function select(index){
    const next=Math.max(0,Math.min(state.length-1,index));
    if(next===state.selected)return;
    state.selected=next;
    renderSelection();
  }
  let width=640,plot=607;
  const height=116,pad=25;
  const x=i=>pad+plot*(i+.5)/state.length;
  function chart(container,label){
    const image=svg('svg',{preserveAspectRatio:'none',viewBox:`0 0 ${width} ${height}`,role:'img','aria-label':label});
    image.append(svg('rect',{class:'fil-selected',x:pad+plot*state.selected/state.length,y:7,width:plot/state.length,height:height-26,fill:'#ffffff19'}));
    container.replaceChildren(image);
    function pick(e){
      const box=container.querySelector('svg').getBoundingClientRect();
      const px=(e.clientX-box.left)/box.width*width;
      select(Math.floor((px-pad)*state.length/plot));
    }
    // Capture drag on the stable container. Selection only moves the ruler.
    container.onpointerdown=e=>{container.setPointerCapture(e.pointerId);pick(e)};
    container.onpointermove=e=>{if(container.hasPointerCapture(e.pointerId))pick(e)};
    return image;
  }
  function tick(image,value,py){
    image.append(svg('line',{x1:pad,y1:py,x2:width-8,y2:py,stroke:'#383838'}));
    const label=svg('text',{x:pad-5,y:py+3,'text-anchor':'end',fill:'#ccc'});
    label.textContent=value;image.append(label);
  }
  function ends(image){
    for(const [i,anchor] of [[0,'start'],[state.length-1,'end']]){
      if(i===0&&state.length===1&&anchor==='end')continue;
      const label=svg('text',{x:state.length===1?pad: x(i),y:height-4,'text-anchor':anchor,fill:'#ccc'});
      label.textContent=state.rows[i].k;image.append(label);
    }
  }
  function render(){
    const rows=state.rows,match=state.match?.rows;
    width=Math.max(260,Math.floor(el('counts').clientWidth));plot=width-pad-12;
    const adjacent=el('neighbours').checked;
    const counts=chart(el('counts'),'Counts at mark '+state.mark+' by reading. Select a reading with the slider below.');
    const all=match?[...rows,...match]:rows;
    const max=Math.max(1,...all.map(r=>adjacent?Math.max(r.count,r.before,r.after):r.count));
    const y=v=>height-21-v/max*(height-30);
    tick(counts,0,y(0));tick(counts,max,y(max));
    const bar=plot/state.length;
    for(let i=0;i<rows.length;i++){
      const r=rows[i];
      counts.append(svg('rect',{x:x(i)-bar*.36,y:y(r.count),width:bar*.72,height:y(0)-y(r.count),fill:'#eee'}));
      if(adjacent)for(const [value,color] of [[r.before,'#8db6d4'],[r.after,'#a8ba8c']])
        if(value!==null)counts.append(svg('circle',{cx:x(i),cy:y(value),r:2,fill:color}));
      if(adjacent&&match)for(const [value,color] of [[match[i].before,'#8db6d4'],[match[i].after,'#a8ba8c']])
        if(value!==null)counts.append(svg('circle',{cx:x(i),cy:y(value),r:3.5,fill:'none',stroke:color}));
      if(match)counts.append(svg('circle',{cx:x(i),cy:y(match[i].count),r:3,fill:'none',stroke:'#f1ba7b','stroke-width':1.4}));
    }
    ends(counts);
    el('legend').textContent=[match&&'White selected sky · ○ match',adjacent&&'Blue / green adjacent marks'].filter(Boolean).join(' · ');
    renderBearing(rows,match);
    renderSelection();
    const sum=rows.reduce((s,r)=>s+r.count,0);
    let run=0,best=0;
    for(const row of rows){run=row.count?run+1:0;best=Math.max(best,run)}
    const reportRows=rows.flatMap(r=>r.reports);
    const rays=new Set(reportRows.map(p=>p.ray?.join(',')));
    const ids=new Set(reportRows.map(p=>p.id));

    let summary=sum+' '+(sum===1?'arrival':'arrivals')+' in '+rows.length+(rows.length===1?' reading. ':' readings. Longest occupied run '+best+'. ');
    if(!state.source&&sum){
      summary+=rays.size+' exact '+(rays.size===1?'direction':'directions')+', '+ids.size+(ids.size===1?' messenger':' different messengers')+'. ';
      if(rays.size===1&&ids.size>1)summary+='The same direction can be delivered by changing messengers. ';
    }else if(state.source&&sum){
      const first=state.source.frame(rows[0].k).calls,last=state.source.frame(rows.at(-1).k).calls;
      summary+='The bearing belongs to the lifted lamp image at that reading. '+
        (first===last&&ids.size===1?'One lifted image supplies the occupied readings. ':
          'Image indices are only comparable within a call. ');
    }
    summary+='The ant gets counts. We also kept the bearings and the identities of the messengers or images.';
    el('summary').textContent=summary;
  }
  function renderBearing(rows,match){
    const bearing=chart(el('bearing'),resolution?
      'Counts inside each detector division, by reading.':'Measured positions within the selected mark by reading.');
    const by=offset=>height-21-offset*(height-30);
    const legend=el('split-legend'),jump=el('difference');
    jump.hidden=true;
    if(!resolution){
      tick(bearing,0,by(0));tick(bearing,'½',by(.5));tick(bearing,1,by(1));
      rows.forEach((r,i)=>r.reports.forEach(p=>{
        bearing.append(svg('circle',{cx:x(i),cy:by(p.offset),r:2.15,fill:'#eee'}));
      }));
      if(match)match.forEach((r,i)=>r.reports.forEach(p=>{
        bearing.append(svg('circle',{cx:x(i),cy:by(p.offset),r:3,stroke:'#f1ba7b',fill:'none','stroke-width':1.4}));
      }));
      legend.textContent=(match?'○ match · ':'')+'0 left edge · 1 right edge';
    }else{
      const test=match?compareBins(rows,match,resolution):null;
      const cells=test?test.a:rows.map(row=>bins(row.reports,resolution));
      const other=test?.b;
      const max=Math.max(1,...cells.flat(),...(other?other.flat():[]));
      const lane=(height-30)/resolution;
      const step=plot/state.length;
      const labels=resolution===2?['L','R']:['1','2','3','4'];
      for(let j=0;j<resolution;j++){
        const base=by(j/resolution);
        bearing.append(svg('line',{x1:pad,y1:base,x2:width-8,y2:base,stroke:'#383838'}));
        const label=svg('text',{x:pad-5,y:base-lane/2+3,'text-anchor':'end',fill:'#ccc'});
        label.textContent=labels[j];bearing.append(label);
        for(let i=0;i<rows.length;i++){
          const a=cells[i][j],b=other?.[i][j];
          const overlap=other!==undefined;
          const scale=(lane-6)/max;
          if(a)bearing.append(svg('rect',{x:x(i)-step*.4,y:base-a*scale,width:step*.8,height:a*scale,fill:'#eee'}));
          if(overlap&&b)bearing.append(svg('rect',{x:x(i)-step*.43,y:base-b*scale,width:step*.86,height:b*scale,
            fill:a?'none':'#f1ba7b',stroke:'#f1ba7b','stroke-width':1}));
          if(overlap&&a!==b)bearing.append(svg('rect',{x:x(i)-step*.42,y:base-2,width:step*.84,height:2,fill:'#e88674'}));
        }
      }
      legend.textContent=resolution===2?'L left · R right':'1 leftmost · 4 rightmost';
      legend.textContent+=' · bar scale '+max;
      if(test){
        legend.textContent+=' · white selected · amber match · '+test.disagree+' / '+rows.length+' readings differ';
        if(test.first>=0){
          jump.hidden=false;
          jump.textContent='First difference '+rows[test.first].k;
          jump.onclick=()=>select(test.first);
        }
      }
    }
    ends(bearing);
  }
  function renderSelection(){
    const rows=state.rows,match=state.match?.rows;
    for(const mark of dialog.querySelectorAll('.fil-selected'))
      mark.setAttribute('x',pad+plot*state.selected/state.length);
    el('row').value=state.selected;
    el('prev').disabled=state.selected===0;
    el('next').disabled=state.selected===state.length-1;
    const r=rows[state.selected];
    el('reading').textContent='Reading '+r.k+(match?' · match '+match[state.selected].k:'');
    const readout=el('bin-reading');readout.hidden=!resolution;
    if(resolution){
      const a=bins(r.reports,resolution),b=match?bins(match[state.selected].reports,resolution):null;
      readout.replaceChildren(node('span','Reading '+r.k+' · '+a.join(' | ')));
      if(b){
        const differs=a.some((n,j)=>n!==b[j]);
        readout.append(node('span','Match '+match[state.selected].k+' · '+b.join(' | '),'fil-bin-match'),
          node('strong',differs?'Different':'Same',differs?'fil-bin-diff':''));
      }
    }
    const reveal=el('reveal');
    reveal.replaceChildren(reportBlock(r,state.source,'Selected sky'));
    if(match)reveal.append(reportBlock(match[state.selected],state.match.source,'Freehand match'));
  }
  function reportBlock(row,source,label){
    const block=node('div',undefined,'fil-report');
    block.append(node('p',label+' · '+row.count+' '+(row.count===1?'report':'reports')+' · left '+row.left+' | right '+row.right));
    if(el('neighbours').checked)block.append(node('p','Adjacent counts · '+(row.before??'outside view')+' | '+(row.after??'outside view')));
    if(!row.count)return block;
    if(source){
      const frame=source.frame(row.k);
      block.append(node('p','Call '+frame.calls+'. Lift indices are local to this frame. A call may reuse them.'));
    }
    const table=node('table');
    const header=node('tr');
    for(const name of source?['Image','Slip','Lift (x, y)','Offset']:['Messenger (stride)','Road place','Reduced ray','Exact offset'])header.append(node('th',name));
    table.append(header);
    for(const p of row.reports){
      const tr=node('tr');
      let cells;
      if(source){
        const frame=source.frame(row.k),n=frame.slips.length;
        const slip=frame.slips[(p.id-1)%n];
        const position=frame.positions[p.id-1].map(v=>v.toFixed(3));
        cells=['#'+p.id,slip.map(String).join(', '),'#'+Math.floor((p.id-1)/n)+' ('+position.join(', ')+')',p.offset.toFixed(6)];
      }else{
        const numerator=(128*p.side+p.r)%(2*p.r),denominator=2*p.r;
        const gcd=(a,b)=>b?gcd(b,a%b):a;
        const g=gcd(numerator,denominator);
        cells=[p.id,p.roadPlace,'('+p.ray.join(',')+')',numerator/g+'/'+denominator/g];
      }
      for(const value of cells)tr.append(node('td',String(value)));
      table.append(tr);
    }
    block.append(table);return block;
  }
  function renderMatch(){
    const active=el('active');active.replaceChildren();active.hidden=!state.match;
    if(!state.match)return;
    const match=state.match,test=heldOut(state.rows,match.rows);
    const disagree=state.rows.filter((r,i)=>r.left!==match.rows[i].left||r.right!==match.rows[i].right).length;
    active.append(node('strong','Comparing · '+match.build));
    active.append(node('p','First reading '+match.start+' · count error '+match.score+' · split differs on '+disagree+' / '+state.length+' readings · adjacent count error '+test.neighbours));
    const links=node('div',undefined,'fil-options');
    const paper=node('a','Edit paper');paper.href=SkyLink.paper(location.href,match.hash);
    const sky=node('a','Open matching sky');sky.href=matchLink(match);
    const more=node('button','See top six');more.type='button';more.onclick=()=>el('results').scrollIntoView({block:'start'});
    links.append(paper,sky,more);active.append(links);
  }
  async function search(){
    const token=++epoch,library=papers(),results=[];
    el('find').disabled=true;el('cancel').hidden=false;
    el('results').replaceChildren();
    state.match=null;renderMatch();render();
    const target=state.rows.map(r=>r.count);
    for(let i=0;i<library.length;i++){
      if(token!==epoch||!dialog.open)return;
      results.push(candidate(library[i],state.aim,state.mark,target));
      if(i%2===1||i===library.length-1){
        el('status').textContent='Searched '+(i+1)+' / '+library.length;
        await new Promise(resolve=>setTimeout(resolve,0));
      }
    }
    if(token!==epoch||!dialog.open)return;
    results.sort((a,b)=>a.score-b.score);
    el('find').disabled=false;el('cancel').hidden=true;
    el('status').textContent='Searched '+library.length+' papers.';
    for(const match of results.slice(0,6)){
      match.rows=windowOf(match.source,state.aim,state.mark,match.start,state.length);
      const test=heldOut(state.rows,match.rows);
      const card=node('article');
      card.append(node('h4',match.score===0?'Exact counts':'Near · error '+match.score));
      card.append(node('p',match.build+' First reading '+match.start+'.'));
      const disagree=state.rows.filter((r,i)=>r.left!==match.rows[i].left||r.right!==match.rows[i].right).length;
      card.append(node('p','Count error '+match.score+' · split differs on '+disagree+' readings · adjacent count error '+test.neighbours));
      const actions=node('div',undefined,'fil-options');
      const compare=node('button','Compare');compare.type='button';compare.onclick=()=>{
        state.match=match;renderMatch();render();el('active').scrollIntoView({block:'start'});
      };
      const paper=node('a','Edit paper');paper.href=SkyLink.paper(location.href,match.hash);
      const sky=node('a','Open matching sky');sky.href=matchLink(match);
      actions.append(compare,paper,sky);card.append(actions);el('results').append(card);
    }
    if(results.length){
      state.match=results[0];renderMatch();render();
    }
  }
  return {open};
})();
