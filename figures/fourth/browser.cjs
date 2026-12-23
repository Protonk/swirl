'use strict';
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const live=process.argv.includes('--live');
const file=path.resolve(__dirname,'../../site/fourth/index.html');
const url=live?'https://protonk.github.io/swirl/fourth/':pathToFileURL(file).href;

async function run(browser) {
  const p=await browser.newPage({viewport:{width:1230,height:840}});
  const errors=[];
  p.on('pageerror',error=>errors.push(error.message));
  p.setDefaultTimeout(4500);
  const response=await p.goto(url,{timeout:24000});
  if(live) assert.ok((await response.body()).equals(fs.readFileSync(file)));
  const el=id=>p.locator('#'+id);
  const click=id=>el(id).click();
  const read=id=>el(id).textContent();
  const cards=()=>p.locator('.cards span').allTextContents();
  assert.deepEqual(await cards(),['Threes','Twos','Blank']);
  assert.equal(await read('face'),'Face up');
  await click('pass');
  assert.deepEqual(await cards(),['Threes','Twos','Blank']);
  assert.equal(await read('face'),'Face down');
  assert.equal(await read('accept'),'Spend it anyway');
  await click('accept');
  await click('listen');
  assert.ok(await el('detour').isHidden());
  await click('listen');
  assert.equal(await read('heard1'),'Twos');
  assert.equal(await read('heard2'),'Threes');
  assert.match(await read('why'),/Wrong this time/);
  assert.ok(await el('pass').isDisabled());
  await el('preset').selectOption('22');
  for(const id of ['pass','accept','listen','listen']) await click(id);
  assert.match(await read('why'),/Right this time/);
  await el('preset').selectOption('32');
  await p.setViewportSize({width:390,height:840});
  await click('start');
  assert.deepEqual(await cards(),['No card','No card','No card']);
  await click('step');
  assert.deepEqual(await cards(),['No card','No card','Blank']);
  assert.ok(await el('accept').isDisabled());
  for(let i=0;i<3;i++) await click('step');
  assert.deepEqual(await cards(),['Threes','Twos','Blank']);
  for(let i=0;i<12;i++) await click('step');
  assert.equal(await read('face'),'Face down');
  await click('pass');
  assert.equal(await read('face'),'Face up');
  for(const id of ['accept','detour','listen','listen']) await click(id);
  assert.match(await read('why'),/Right this time/);
  for(const width of [1280,930,760,710,480,390,320]) {
    await p.setViewportSize({width,height:790});
    assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
  }
  await el('preset').selectOption('20');
  await click('pass');
  assert.equal(await read('face'),'Face up');
  assert.deepEqual(await cards(),['Twos','Threes','Blank']);
  await click('accept');
  await click('listen');
  if(await read('heard2')==='Unheard') await click('listen');
  assert.match(await read('why'),/Right this time/);
  assert.match(await read('verdict'),/differed/);
  await click('reset');
  assert.ok(await el('before').isVisible());
  assert.deepEqual(errors,[]);
  await p.close();
}
(async()=>{
  const b=await chromium.launch({headless:true});
  try { await run(b); } finally { await b.close(); }
  console.log(live?'Published':'Offline','token, refusal, forcing both orientations and mobile replay passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
