'use strict';
const assert=require('node:assert/strict');
const {chromium}=require('playwright');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const live=process.argv.includes('--live');
const file=path.resolve(__dirname,'../../site/occasion/index.html');
const url=live?'https://protonk.github.io/swirl/occasion/':pathToFileURL(file).href;

async function game(browser,draws,width,agree) {
  const page=await browser.newPage({viewport:{width,height:825}});
  const faults=[];
  page.on('pageerror',e=>faults.push(e.message));
  page.setDefaultTimeout(4500);
  await page.addInitScript(values=>{Math.random=()=>values.shift()??0;},[...draws,.01,.55]);
  const response=await page.goto(url,{timeout:24000});
  if(live) assert.ok((await response.body()).equals(fs.readFileSync(file)));
  const $=id=>page.locator('#'+id);
  const click=id=>$(id).click();
  const text=id=>$(id).textContent();
  const hear=()=>page.locator('.caption').allTextContents();
  assert.deepEqual(await hear(),['Unheard','Unheard']);
  assert.ok(await $('listen').isDisabled());
  assert.ok(await $('road').isHidden());
  const first=width>700?'a':'b', second=first==='a'?'b':'a';
  await click('s'+first);
  assert.ok(await $('w'+first).isDisabled());
  await click('w'+second);
  assert.ok(await $('listen').isDisabled());
  assert.equal(await text('verdict'),'Nothing in hand.');
  await click('s'+second);
  assert.ok(await $('listen').isEnabled());
  await click('road');
  assert.deepEqual(await hear(),['Unheard','Unheard']);
  await click('listen');
  assert.ok(await $('road').isHidden());
  assert.equal(await text('verdict'),'One call in hand.');
  assert.equal((await hear())[1],'Unheard');
  for(const [key,result] of [['blank','265'],['shift','412  ·  625'],['skip','(102, 102)'],
                             ['interrupt','538  ·  2276'],['ok','326  ·  530']]) {
    await page.locator('[data-case="'+key+'"]').click();
    assert.equal(await text('receipt'),result);
  }
  assert.equal(await text('verdict'),'One call in hand.');
  await click('listen');
  const answer=agree?'They agreed.':'They differed.';
  assert.equal(await text('verdict'),answer);
  assert.equal((await page.locator('.shared').count())>0,agree);
  await click('listen');
  await click('listen');
  assert.equal(await text('verdict'),answer);
  await page.locator('summary').click();
  for(const w of [1300,925,750,700,390,320]) {
    await page.setViewportSize({width:w,height:790});
    assert.ok(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+w);
  }
  await click('fresh');
  assert.ok(await $('listen').isDisabled());
  assert.deepEqual(await hear(),['Unheard','Unheard']);
  await click('sa');
  await click('sb');
  await click('listen');
  assert.deepEqual(await hear(),['No mark','Unneeded']);
  assert.equal(await text('verdict'),'They differed.');
  assert.deepEqual(faults,[]);
  await page.close();
}
(async()=>{
  const browser=await chromium.launch({headless:true});
  try {
    await game(browser,[.05,.55],1220,false);
    await game(browser,[.6,.8],390,true);
    await game(browser,[.05,.45],780,true);
  } finally { await browser.close(); }
  console.log(live?'Published':'Offline','two orders, custody, repeated pairs, broken fittings and phone widths passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
