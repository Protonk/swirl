// Optional Playwright check. Serve the actual Pages artefacts in the browser,
// without a server. An optional directory receives snapshots for inspection.
'use strict';
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const root=resolve(__dirname,'../../..'),packed=resolve(__dirname,'../offline/one-ant.html');
const site='https://protonk.github.io/swirl/',sky=site+'sky/',paper=site+'freehand/';
const glider='#1/13.500/5.3.400,3.5.600/6,1';
const guest='#1/13.500.13.8//6,1';

async function run(browser){
  const ctx=await browser.newContext({reducedMotion:'reduce',viewport:{width:1280,height:800}});
  await ctx.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{
    writeText:async text=>window.copied=text,readText:async()=>window.copied
  }}));
  const errors=[];
  ctx.on('page',p=>p.on('pageerror',e=>{errors.push(e.message);console.error(e)}));
  await ctx.route(site+'**',async route=>{
    const path=new URL(route.request().url()).pathname.slice('/swirl/'.length);
    if(path==='sky/')return route.fulfill({path:packed});
    if(!path.startsWith('freehand/')&&path!=='glider/flight.js'&&path!=='mark.svg')
      throw new Error('Unexpected request '+path);
    return route.fulfill({path:resolve(root,'site',path.endsWith('/')?path+'index.html':path)});
  });
  const p=await ctx.newPage();
  p.setDefaultTimeout(5000);
  const shot=async name=>{
    if(process.argv[2])await p.screenshot({path:resolve(process.argv[2],name+'.png')});
  };
  const film=()=>p.evaluate(()=>document.querySelector('canvas').toDataURL());
  async function visit(link,hash){
    await p.goto(link);
    await p.locator('#machine').waitFor();
    assert.equal(await p.locator('#source').getAttribute('href'),paper+hash);
  }
  await visit(sky+'?'+paper+glider,glider);
  await shot('klein');
  const light=await film();
  assert.ok(light.length>20000);
  for(let i=0;i<4;i++)await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 4 · 13');
  assert.notEqual(await film()===light,true);
  await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 5 · 13');
  await p.click('#share');
  assert.equal(await p.evaluate(()=>navigator.clipboard.readText()),sky+'?freehand='+glider);
  await visit(sky+'?freehand='+encodeURIComponent(paper+glider),glider);
  assert.ok(await film()===light);
  await visit(sky+'?freehand='+glider,glider);
  await p.click('.note');
  await p.locator('#paper[open]').waitFor();
  await p.keyboard.press('Escape');
  assert.equal(new URL(p.url()).hash,glider);
  await p.keyboard.press('c');await p.keyboard.press('c');
  await p.keyboard.press('d');await p.keyboard.press('p');await p.keyboard.press('l');
  await p.keyboard.press('l');
  await p.click('canvas');await p.keyboard.down('Space');
  await p.keyboard.press('ArrowRight');await p.keyboard.up('Space');
  await p.click('#toggle');await p.click('#import');
  await p.fill('#address',paper+guest);
  await p.click('#paper .action');
  await p.waitForURL(sky+'?freehand='+guest);
  await p.waitForFunction(()=>document.querySelector('#call').textContent.includes('At rest'));
  assert.ok(await film()!==light);
  await p.setViewportSize({width:390,height:844});
  await p.waitForTimeout(180);await shot('guest');
  await p.click('#pause');await p.click('#pause');
  await p.click('#source');await p.locator('#tables').waitFor();
  assert.equal(p.url(),paper+guest);await shot('freehand');
  const opened=ctx.waitForEvent('page');await p.click('#sky');
  const q=await opened;
  await q.waitForLoadState('load');
  assert.equal(q.url(),sky+'?freehand='+guest);
  assert.ok(await q.locator('#machine').isVisible());
  await q.close();
  for(const hash of ['#1///6,1','#1/13.500.13.2//6,1','#bad']){
    await p.goto(sky+'?freehand='+hash);
    await p.waitForFunction(()=>document.querySelector('#paper').open&&document.querySelector('.message').textContent);
    await p.goto('about:blank');
  }
  await visit(sky+'?freehand=#1/13.500/5.3.400,5.3.600/6,1','#1/13.500/5.3.400,5.3.600/6,1');
  for(let i=0;i<5;i++)await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 5 · 68');
  await p.goto(sky);
  assert.ok(await p.locator('#machine').isHidden());
  await p.click('.note');await p.waitForFunction(()=>document.getElementById('sky').inert);
  await p.keyboard.press('Escape');await p.locator('#apology').waitFor({state:'hidden'});
  await p.click('#toggle');await p.click('#import');await p.click('#example');
  await p.locator('#machine').waitFor();
  assert.equal(p.url(),sky+'?freehand='+glider);
  await p.goto(pathToFileURL(packed).href+'?freehand='+guest);
  await p.locator('#machine').waitFor();
  await p.click('#source');await p.locator('#tables').waitFor();
  assert.equal(p.url(),pathToFileURL(resolve(root,'site/freehand/index.html')).href+guest);
  assert.deepEqual(errors,[]);
  console.log('Freehand → sky → Freehand, pasted URLs, copy, errors, counts, original and file links passed.');
  await ctx.close();
}
(async()=>{
  const browser=await chromium.launch();
  try{await run(browser);}finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
