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
  const context=await browser.newContext({viewport:{width:1280,height:800}});
  const p=await context.newPage();
  p.setDefaultTimeout(5000);
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  await p.addInitScript(()=>{
    Object.defineProperty(navigator,'clipboard',{value:{writeText:async text=>window.copied=text}});
    // Two real deals with the same first word. Only the dealer draws lots.
    const lots=[.51,.1,.7,.9];
    window.earRandomCalls=0;
    Math.random=()=>{window.earRandomCalls++;return lots.shift()??.2};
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
  // The link names the listening service, never the covered hand.
  const draws=()=>p.evaluate(()=>window.earRandomCalls);
  const closed=()=>p.waitForSelector('#ear[open]',{state:'hidden'});
  const open=()=>p.waitForSelector('#ear[open]');
  async function fresh(page){
    assert.equal(await page.textContent('#ear-words'),'—');
    assert.equal(await page.isVisible('#ear-help'),false);
    assert.equal(await page.isDisabled('#ear-reveal'),true);
    assert.equal(await page.locator('#ear-revealed').count(),0);
  }
  async function prefix(page,word='14'){
    assert.equal(await page.textContent('#ear-words'),word);
    assert.equal(await page.isDisabled('#ear-hear'),false);
    assert.equal(await page.isDisabled('#ear-reveal'),true);
    assert.equal(await page.locator('#ear-revealed').count(),0);
  }
  async function help(){
    if(!await p.isVisible('#ear-verdict'))await p.click('#ear-help summary');
    assert.match(await text('#ear-verdict'),/Both orders/);
    return [await text('#ear-verdict'),await text('#ear-why')];
  }
  async function resume(){
    await p.click('#ear-close');
    await closed();
    await p.click('#blind');
    await open();
  }
  async function finish(second,said,paid){
    const address=p.url();
    await p.click('#ear-hear');
    assert.equal(await text('#ear-words'),'14 · '+second);
    assert.equal(await p.isDisabled('#ear-hear'),true);
    assert.equal(await p.isDisabled('#ear-reveal'),false);
    if(!await p.isVisible('#ear-verdict'))await p.click('#ear-help summary');
    assert.match(await text('#ear-verdict'),new RegExp('said '+said));
    assert.equal(await p.locator('#ear-revealed').count(),0);
    assert.equal(p.url(),address,'local words must not change the address');
    assert.equal(await draws(),paid,'hearing the second word must not deal again');
    await resume();
    assert.equal(await text('#ear-words'),'14 · '+second);
    assert.equal(await p.locator('#ear-revealed').count(),0);
    assert.equal(await p.evaluate(()=>document.activeElement.id),'ear-reveal');
    await p.click('#ear-reveal');
    assert.match(await text('#ear-revealed'),new RegExp('said '+said));
    assert.equal(p.url(),address,'reveal must not serialize the hand');
    await resume();
    assert.equal(await p.locator('#ear-revealed').count(),1);
    assert.match(await text('#ear-revealed'),new RegExp('said '+said));
    assert.equal(await p.evaluate(()=>document.activeElement.id),'ear-repeat');
    assert.equal(await draws(),paid);
  }

  await p.goto(base+'#listen');
  await open();
  const shared=p.url();
  assert.equal(shared,base+'#listen');
  const firstPaid=await draws();
  assert.ok(firstPaid>0,'the initial covered hand must have been selected');
  await fresh(p);
  await p.click('#ear-hear');
  await prefix(p);
  assert.equal(await draws(),firstPaid,'hearing a word must consume no random draw');
  assert.equal(p.url(),shared);
  const firstHelp=await help();
  // Interrupt the first deal with the Close button, actually change the
  // desk, and return to the listener by the ordinary button.
  await p.click('#ear-close');
  await closed();
  await p.waitForURL(base+'#join');
  await p.click('#action .primary');
  await p.waitForSelector('#action a[href="#join"]');
  await pair('30','29');
  const deskAfterClose=p.url();
  await p.click('#copy');
  assert.equal(await p.evaluate(()=>window.copied),deskAfterClose,'copied desk link contains only the public paper address');
  await p.click('#blind');
  await open();
  await prefix(p).catch(error=>{throw new Error('Close and desk change lost the first word. '+error.message)});
  assert.equal(await draws(),firstPaid,'Close/reopen must keep the same hand');
  assert.ok([deskAfterClose,shared].includes(p.url()),'reopen may only name the public desk or listening service');
  await pair('30','29');
  assert.deepEqual(await help(),firstHelp);
  assert.match(await p.locator('#ear').innerText(),/reload/i,'tell the listener what reload does');
  await finish(23,'nine',firstPaid);

  // A deliberate fresh deal must discard the revealed answer and draw
  // again. The scripted rival has the same first word and a different
  // second one, so retaining or replacing the wrong hand is observable.
  await p.click('#ear-repeat');
  const secondPaid=await draws();
  assert.ok(secondPaid>firstPaid,'Fresh deal must actually select new material');
  await fresh(p);
  await p.click('#ear-hear');
  await prefix(p);
  assert.equal(await draws(),secondPaid);
  assert.deepEqual(await help(),firstHelp);

  // Escape is a different interruption path. Change to another paper
  // on the desk before reopening and ask for the same next word.
  await p.keyboard.press('Escape');
  await closed();
  await next('rival',['30','30']);
  const deskAfterEscape=p.url();
  await p.click('#blind');
  await open();
  await prefix(p).catch(error=>{throw new Error('Escape and desk change lost the first word. '+error.message)});
  assert.equal(await draws(),secondPaid,'Escape/reopen must not select a third deal');
  assert.ok([deskAfterEscape,shared].includes(p.url()),'reopen may only name the public desk or listening service');
  await pair('30','30');
  assert.deepEqual(await help(),firstHelp);
  await finish(22,'seven',secondPaid);

  // Open the original public listening address in another page of the
  // SAME browser context, so shared storage would also be exercised.
  // This page's dealer selects a distinct first word.
  const q=await context.newPage();
  q.on('pageerror',error=>errors.push(error.message));
  await q.addInitScript(()=>{
    const lots=[.1,.9];
    window.earRandomCalls=0;
    Math.random=()=>{window.earRandomCalls++;return lots.shift()??.2};
  });
  await q.goto(shared);
  await q.waitForSelector('#ear[open]');
  await fresh(q);
  assert.equal(q.url(),base+'#listen');
  const newPaid=await q.evaluate(()=>window.earRandomCalls);
  assert.ok(newPaid>0,'fresh page must deal independently');
  await q.click('#ear-hear');
  await prefix(q,'15');
  assert.equal(q.url(),shared);
  assert.equal(await q.evaluate(()=>window.earRandomCalls),newPaid);
  assert.equal(await text('#ear-words'),'14 · 22','another page must not replace the original hand');
  // Reload ends the lifetime of that half-heard page. It must not resume
  // its one received word through an address or shared persistence.
  await q.reload();
  await q.waitForSelector('#ear[open]');
  await fresh(q);
  assert.equal(q.url(),shared);
  assert.ok(await q.evaluate(()=>window.earRandomCalls)>0,'reload must select a fresh covered preparation');
  await q.click('#ear-hear');
  await prefix(q,'15');
  await q.click('#ear-hear');
  assert.equal(await q.textContent('#ear-words'),'15 · 23');
  assert.equal(await q.locator('#ear-revealed').count(),0);
  await q.close();

  await p.click('#ear-close');
  await closed();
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
  console.log('Nine '+(live?'published':'offline')+' paper passed. Both receipts, interrupted blind deals, fresh-page sharing, undo and five screen widths.');
}

(async()=>{
  const browser=await chromium.launch();
  try{await run(browser)}finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1});
