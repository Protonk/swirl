// Play the packed paper, or compare and play the published paper with --live.
'use strict';
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const live=process.argv.includes('--live');
const file=resolve(__dirname,'../../site/nine/index.html');
const base=live?'https://protonk.github.io/swirl/nine/':pathToFileURL(file).href;

async function run(browser){
  const p=await browser.newPage({viewport:{width:1280,height:800}});
  p.setDefaultTimeout(5000);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  await p.addInitScript(()=>{
    Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>window.copied=text}});
    // Two real deals with the same first word. Only the dealer draws lots.
    const lots=[.51,.1,.7,.9];
    Math.random=()=>lots.shift()??.2;
  });
  const response=await p.goto(base);
  if(live)assert.ok((await response.body()).equals(readFileSync(file)),'published paper differs');
  const text=id=>p.textContent(id);
  const pair=async(a,b)=>assert.deepEqual(await p.locator('#desks output').allTextContents(),[a,b]);
  const button=name=>p.getByRole('button',{name,exact:true}).click();
  const pick=async(...indices)=>{
    for(const i of indices)await p.locator('.pieces button').nth(i).click();
  };
  const next=async(hash,words)=>{
    await p.click('#next a');
    await p.waitForURL(base+'#'+hash);
    if(hash.startsWith('hand'))await p.waitForSelector('.pieces button');
    else await p.waitForSelector('#action a[aria-current][href="#'+hash+'"]');
    if(words)await pair(...words);
  };
  await pair('21','21');
  await p.click('#guide');
  await button('Back to the paper');
  await p.click('#gap summary');
  assert.ok(await p.isVisible('#gap a'));
  await p.click('#action .primary');
  await p.waitForSelector('#action a[href="#join"]');
  await pair('30','29');
  await next('rival',['30','30']);
  await next('rival/early',['30','30']);
  assert.deepEqual(await p.locator('.sheet').last().locator('.said').allTextContents(),['said 7','said 7']);
  await next('spare/same',['14','13']);
  await next('spare',['14','14']);
  await next('spare/twice',['14then23','14then22']);
  await next('spare/broken',['15then24','15then24']);
  await next('hand/s');
  await pick(3);
  await button('Move');
  assert.match(await text('#bench [role=status]'),/Equal entries/);
  await button('Hand over');
  await button('Make a fresh move');
  assert.equal(await text('#bench .heard'),'No word yet');
  assert.ok(p.url().endsWith('#hand/s.h3'));
  await button('Undo last action');
  await pick(1,3);
  await button('Join');
  await pick(2);
  await button('Move');
  await pick(2);
  await button('Hand over');
  await button('Make a fresh move');
  await button('Make a fresh move');
  assert.equal(await text('#bench .heard'),'14 · 23');
  await p.click('#copy');
  const url=await p.evaluate(()=>window.copied);
  assert.equal(url,base+'#hand/s.j13.m2.h2.l.l');
  await p.reload();
  assert.equal(await text('#bench .heard'),'14 · 23');
  await button('Fresh trio');
  for(const [indices,word] of [[[0,1],'30'],[[1,2],'29']]){
    await pick(...indices);
    await button('Join');
    await pick(1);
    await button('Move');
    await pick(0,1);
    await button('Join');
    await pick(0);
    await button('Hand over');
    await button('Make a fresh move');
    assert.equal(await text('#bench .heard'),word);
    await button('Fresh trio');
  }
  await p.goto(base+'#hand/j00');
  await button('Start fresh');
  assert.equal(await p.locator('.pieces button').count(),3);
  await p.goto(base+'#listen');
  for(const [second,said] of [[23,'nine'],[22,'seven']]){
    await p.waitForSelector('#ear[open]');
    assert.equal(await text('#ear-words'),'—');
    assert.equal(await p.isVisible('#ear-help'),false);
    assert.equal(await p.isDisabled('#ear-reveal'),true);
    await p.click('#ear-hear');
    assert.equal(await text('#ear-words'),'14');
    assert.equal(await p.isDisabled('#ear-reveal'),true);
    assert.equal(await p.isVisible('#ear-verdict'),false);
    await p.click('#ear-help summary');
    assert.match(await text('#ear-verdict'),/Both orders/);
    await p.click('#ear-hear');
    assert.equal(await text('#ear-words'),'14 · '+second);
    assert.equal(await p.isDisabled('#ear-hear'),true);
    assert.match(await text('#ear-verdict'),new RegExp('said '+said));
    assert.equal(await p.locator('#ear-revealed').count(),0);
    assert.equal(p.url(),base+'#listen');
    await p.click('#ear-reveal');
    assert.match(await text('#ear-revealed'),new RegExp('said '+said));
    if(second===23)await p.click('#ear-repeat');
  }
  await p.keyboard.press('Escape');
  await p.waitForURL(base+'#join');
  await p.click('#blind');
  await p.click('#ear-close');
  for(const width of [320,390,768,1024,1280]){
    await p.setViewportSize({width,height:750});
    for(const hash of ['join/move','rival/early','spare/twice','hand/s','listen']){
      await p.goto(base+'#'+hash);
      await p.evaluate(()=>new Promise(resolve=>requestAnimationFrame(()=>requestAnimationFrame(resolve))));
      const overflow=await p.evaluate(()=>[document.documentElement,...document.querySelectorAll(
        '.line,.sheet,.receipt,#bench,dialog[open]')].filter(n=>n.scrollWidth>n.clientWidth+1).map(n=>n.className||n.id||n.nodeName));
      assert.deepEqual(overflow,[],width+' #'+hash);
    }
  }
  assert.deepEqual(errors,[]);
  console.log('Nine '+(live?'published':'offline')+' paper passed. Both receipts, blind deals, undo, sharing and five screen widths.');
}

(async()=>{
  const browser=await chromium.launch();
  try{await run(browser)}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
