// Test the actual game, including the words Alice never gets to hear.
'use strict';
const assert = require('node:assert/strict');
const {chromium}=require('playwright');
const fs=require('node:fs');
const path=require('node:path');
const {pathToFileURL}=require('node:url');
const file=path.resolve(__dirname,'../../site/return-road/index.html');
const live=process.argv.includes('--live');
const url=live?'https://protonk.github.io/swirl/return-road/':pathToFileURL(file).href;
async function test(browser,draw) {
  const p=await browser.newPage({viewport:{width:1280,height:830}});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.setDefaultTimeout(4500);
  // Low draws produce the direct installation and ten places.
  await p.addInitScript(v=>{Math.random=()=>v;},draw);
  const response=await p.goto(url);
  if(live)assert.ok((await response.body()).equals(fs.readFileSync(file)));
  const click=id=>p.locator('#'+id).click();
  const read=id=>p.locator('#'+id).textContent();
  const words=()=>p.locator('#words b').allTextContents();
  const low=draw<.5;
  assert.deepEqual(await words(),['—','—','—']);
  await click('act');await click('help');await p.keyboard.press('Escape');
  await click('loose');assert.deepEqual(await words(),['—','—','—']);
  await click('matched');assert.deepEqual(await words(),['8','—','—']);
  await click('direct');assert.match(await read('observation'),/left/);
  for(let i=0;i<4;i++)await click('step');
  assert.match(await read('observation'),/right/);
  await click('rewind');
  await click('act');assert.deepEqual(await words(),['8','—','—']);
  await click('act');assert.deepEqual(await words(),['8','21','—']);
  await click('act');assert.deepEqual(await words(),['8','21',low?'34':'32']);
  await p.locator('[data-choice=both]').click();
  assert.match(await read('verdict'),/Look again/);
  await click('act');await click('auto');
  assert.match(await read('verdict'),/Either turn fits/);
  assert.deepEqual(await words(),['8','21','34']);
  await click('matched');await click('fresh');await click('auto');
  assert.match(await read('verdict'),low?/One turn/:/Four little/);
  await click('first');await click('second');
  assert.equal(await read('first-tape'),'8 · 21 · 34');
  assert.equal(await read('second-tape'),'8 · 21 · 32');
  assert.match(await read('postscript'),/rule out all six/);
  for(const w of [1440,980,770,640,390,320]) {
    await p.setViewportSize({width:w,height:790});
    assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+w);
  }
  await click('again');
  assert.ok(await p.locator('#second').isDisabled());
  await p.locator('header a[href="#hoop"]').click();
  for(let i=0;i<11;i++)await click('one-call');
  assert.equal(await read('ring-result'),'Alice waits.');
  await click('one-call');
  if(!low) {
    assert.equal(await read('ring-result'),'Alice waits.');
    await click('one-call');
  }
  const result='Alice calls '+(low?'ten.':'eleven.');
  assert.equal(await read('ring-result'),result);
  const tape=await read('heard');
  assert.equal(tape,low?'OddEvenOdd':'EvenEvenEven');
  await p.locator('[data-stock="1"]').click();
  await click('run');
  assert.equal(await read('ring-result'),result);
  assert.equal(await read('heard'),low?'EvenEvenEven':'OddEvenOdd');
  await p.locator('[data-stock="2"]').click();
  await click('run');
  assert.equal(await read('ring-result'),'No decision.');
  await click('run');
  assert.equal(await read('heard'),'———');
  await p.locator('#earlier summary').click();
  await click('visitor');
  assert.match(await read('mistake'),/Alice calls ten/);
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  await click('new-ring');
  assert.equal(await read('heard'),'———');
  assert.equal(p.url(),url+'#hoop');
  await p.locator('header a[href="#agnesi"]').click();
  const five=()=>p.locator('#five b').allTextContents();
  for(let i=0;i<5;i++)await click('a-step');
  const before=await five();
  assert.match(await read('a-result'),/Opposite sides/);
  await click('a-play');
  assert.deepEqual(await five(),before);
  assert.match(await read('a-result'),/Opposite sides/);
  await click('a-step');
  assert.match(await read('a-result'),/Same side/);
  const one=await five();
  assert.deepEqual(one.slice(0,4),before.slice(0,4));
  assert.notEqual(one[4],before[4]);
  await click('a-new');
  assert.deepEqual(await five(),Array(5).fill('—'));
  await click('a-play');
  assert.deepEqual(await five(),before);
  assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth));
  assert.deepEqual(errors,[]);
  await p.close();
}
(async()=>{
  const browser=await chromium.launch({headless:true});
  try {for(const draw of [.2,.8])await test(browser,draw);}
  finally {await browser.close();}
  console.log(live?'Published':'Offline','turns, loose hand, interruptions, two letters, ten, eleven, delayed stock, earlier visitor and Agnesi passed.');
})().catch(error=>{console.error(error);process.exitCode=1;});
