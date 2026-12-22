// Exercise the single file, or use --live to include the deployed Pages copies.
'use strict';
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const Wells=require('./echo.js');
const live=process.argv.includes('--live');
const root=resolve(__dirname,'../..');
const packed=resolve(root,'site/wells/index.html');
const edition=(name,file='site/'+name+'/index.html')=>live?'https://protonk.github.io/swirl/'+name+'/':
  pathToFileURL(resolve(root,file)).href;
const base=edition('wells'),paper=edition('freehand'),sky=edition('sky','figures/ant-sky/offline/one-ant.html');
const guest='#1/5.500.3.5//6,1';
const sizes=[[320,568],[375,812],[481,740],[768,1024],[844,390],[1280,800],[1320,900]];

async function resize(p,width,height){
  await p.setViewportSize({width,height});
  await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(()=>resolve()))));
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
}
async function links(ctx){
  const p=await ctx.newPage();
  await p.goto(paper+guest);
  for(const [width,height] of sizes){
    await resize(p,width,height);
    assert.ok(await p.locator('header button').evaluateAll(btns=>btns.every(b=>{
      const rect=b.getBoundingClientRect();
      return rect.left>=0&&rect.right<=innerWidth&&rect.width>=44;
    })),'paper header at '+width);
  }
  for(const from of ['paper','sky','original']){
    if(from!=='paper'){
      await p.goto(from==='sky'?sky+'?'+paper+guest:sky);
      await p.click('#toggle');
    }
    const opened=ctx.waitForEvent('page');
    await p.click('#wells');
    const tab=await opened;
    await tab.locator('#knock').waitFor();
    assert.equal(tab.url(),from==='original'?base:base+'?freehand='+guest);
    if(from!=='original'){
      await tab.click('#open-paper');
      assert.equal(await tab.locator('#paper-out').evaluate(a=>a.href),paper+guest);
    }
    await tab.close();
  }
  await p.close();
}

const travel='input[value=travel]',age='input[value=age]';
async function send(p){
  // Pause in the same turn as the knock. The next step must still be beat one.
  await p.evaluate(()=>{
    document.getElementById('knock').click();
    if(document.getElementById('run').textContent==='Pause')document.getElementById('run').click();
  });
  assert.equal(await p.textContent('#received'),'0');
  assert.equal(await p.textContent('#clock'),'Your clock · 0');
  assert.ok(await p.isDisabled('#knock'));
}
async function advance(p,n){
  await p.evaluate(n=>{
    const step=document.getElementById('step');
    for(let i=0;i<n;i++){
      if(step.disabled)throw Error('Stepping stopped early');
      step.click();
    }
  },n);
}
async function rows(p){
  return p.locator('#reply-list tbody tr').evaluateAll(rs=>rs.map(r=>Array.from(r.cells,c=>c.textContent)));
}
async function dial(p,mark){
  await p.fill('#port',String(mark));
  await p.press('#port','Tab');
  assert.equal(await p.inputValue('#port'),String(mark));
}

// Reproject the delivered envelopes into the measured canvas. Count
// collisions before inspecting the actual colour of every occupied pixel.
const eye=Wells.make();
function exposure(){
  eye.knock({receipts:true});
  for(let k=0;k<192;k++)eye.step();
  return eye.read().arrivals;
}
const first=exposure(),second=exposure();
async function pixels(p,metric,now=first,past=[]){
  const {ink,width,w,h,dpr}=await p.locator('#echo-scope').evaluate(canvas=>{
    const {width,height}=canvas,box=canvas.getBoundingClientRect();
    const rgba=canvas.getContext('2d').getImageData(0,0,width,height).data;
    const ink=[],palette=[0xf8d697,0xfff3ce,0x83b6e6,0xc5e4ff,0xffffff];
    for(let i=0;i<rgba.length;i+=4){
      const rgb=rgba[i]*65536+rgba[i+1]*256+rgba[i+2];
      if(palette.includes(rgb))ink.push([i/4,rgb]);
    }
    return {ink,width,w:box.width,h:box.height,dpr:devicePixelRatio};
  });
  const r=Math.min(w,h)/2-32,expected=new Map();
  function deposit(items,index){
    for(const a of items){
      const phi=-2*Math.PI*a.port/256;
      const R=metric==='age'?r*a.age/192:r*((a.age-a.work)/2)/48;
      const x=Math.round((w/2+R*Math.cos(phi))*dpr),y=Math.round((h/2+R*Math.sin(phi))*dpr);
      const key=y*width+x;
      if(!expected.has(key))expected.set(key,[0,0]);
      expected.get(key)[index]++;
    }
  }
  deposit(now,0);deposit(past,1);
  assert.ok(expected.size<now.length+past.length,'must include collisions');
  assert.equal(ink.length,expected.size,'lit pixels at '+w+' × '+h);
  for(const [index,rgb] of ink){
    assert.ok(expected.has(index),'unearned ink at '+index);
    const [n,m]=expected.get(index);
    assert.equal(rgb,n&&m?0xffffff:n>1?0xfff3ce:n?0xf8d697:m>1?0xc5e4ff:0x83b6e6);
  }
  if(w>800||dpr>1)console.log(width+' × '+Math.round(h*dpr),metric,now.length+past.length,'replies,',ink.length,'lit pixels');
}

async function echo(p){
  const response=await p.goto(base);
  if(live)assert.ok((await response.body()).equals(readFileSync(packed)),'deployed player differs');
  assert.equal(await p.inputValue('#port'),'192');
  assert.ok(await p.isDisabled(travel));
  await p.check('#receipts');
  await send(p);
  await advance(p,1);
  assert.equal(await p.textContent('#received'),'0');
  assert.ok(await p.isDisabled('#receipts'));
  // Let the real clock close the shutter. The second half can be stepped.
  await p.click('#run');
  await p.waitForFunction(()=>document.getElementById('run').textContent==='Continue');
  assert.equal(await p.textContent('#clock'),'Your clock · 96');
  assert.equal(await p.textContent('#received'),'6,728');
  assert.deepEqual((await rows(p))[0],['Now','90','36','27']);
  await advance(p,96);
  assert.equal(await p.textContent('#received'),'8,777');
  assert.deepEqual((await rows(p))[0],['Now','133','53','40']);
  await pixels(p,'age');
  await p.check(travel);
  await pixels(p,'travel');
  for(const [w,h] of sizes){
    await resize(p,w,h);
    await pixels(p,'travel');
    if(w>=1280){
      assert.ok(await p.locator('#reply-list').evaluate(el=>el.clientHeight>100));
      assert.ok(await p.locator('#knock').evaluate(el=>el.getBoundingClientRect().bottom<=innerHeight));
    }
  }
  await p.check(age);
  await send(p);
  assert.equal(await p.isChecked('#previous'),false);
  await advance(p,96);
  assert.equal(await p.textContent('#received'),'6,419');
  assert.deepEqual((await rows(p))[0],['Now','94','48','23']);
  await p.check('#previous');
  await pixels(p,'age',second.filter(a=>a.age<=96),first.filter(a=>a.age<=96));
  const prior=(await rows(p)).filter(r=>r[0]==='Earlier');
  assert.equal(prior.length,24);
  assert.deepEqual(prior[0],['Earlier','90','36','27']);
  await p.uncheck('#previous');
  await advance(p,96);
  assert.ok((await rows(p)).some(r=>r[1]==='102'&&r[2]==='52'&&r[3]==='25'));
  const box=await p.locator('#echo-scope').boundingBox();
  await p.mouse.click(box.x+box.width/2-120,box.y+box.height/2);
  assert.equal(await p.inputValue('#port'),'128');
  assert.deepEqual((await rows(p))[0],['Now','80','0','40']);
  await dial(p,192);
  await p.uncheck('#receipts');
  await send(p);
  await advance(p,192);
  assert.equal(await p.textContent('#received'),'8,714');
  assert.ok(await p.isDisabled(travel));
  assert.deepEqual((await rows(p))[0],['Now','191','—','—']);
  await p.click('#reset');
  assert.ok(await p.isHidden('#previous'));
  assert.equal(await p.textContent('#received'),'0');
}
async function walk(p){
  await p.click('#walk-tab');
  assert.ok(await p.isHidden('#echo'));
  const read=async()=>Number(await p.textContent('#walk-count'));
  const before=await read();
  await p.click('#hand-one');
  assert.equal(await read(),before);
  await p.click('#compare-walk');
  const [carry,one,two]=(await p.textContent('#walk-result')).match(/\d+/g).map(Number);
  assert.equal(before,one);
  assert.equal(carry,two);
  await p.click('#hand-two');
  await p.click('#carry');
  await p.click('#until-change');
  await p.waitForFunction(()=>document.getElementById('until-change').textContent==='Carry until change');
  assert.match(await p.textContent('#walk-result'),/changed/);
  for(const [w,h] of sizes)await resize(p,w,h);
  await p.click('#echo-tab');
}

async function papers(p){
  await p.goto(base+'?freehand='+encodeURIComponent(paper+guest));
  await p.click('#open-paper');
  assert.equal(await p.locator('#paper-out').evaluate(a=>a.href),paper+guest);
  await p.fill('#paper-link','#1///6,1');
  await p.click('#paper-form [type=submit]');
  assert.ok((await p.textContent('#paper-error')).length);
  await p.fill('#paper-link','https://example.invalid/freehand/'+guest);
  await p.uncheck('#feedback');
  await p.click('#paper-form [type=submit]');
  await p.locator('#paper-dialog').waitFor({state:'hidden'});
  assert.equal(new URL(p.url()).searchParams.get('feedback'),'off');
  await p.reload();
  assert.match(await p.textContent('#echo-status'),/Feedback off/);
  await p.check('#receipts');
  await dial(p,43);
  await send(p);
  await advance(p,4);
  assert.deepEqual(await rows(p),[['Now','4','0','2']]);
  await dial(p,192);
  await advance(p,92);
  assert.equal(await p.textContent('#received'),'6,728');
  await advance(p,96);
  const first=await rows(p);
  await send(p);
  await advance(p,192);
  assert.deepEqual(await rows(p),first,'fixed tables repeat the receipt list');
  await p.click('#open-paper');
  const reversed=guest.replace('.3.5/','.5.3/');
  await p.fill('#paper-link',paper+reversed);
  await p.click('#paper-form [type=submit]');
  assert.equal(new URL(p.url()).hash,reversed);
  await dial(p,43);
  await send(p);
  await advance(p,4);
  assert.deepEqual(await rows(p),[['Now','4','2','1']]);
}

async function test(browser){
  const ctx=await browser.newContext({reducedMotion:'reduce',viewport:{width:1320,height:900}});
  ctx.setDefaultTimeout(12000);
  const errors=[];
  ctx.on('page',p=>p.on('pageerror',err=>errors.push(err.message)));
  ctx.on('request',request=>{if(new URL(request.url()).hostname==='example.invalid')errors.push('Fetched a pasted URL')});
  await links(ctx);
  const p=await ctx.newPage();
  await echo(p);
  // Choose a repeatable test contact, including a change a few steps later.
  await p.addInitScript(()=>Math.random=()=>29/2048);
  await p.reload();
  await walk(p);
  await papers(p);
  assert.deepEqual(errors,[]);
  await ctx.close();
  const phone=await browser.newPage({deviceScaleFactor:2,viewport:{width:390,height:844},hasTouch:true});
  await phone.goto(base);
  await phone.check('#receipts');
  await send(phone);
  await advance(phone,192);
  await pixels(phone,'age');
  await phone.check(travel);
  await pixels(phone,'travel');
  await phone.close();
  console.log('Timed echoes, receipts, pixels, appointments and both Freehand and Sky handoffs passed on '+base);
}

chromium.launch().then(async browser=>{
  try{await test(browser)}finally{await browser.close()}
}).catch(err=>{console.error(err);process.exitCode=1});
