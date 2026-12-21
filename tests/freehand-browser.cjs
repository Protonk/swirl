// Optional integration check. Run with Playwright and its Chromium installed.
// Only the display clock is manual. Events enter through Chromium's touch API.
const {chromium}=require('playwright');
const {pathToFileURL}=require('node:url');
const path=require('node:path');
const assert=require('node:assert/strict');

async function exercise(browser) {
  const page=await browser.newPage({viewport:{width:390,height:844},isMobile:true,
    hasTouch:true,deviceScaleFactor:2,reducedMotion:'no-preference'});
  const errors=[];
  page.on('pageerror',e=>errors.push(e.message));
  const url=pathToFileURL(path.resolve(__dirname,'../site/freehand/index.html')).href;
  await page.addInitScript(()=>{
    const frames=new Map();
    let now=0, id=0;
    window.requestAnimationFrame=f=>{frames.set(++id,f);return id;};
    window.cancelAnimationFrame=k=>frames.delete(k);
    window.advance=ms=>{
      const end=now+ms;
      do {
        now=Math.min(end,now+40);
        const callbacks=[...frames.values()];
        frames.clear();
        for (const callback of callbacks) callback(now);
      } while (now<end);
    };
    // Observe the positions actually handed to the pen, including its hit map.
    document.addEventListener('DOMContentLoaded',()=>{
      if (typeof Ink==='undefined') return;
      const draw=Ink.prototype.draw;
      Ink.prototype.draw=function(state) {
        window.drawing=state;
        window.pen=this;
        return draw.call(this,state);
      };
    });
  });
  async function open(address) {
    await page.goto(address);
    await page.waitForFunction(()=>window.drawing!==undefined,null,{polling:25,timeout:3000});
  }
  const advance=ms=>page.evaluate(ms=>advance(ms),ms);
  const button=id=>page.evaluate(id=>document.getElementById(id).click(),id);
  const field=()=>page.evaluate(()=>Paper.pack(drawing.field));
  const cdp=await page.context().newCDPSession(page);
  const touch=(type,...touchPoints)=>cdp.send('Input.dispatchTouchEvent',{type:'touch'+type,touchPoints});
  const point=(n,x=.5,id=1)=>page.evaluate(([n,x,id])=>{
    const box=pen.canvas.getBoundingClientRect();
    const mark=drawing.marks.find(m=>m.n===BigInt(n));
    return {x:box.x+box.width*x,y:box.y+mark.y,id};
  },[n,x,id]);
  const hit=i=>page.evaluate(i=>{
    const {x,y}=pen.hits[i], box=pen.canvas.getBoundingClientRect();
    return {x:box.x+x,y:box.y+y,id:1};
  },i);
  async function write(numbers,x) {
    await touch('Start',await point(numbers[0],x));
    for (const n of numbers.slice(1)) await touch('Move',await point(n,x));
    await touch('End');
  }

  await open(url);
  // No history or animation on these sheets. Each combination of side
  // and smaller entry should leave different ink, even between marks.
  const portraits=new Set();
  for (let y=7;y<=12;y++) {
    for (const guest of [`13.${y}`,`${y}.13`]) {
      const hash='#1/13.500.'+guest+'//6,1';
      await page.goto(url+hash);
      await page.waitForFunction(h=>Paper.pack(drawing.field)===h,hash,{polling:25});
      portraits.add(await page.evaluate(()=>pen.canvas.toDataURL()));
    }
  }
  assert.equal(portraits.size,12);
  await button('clear');
  await write([13]);
  await write([5,8],.3);
  await advance(1150);
  await button('copy');
  const address=await page.locator('#address').inputValue();
  assert.equal(address,url+'#1/13.500.13.8//6,1');
  await page.goto('about:blank');
  await open(address);
  await advance(2000);
  assert.equal(await field(),'#1/13.500.13.8//6,1');
  await write([8,5],.7);
  await advance(1890);
  assert.equal(await field(),'#1/21.500/8.5.500,5.8.500/6,1');
  await advance(4870);
  assert.equal(await field(),'#1/34.500/13.8.500,8.13.500/6,1');

  await button('clear');
  await write([13]);
  await write([5,3,5]);
  await touch('Start',await hit(1));
  await advance(1150);
  assert.equal(await field(),'#1/13.500/8.5.500/6,1');
  await touch('Cancel');
  assert.equal(await field(),'#1/13.500/8.5.500,5.3.500/6,1');
  await touch('Start',await hit(2));
  await touch('End');
  assert.equal(await field(),'#1/13.500/8.5.500,3.5.500/6,1');
  await advance(430);
  await touch('Start',await hit(0));
  await advance(825);
  await touch('Cancel');
  assert.equal(await field(),'#1/13.500/3.5.500,8.13.500/6,1');

  await button('clear');
  await touch('Start',await point(5,.24,1),await point(8,.73,2));
  await touch('Move',await point(8,.24,1),await point(5,.73,2));
  await touch('End');
  assert.deepEqual(await page.evaluate(()=>drawing.field.queue.map(p=>p.pair.map(Number))),[[5,8],[8,5]]);
  await button('undo');
  await button('mode');
  await touch('Start',await point(5,.5,1),await point(13,.5,2));
  await touch('Move',await point(3,.2,1),await point(21,.8,2));
  await touch('End');
  assert.ok(await page.evaluate(()=>drawing.view.zoom>1.5));
  assert.equal(await field(),'#1///6,1');
  await button('home');
  await button('mode');
  await button('more');
  await button('more');
  await write([11,9]);
  assert.equal(await field(),'#1//11.9.500/6,1');

  // Browser interruption before a call restores the old table order.
  await page.goto('about:blank');
  await open(url+'#1/13.500,13.90//6,1');
  await touch('Start',await hit(0));
  await touch('Cancel');
  assert.equal(await field(),'#1/13.500,13.90//6,1');
  await touch('Start',await hit(0));
  await touch('End');
  assert.equal(await field(),'#1/13.500,13.90//6,1');
  assert.ok(await page.locator('#undo').isDisabled());

  // Same projection, distinct slips. Pick the newer one up first.
  await button('clear');
  await write([3,8],.08);
  await write([5,8],.08);
  const first=await hit(0), second=await hit(1);
  assert.ok(Math.abs(first.x-second.x)>=20);
  await touch('Start',second);
  assert.equal(await field(),'#1//3.8.500/6,1');
  await touch('Cancel');
  assert.equal(await field(),'#1//3.8.500,5.8.500/6,1');

  // Send a caller using the keyboard. Changing how motion is drawn
  // must not change when a guest can leave a meeting.
  await button('clear');
  await page.locator('canvas').focus();
  for (const key of ['ArrowUp','Enter','Enter','ArrowDown','ArrowDown','Enter','ArrowUp','Enter']) {
    await page.keyboard.press(key);
  }
  await advance(1180);
  assert.equal(await field(),'#1/13.500.13.8//6,1');
  await page.emulateMedia({reducedMotion:'reduce'});
  await page.waitForFunction(()=>!document.getElementById('motion').hidden,null,{polling:25});
  await write([5,8]);
  await advance(2250);
  assert.equal(await field(),'#1//39.29.500/6,1');
  await advance(700);
  assert.equal(await field(),'#1//39.68.500/6,1');
  assert.deepEqual(errors,[]);
  console.log('Touch, handoff, queue order, cancellation, pinch and integer marks passed.');
}

(async()=>{
  const browser=await chromium.launch({headless:true});
  try { await exercise(browser); }
  finally { await browser.close(); }
})().catch(e=>{console.error(e); process.exitCode=1;});
