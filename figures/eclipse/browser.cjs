// Exercise the published file locally. Pass --live to check the public links too.
'use strict';
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {pathToFileURL}=require('node:url');
const {resolve}=require('node:path');
const {chromium}=require('playwright');
const eclipse=require('./eclipse.js');
const paper=require('../../site/freehand/field.js');
const site='https://protonk.github.io/swirl/';
const packed=resolve(__dirname,'../../site/eclipse/index.html');
const live=process.argv.includes('--live');
const base=live?site+'eclipse/':pathToFileURL(packed).href;
const frames=eclipse.journey();

async function test(browser){
  const ctx=await browser.newContext({reducedMotion:'reduce',viewport:{width:1350,height:850}});
  const errors=[];
  ctx.on('page',p=>p.on('pageerror',e=>errors.push(e.message)));
  await ctx.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,
    value:{writeText:async text=>window.copied=text}}));
  const p=await ctx.newPage();
  p.setDefaultTimeout(8000);
  const response=await p.goto(base);
  if(live)assert.ok((await response.body()).equals(readFileSync(packed)));
  const sky=()=>p.evaluate(()=>document.getElementById('horizon').toDataURL());
  const columns=()=>p.evaluate(()=>{
    const c=document.getElementById('horizon');
    const data=c.getContext('2d').getImageData(0,c.height-1,c.width,1).data;
    return new Uint32Array(data.buffer).filter(n=>n!==0xff000000).length;
  });
  const jump=n=>p.click('[aria-label="Jump to call '+n+'"]');
  assert.equal(await p.textContent('#play'),'Play');
  assert.equal(await columns(),7);
  await jump(42);
  assert.equal(await columns(),7);
  await jump(84);
  const before=await sky();
  assert.ok(await columns()>70);
  const hash=paper.pack(frames[84].field,eclipse.view(frames[84].field));
  assert.equal(await p.getAttribute('#paper','href'),site+'freehand/'+hash);
  assert.equal(await p.getAttribute('#sky','href'),site+'sky/?align=oldest&freehand='+hash);
  if(live){
    for(const [selector,ready] of [['#paper','button#sky'],['#sky','#machine']]){
      const opened=ctx.waitForEvent('page');
      await p.click(selector);
      const tab=await opened;
      await tab.waitForLoadState('load');
      await tab.locator(ready).waitFor({timeout:15000});
      assert.equal(new URL(tab.url()).hash,hash);
      await tab.close();
    }
  }
  await p.click('#next');
  assert.equal(await p.textContent('#rider'),'Table 24731');
  assert.ok(await sky()!==before);
  await p.click('#prev');
  assert.ok(await sky()===before);
  const box=await p.locator('#machine').boundingBox();
  await p.mouse.click(box.x+.53*box.width,box.y+.15*box.height);
  assert.notEqual(await p.textContent('#rider'),'Table 9367');
  await p.click('#forward');
  assert.equal(await p.textContent('#call'),'Call 85');
  await p.click('#back');
  await p.click('#about');
  await p.keyboard.press('Escape');
  await p.goto(base+'?call=86&seat=1&sample=50');
  const midway=await sky();
  await p.click('#copy');
  assert.equal(await p.evaluate(()=>window.copied),site+'eclipse/?call=86&seat=1&sample=50');
  await p.click('#play');
  await p.waitForTimeout(350);
  await p.click('#play');
  assert.ok(await sky()!==midway);
  await p.mouse.move(990,460);await p.mouse.down();
  assert.match(await p.textContent('#count'),/Call \d+ · \d+ sights? in this pixel/);
  await p.mouse.up();
  await jump(504);
  assert.equal(await p.isDisabled('#forward'),true);
  for(const [width,height] of [[390,844],[320,568],[844,390],[768,1024]]){
    await p.setViewportSize({width,height});
    await p.waitForTimeout(70);
    assert.ok(await p.evaluate(()=>document.body.scrollWidth<=innerWidth&&document.body.scrollHeight<=innerHeight));
    assert.ok(await columns()>0);
  }
  assert.deepEqual(errors,[]);
  console.log('Eclipse passed on '+base+' including both openings, boarding, copying mid-rise and four responsive layouts.');
  await ctx.close();
}
(async()=>{
  const browser=await chromium.launch();
  try{await test(browser)}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
