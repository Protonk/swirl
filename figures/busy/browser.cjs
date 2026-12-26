// Check the portable edition, or the published page with --live.
// --shots=/path optionally saves the initial desktop and mobile pages.
'use strict';
const assert=require('node:assert/strict');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const {readFileSync}=require('node:fs');
const {chromium}=require('playwright');
const live=process.argv.includes('--live'),file=resolve(__dirname,'../../site/busy/index.html');
const base=live?'https://protonk.github.io/swirl/busy/':pathToFileURL(file).href;
const shots=process.argv.find(arg=>arg.startsWith('--shots='))?.slice(8);

async function run(browser){
  const ctx=await browser.newContext({viewport:{width:1280,height:850}});
  await ctx.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{
    writeText:async text=>window.copied=text
  }}));
  const errors=[];
  ctx.on('page',p=>p.on('pageerror',error=>errors.push(error.message)));
  const p=await ctx.newPage();
  const response=await p.goto(base);
  if(live)assert.ok((await response.body()).equals(readFileSync(file)),'published portable page differs');
  const joined=async id=>p.locator(id).getAttribute('data-pair');
  const words=async id=>p.textContent(id);
  assert.equal(await joined('#join-now'),'8,8');
  assert.equal(await joined('#join-later'),'13,8');
  assert.equal(await words('#your-words'),'No words yet');
  assert.equal(await p.isDisabled('#undo'),true);
  if(shots)await p.screenshot({path:resolve(shots,'busy-opening.png'),fullPage:true});

  // A reader can make the opening one slip at a time or together.
  await p.click('#move-you');
  assert.equal(await joined('#join-now'),'13,8');
  assert.equal(await words('#your-words'),'Said 8');
  assert.match(await p.textContent('#your-paper'),/3 \+ 5 = 8/);
  await p.click('#move-me');
  assert.equal(await joined('#join-now'),'13,13');
  assert.equal(await joined('#join-later'),'13,21');
  assert.equal(await p.locator('#join-now').getAttribute('data-still'),'true');
  assert.match(await p.textContent('#join-later'),/13 \+ 21 = 34/);
  await p.click('#undo');
  assert.equal(await joined('#join-now'),'13,8');
  await p.click('#redo');
  assert.equal(await joined('#join-now'),'13,13');
  await p.click('[data-wait=me]');
  assert.equal(await joined('#join-later'),'21,13');
  await p.click('#flip');
  assert.equal(await joined('#join-now'),'16,10');
  assert.equal(await words('#my-words'),'Said 8');
  assert.equal(await joined('#join-later'),'16,18');
  const saved=p.url();
  await p.click('#copy');
  assert.equal(await p.evaluate(()=>window.copied),'https://protonk.github.io/swirl/busy/'+new URL(saved).search+new URL(saved).hash);
  await p.reload();
  assert.equal(await joined('#join-now'),'16,10');
  assert.equal(await joined('#join-later'),'16,18');
  await p.click('#undo');
  assert.equal(await joined('#join-now'),'13,13');
  await p.click('#redo');
  assert.equal(await joined('#join-now'),'16,10');
  await p.click('#rewind');
  assert.equal(await joined('#join-now'),'8,8');
  await p.click('#example');
  assert.equal(await joined('#join-now'),'13,13');
  for(const [width,height] of [[320,568],[390,844],[768,1024],[1280,800],[844,390]]){
    await p.setViewportSize({width,height});
    await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
    assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
    assert.ok(await p.locator('button:not(:disabled)').evaluateAll(buttons=>buttons.every(b=>{
      const box=b.getBoundingClientRect();
      return box.x>=0&&box.right<=innerWidth&&box.height>=42;
    })),'clipped control at '+width);
    if(shots&&width===320)await p.screenshot({path:resolve(shots,'busy-phone.png'),fullPage:true});
    if(shots&&width===1280)await p.screenshot({path:resolve(shots,'busy-example.png'),fullPage:true});
  }
  const pointing=await p.locator('.bridge a').getAttribute('href');
  assert.equal(pointing,'../pointing/index.html#letter');
  await p.goto(base+'#busy=yyyy&at=5');
  assert.equal(await joined('#join-now'),'8,8');
  assert.equal(await p.isDisabled('#undo'),true);
  for(const [actions,expected] of [['y','13,8'],['ym','13,13'],['ymy','13,21'],['ymf','16,10']]){
    await p.goto(base+'#busy='+actions+'&at='+actions.length);
    await p.locator('#join-now[data-pair="'+expected+'"]').waitFor();
  }
  await p.click('.bridge a');
  assert.equal(await words('#age'),'Step 4');
  assert.equal(await p.inputValue('#mark'),'170');
  assert.equal(await words('#letter-guess'),'One side');
  assert.equal(await words('#count-guess'),'Dark');
  await p.click('#test-rules');
  assert.equal(await words('#age'),'Step 5');
  assert.match(await words('#message-detail'),/Only the letter rule held/);
  assert.deepEqual(errors,[]);
  await ctx.close();
  console.log('Busy opening, both moves, wait choice, turn, undo/redo, saved address and five viewports passed.');
}
(async()=>{
  const browser=await chromium.launch();
  try{await run(browser)}finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
