// With Playwright and Chromium, replay the two possible instruments.
// Only the test harness sets the deal. The page has no revealed setting.
'use strict';
const assert=require('node:assert/strict');
const {readFileSync}=require('node:fs');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const road=require('../ant-sky/road.js');
const live=process.argv.includes('--live');
const path=name=>resolve(__dirname,'../../site/'+name+'/index.html');
const url=name=>live?'https://protonk.github.io/swirl/'+name+'/':pathToFileURL(path(name)).href;
const next=async(p,n=1)=>{for(let i=0;i<n;i++)await p.click('#step')};
async function select(p,mark){
  await p.fill('#mark',String(mark));await p.press('#mark','Tab');
  assert.equal(await p.inputValue('#mark'),String(mark));
}

async function compass(p,age,mark){
  const counts=road.look(age);
  assert.equal(await p.textContent('#selected-count'),String(counts[mark]));
  assert.equal(await p.textContent('#age'),'Step '+age);
  const {ink,w,h,width,dpr}=await p.locator('#sky').evaluate(c=>{
    const {width,height}=c,box=c.getBoundingClientRect();
    const data=c.getContext('2d').getImageData(0,0,width,height).data;
    const ink=[];
    for(let i=0;i<data.length;i+=4){
      const colour=data[i]*65536+data[i+1]*256+data[i+2];
      if([0xf8d697,0x83b6e6,0xffffff].includes(colour))ink.push([i/4,colour]);
    }
    return {ink,w:box.width,h:box.height,width,dpr:devicePixelRatio};
  });
  const r=Math.max(4,Math.min(w,h)/2-27),pitch=.47*r/Math.max(16,...counts);
  const pixels=new Map();
  let total=0;
  counts.forEach((n,m)=>{
    const angle=-2*Math.PI*m/256;
    for(let i=1;i<=n;i++){
      const radius=.46*r+i*pitch;
      const x=Math.round((w/2+radius*Math.cos(angle))*dpr);
      const y=Math.round((h/2+radius*Math.sin(angle))*dpr);
      const key=width*y+x;
      pixels.set(key,pixels.has(key)?0xffffff:m===mark?0xf8d697:0x83b6e6);
      total++;
    }
  });
  assert.equal(ink.length,pixels.size);
  for(const [i,colour] of ink)assert.equal(colour,pixels.get(i),'pixel '+i);
  return [total,ink.length];
}
async function resize(p,width,height){
  await p.setViewportSize({width,height});
  await p.evaluate(()=>new Promise(done=>requestAnimationFrame(()=>requestAnimationFrame(()=>done()))));
  assert.ok(await p.evaluate(()=>{
    const box=s=>document.querySelector(s).getBoundingClientRect();
    return document.documentElement.scrollWidth<=innerWidth&&
      box('#sky').bottom<=box('.dial').top+1&&box('.dial').bottom<=box('.notebook').top&&
      box('.post-actions').bottom<=box('#letter').bottom+1;
  }),'layout at '+width);
}

async function deal(browser,third){
  const p=await browser.newPage({viewport:{width:1280,height:800},reducedMotion:'reduce'});
  const errors=[];
  p.on('pageerror',e=>errors.push(e.message));
  p.setDefaultTimeout(8000);
  await p.addInitScript(cut=>{Math.random=()=>cut ? 0.1 : 0.9},third);
  const response=await p.goto(url('pointing'));
  if(live)assert.ok((await response.body()).equals(readFileSync(path('pointing'))));
  await p.click('#about');await p.keyboard.press('Escape');
  await p.locator('#sky').press('ArrowRight');
  await compass(p,0,78);
  await p.click('#previous-mark');
  assert.equal((await compass(p,0,77))[0],230);
  await p.check('[value=count]');
  await p.click('#ask');
  await next(p);
  assert.equal(await p.locator('#entries li').count(),1);
  assert.ok(await p.isDisabled('#mark'));
  await next(p);
  assert.match(await p.textContent('#message-detail'),/15 marks/);
  assert.ok(await p.isHidden('#return'));
  await p.click('#reset');
  await select(p,64);await p.check('[value=count]');
  await p.click('#ask');await next(p,2);
  assert.match(await p.textContent('#message'),/None/);
  await p.click('#reset');
  await select(p,0);
  assert.ok(await p.isDisabled('#ask'));
  await p.click('#lit-mark');assert.ok(await p.isEnabled('#ask'));

  // Record the complete visible text and compass through the last instant
  // before the outcomes can part. Compare the two deals outside the page.
  const opening=[],returned=[];
  async function save(log){
    log.push([await p.innerText('main'),await p.locator('#sky').evaluate(c=>c.toDataURL())]);
  }
  await p.click('#reset');await save(opening);
  await p.click('#ask');await save(opening);
  await next(p);await save(opening);
  await next(p);await save(opening);
  assert.match(await p.textContent('#message'),/1 and 1/);
  assert.equal(await p.textContent('#letter-guess'),'Both sides');
  assert.equal(await p.textContent('#count-guess'),'Both sides');
  await p.click('#manual summary');
  assert.ok(await p.isDisabled('#fit'));
  await p.check('[value=both]');await p.click('#fit');await save(opening);
  await next(p);await compass(p,3,77);
  assert.match(await p.textContent('#check-result'),third?/held/:/missed/);
  await p.click('#look-again');
  await next(p,2);
  assert.ok(await p.isHidden('#describe'));
  assert.doesNotMatch(await p.innerText('#entries'),/retested/);
  await next(p);
  assert.match(await p.innerText('#entries'),/retested/);
  assert.match(await p.textContent('#costs'),/6 steps · 2 sent · 2 received/);

  await p.click('#reset');await next(p,2);await select(p,170);
  await p.click('#ask');await next(p,2);await save(returned);
  const manualReceipt=await p.innerText('main');
  await p.click('#test-rules');await save(returned);
  assert.match(await p.innerText('#letter-guess'),/One side\s*Held/);
  assert.match(await p.innerText('#count-guess'),/Dark\s*Missed/);
  assert.doesNotMatch(await p.innerText('#entries'),/My prediction|I predicted/);
  assert.equal(await p.textContent('#age'),'Step 5');
  await p.click('#look-again');
  for(let i=0;i<2;i++){await next(p);await save(returned)}
  await next(p);
  assert.match(await p.textContent('#message-detail'),third?/1 and 1/:/0 and 2/);
  await compass(p,8,170);
  await p.click('#reset');await next(p,5);await select(p,79);
  await p.click('#ask');await next(p,2);
  assert.match(await p.textContent('#message'),third?/0 and 2/:/1 and 1/);
  for(const w of [320,390,768,1024,1366]){
    await resize(p,w,800);
    await compass(p,7,79);
  }
  await p.click('#return');await next(p);
  assert.match(await p.textContent('#opportunities'),/1 unused/);
  await p.goto('about:blank');
  await p.goto(url('pointing')+'#letter');
  assert.equal(await p.innerText('main'),manualReceipt);
  assert.equal(await p.textContent('#step'),'Wait one step');
  await next(p);
  assert.equal(await p.textContent('#count-guess'),'One side');
  await p.click('#test-rules');
  assert.match(await p.textContent('#message-detail'),/Both rules missed/);
  assert.match(await p.innerText('#entries'),/count rule used 1/);
  await compass(p,6,170);
  await p.click('#reset');
  assert.ok(!p.url().includes('#letter'));
  assert.equal(await p.textContent('#step'),'Take one step');
  await p.click('#example');
  assert.equal(await p.innerText('main'),manualReceipt);
  assert.deepEqual(errors,[]);
  await p.close();
  return {opening,returned};
}

async function test(browser){
  const a=await deal(browser,true),b=await deal(browser,false);
  assert.ok(JSON.stringify(a)===JSON.stringify(b),'the two blades were distinguishable too early');
  const phone=await browser.newPage({deviceScaleFactor:2,viewport:{width:390,height:844},hasTouch:true});
  await phone.goto(url('wells'));
  await phone.locator('a[href*="pointing"]').tap();
  await phone.locator('#ask').waitFor();
  const opening=await compass(phone,0,77);
  await phone.tap('#ask');await next(phone,2);await phone.tap('#manual summary');await phone.check('[value=both]');
  await phone.tap('#fit');await next(phone);
  await compass(phone,3,77);
  await phone.tap('#reset');await phone.tap('#example');
  await phone.tap('#test-rules');
  await compass(phone,5,170);
  assert.match(await phone.textContent('#message-detail'),/Only the letter rule held/);
  await phone.close();
  console.log('Both loans, matches, misses, late reply, mobile handoff and pixels passed on '+url('pointing'));
  console.log('Phone at opening',opening[0],'arrivals,',opening[1],'occupied pixels');
}
chromium.launch().then(async browser=>{
  try{await test(browser)}finally{await browser.close()}
}).catch(e=>{console.error(e);process.exitCode=1});
