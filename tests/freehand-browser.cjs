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
    Object.defineProperty(navigator,'clipboard',{configurable:true,value:{
      writeText:async text=>{window.copied=text;}
    }});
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
      const triangle=Ink.prototype.triangle, light=Ink.prototype.light;
      Ink.prototype.triangle=function(x,y,dot,r,outline) {
        window.inked.triangles.push({x,y,outline});
        return triangle.apply(this,arguments);
      };
      Ink.prototype.light=function(x,y,r) {
        window.inked.lights.push({x,y});
        return light.apply(this,arguments);
      };
      Ink.prototype.draw=function(state) {
        window.drawing=state;
        window.pen=this;
        window.inked={triangles:[],lights:[]};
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
  const foot=()=>page.evaluate(()=>{
    const {x,y}=pen.feet[0], box=pen.canvas.getBoundingClientRect();
    return {x:box.x+x,y:box.y+y,id:1};
  });
  const draft=()=>page.evaluate(()=>{
    const hand=drawing.hands[0];
    return hand.table ? [[Number(hand.table.n)]] : hand.draft.pieces.map(p=>p.pair.map(Number));
  });
  const queue=()=>page.evaluate(()=>drawing.field.queue.map(p=>p.pair.map(Number)));
  async function write(numbers,x) {
    await touch('Start',await point(numbers[0],x));
    for (const n of numbers.slice(1)) await touch('Move',await point(n,x));
    await touch('End');
  }
  async function place(n,x) {
    await button('tables');
    await write([n],x);
    await button('numbers');
  }

  await open(url);
  // The selected instrument is visible, and neither carries a hover ghost.
  assert.equal(await page.locator('#tables').getAttribute('aria-pressed'),'true');
  await page.locator('canvas').focus();
  await page.keyboard.press('ArrowUp');
  assert.equal(await page.evaluate(()=>drawing.selection),13n);
  let pt=await point(3,.25);
  await page.mouse.move(pt.x,pt.y);
  assert.ok(await page.evaluate(()=>!drawing.selection));
  assert.ok(await page.evaluate(()=>!document.querySelector('#readout').textContent.includes('Enter')));
  assert.equal(await page.evaluate(()=>inked.triangles.length),0);
  await page.mouse.down();
  assert.deepEqual(await draft(),[[3]]);
  assert.deepEqual(await page.evaluate(()=>inked.triangles.map(t=>t.outline)),[.76]);
  await page.mouse.up();
  assert.equal(await page.evaluate(()=>drawing.field.tables[0].n),3n);

  await button('clear');
  await page.locator('canvas').focus();
  await page.keyboard.press('ArrowUp');
  await page.keyboard.press('Enter');
  pt=await point(1,.2);
  await page.mouse.move(pt.x,pt.y);
  assert.ok(await page.evaluate(()=>drawing.hands[0].keyboard));
  assert.deepEqual(await draft(),[[13]]);
  await page.keyboard.press('Escape');
  assert.equal(await field(),'#1///6,1');

  // In Tables a drag places or relocates a single table, without a slip.
  await touch('Start',await point(5,.3));
  await touch('Move',await point(13,.6));
  await page.waitForFunction(()=>drawing.hands[0].table.n===13n,null,{polling:25});
  assert.deepEqual(await draft(),[[13]]);
  assert.equal(await field(),'#1///6,1');
  await touch('End');
  assert.deepEqual(await page.evaluate(()=>drawing.field.tables.map(t=>t.n)),[13n]);
  await touch('Start',await hit(0));
  await touch('Move',await point(21,.7));
  await page.waitForFunction(()=>drawing.hands[0].table.n===21n,null,{polling:25});
  await touch('End');
  assert.deepEqual(await page.evaluate(()=>drawing.field.tables.map(t=>t.n)),[21n]);
  assert.deepEqual(await queue(),[]);
  await button('undo');
  assert.deepEqual(await page.evaluate(()=>drawing.field.tables.map(t=>t.n)),[13n]);

  await page.goto('about:blank');
  await open(url);
  await button('numbers');
  pt=await point(5,.3);
  await page.mouse.move(pt.x,pt.y);
  assert.equal(await page.evaluate(()=>inked.triangles.length),0);
  await touch('Start',await point(5,.3));
  assert.deepEqual(await draft(),[]);
  assert.equal(await page.evaluate(()=>inked.lights.length+inked.triangles.length),0);
  await touch('End');
  assert.equal(await field(),'#1///6,1');
  assert.ok(await page.locator('#undo').isDisabled());
  await touch('Start',await point(5,.3));
  await touch('Move',await point(8,.3));
  assert.deepEqual(await draft(),[[5,8]]);
  assert.equal(await page.evaluate(()=>inked.lights.length),1);
  await touch('Move',await point(5,.3));
  await page.waitForFunction(()=>drawing.hands[0].path.length===3,null,{polling:25});
  await touch('Move',await point(8,.3));
  await page.waitForFunction(()=>drawing.hands[0].path.length===4,null,{polling:25});
  assert.deepEqual(await draft(),[[5,8],[8,5],[5,8]]);
  assert.equal(await page.evaluate(()=>new Set(inked.lights.map(p=>p.x)).size),3);
  assert.equal(await field(),'#1///6,1');
  await touch('End');
  assert.deepEqual(await queue(),[[5,8],[8,5],[5,8]]);
  await button('undo');
  assert.equal(await field(),'#1///6,1');

  // Draw into a real triangle to name the call, rather than the second
  // entry. The actual table stays on the paper until a caller arrives.
  await place(13);
  await touch('Start',await point(5,.25));
  await touch('Move',await hit(0));
  assert.deepEqual(await draft(),[[5,8]]);
  assert.equal(await field(),'#1/13.500//6,1');
  await touch('End');
  assert.deepEqual(await queue(),[[5,8]]);
  await advance(1150);
  assert.equal(await field(),'#1/13.500.13.8//6,1');

  await touch('Start',await foot());
  await touch('Move',await hit(0));
  assert.deepEqual(await draft(),[[8,5]]);
  assert.equal(await field(),'#1/13.500.13.8//6,1');
  await touch('End');
  assert.deepEqual(await queue(),[[8,5]]);
  await advance(1150);
  assert.equal(await field(),'#1/21.500/8.5.500,5.8.500/6,1');

  await page.goto(url+'#1/13.500.13.8//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/13.500.13.8//6,1',null,{polling:25});
  assert.equal(await page.locator('#numbers').getAttribute('aria-pressed'),'true');
  await write([8,13],.8);
  assert.deepEqual(await queue(),[[8,13]]);

  // Between-mark labels remain exact when the target or the loose end
  // is the visible number. Invalid aims leave the usual stroke intact.
  await page.goto(url+'#1/11.500//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/11.500//6,1',null,{polling:25});
  await touch('Start',await point(5,.3));
  await touch('Move',await hit(0));
  assert.deepEqual(await draft(),[[5,6]]);
  await touch('End');
  assert.deepEqual(await queue(),[[5,6]]);

  await page.goto(url+'#1/13.500.13.9//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/13.500.13.9//6,1',null,{polling:25});
  await touch('Start',await foot());
  await touch('Move',await hit(0));
  assert.deepEqual(await draft(),[[9,4]]);
  await touch('End');
  assert.deepEqual(await queue(),[[9,4]]);

  await page.goto(url+'#1/16.500//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/16.500//6,1',null,{polling:25});
  await touch('Start',await point(8,.3));
  await touch('Move',await hit(0));
  assert.ok(await page.evaluate(()=>!drawing.hands[0].draft.aimed));
  const ordinary=await draft();
  await touch('End');
  assert.deepEqual(await queue(),ordinary);

  // Another hand may lift the triangle during a draft. A stationary
  // pen retains the call it already showed, even when that table is gone.
  await page.goto(url+'#1/13.500//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/13.500//6,1',null,{polling:25});
  const target=await hit(0), other={...target,x:target.x+5,id:2};
  await touch('Start',await point(5,.25));
  await touch('Move',target);
  await page.waitForFunction(()=>drawing.hands[0].draft.aimed,null,{polling:25});
  await touch('Start',target,other);
  await page.waitForFunction(()=>drawing.hands.length===2 && !drawing.field.tables.length,null,{polling:25});
  assert.deepEqual(await draft(),[[5,8]]);
  await touch('End',target);
  await page.waitForFunction(()=>drawing.hands.length===1,null,{polling:25});
  assert.deepEqual(await queue(),[[5,8]]);
  await advance(1150);
  assert.deepEqual(await queue(),[[13,8]]);
  await touch('End');
  assert.equal(await page.evaluate(()=>drawing.field.tables.length),1);

  // Change the destination in the middle of a frozen flight. The
  // traveller must stay where it was, and spend the remaining time when
  // Numbers resumes, even across an Undo or a pan of the ruler.
  const approaching='#1/13.500/5.8.500/6,1';
  await page.goto(url+approaching);
  await page.waitForFunction(h=>Paper.pack(drawing.field)===h,approaching,{polling:25});
  await advance(520);
  const positions=()=>page.evaluate(()=>drawing.field.queue.map(p=>pen.positions.get(p)));
  const near=(a,b)=>{
    assert.equal(a.length,b.length);
    a.forEach((p,i)=>{
      assert.ok(Math.abs(p.x-b[i].x)<1e-9);
      assert.ok(Math.abs(p.index-b[i].index)<1e-9);
    });
  };
  const heldPositions=await positions();
  const progress=await page.evaluate(()=>drawing.progress);
  assert.ok(progress>0 && progress<1);
  await button('tables');
  await advance(5000);
  assert.equal(await page.evaluate(()=>drawing.progress),progress);
  near(await positions(),heldPositions);
  assert.equal(await field(),approaching);
  await touch('Start',await hit(1));
  await touch('End');
  assert.equal(await field(),approaching);
  await touch('Start',await hit(0));
  await touch('Move',await point(21,.75));
  await touch('End');
  assert.deepEqual(await page.evaluate(()=>drawing.field.tables.map(t=>t.n)),[21n]);
  near(await positions(),heldPositions);
  await button('mode');
  await button('more');
  assert.equal(await page.locator('#tables').getAttribute('aria-pressed'),'true');
  await advance(3000);
  near(await positions(),heldPositions);
  await button('home');
  await button('mode');
  await button('undo');
  assert.equal(await field(),approaching);
  assert.equal(await page.evaluate(()=>drawing.progress),progress);
  near(await positions(),heldPositions);
  await touch('Start',await hit(0));
  await touch('Move',await point(21,.75));
  await touch('End');
  await button('numbers');
  near(await positions(),heldPositions);
  assert.equal(await page.evaluate(()=>drawing.progress),progress);
  await advance(400);
  assert.deepEqual(await queue(),[[5,8]]);
  await advance(220);
  assert.deepEqual(await queue(),[[13,8]]);
  assert.deepEqual(await page.evaluate(()=>drawing.field.tables.map(t=>t.n)),[21n]);

  // A waiting guest takes its own number and pair along on moving a table.
  await page.goto(url+'#1/13.500.13.8//6,1');
  await page.waitForFunction(()=>Paper.pack(drawing.field)==='#1/13.500.13.8//6,1',null,{polling:25});
  await button('tables');
  await touch('Start',await hit(0));
  await touch('Move',await point(21,.75));
  await touch('End');
  const occupied=await page.evaluate(()=>drawing.field.tables[0]);
  assert.equal(occupied.n,13n);
  assert.deepEqual(occupied.guest,[13n,8n]);
  assert.notEqual(occupied.lane,500);

  // Pause the opening of the next table, as well as a regular flight.
  const meeting='#1/13.500.13.8/8.5.500/6,1';
  await page.goto(url+meeting);
  await page.waitForFunction(h=>Paper.pack(drawing.field)===h,meeting,{polling:25});
  await advance(1240);
  const opening=await page.evaluate(()=>drawing.opening.t);
  assert.ok(opening>0 && opening<1);
  const emerging=await positions();
  await button('tables');
  await write([34],.25);
  await advance(5000);
  assert.equal(await page.evaluate(()=>drawing.opening.t),opening);
  near(await positions(),emerging);
  await button('numbers');
  near(await positions(),emerging);
  assert.equal(await page.evaluate(()=>drawing.opening.t),opening);
  await advance(800);
  assert.equal(await page.evaluate(()=>drawing.opening),null);

  await button('clear');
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
  await place(13);
  await write([5,8],.3);
  await advance(1150);
  await button('copy');
  const address=await page.evaluate(()=>window.copied);
  assert.equal(address,'https://protonk.github.io/swirl/freehand/#1/13.500.13.8//6,1');
  await page.goto('about:blank');
  await open(url+new URL(address).hash);
  await advance(2000);
  assert.equal(await field(),'#1/13.500.13.8//6,1');
  await write([8,5],.7);
  await advance(1890);
  assert.equal(await field(),'#1/21.500/8.5.500,5.8.500/6,1');
  await advance(4870);
  assert.equal(await field(),'#1/34.500/13.8.500,8.13.500/6,1');

  await button('clear');
  await place(13);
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
  await button('numbers');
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
  await button('numbers');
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
  for (const key of ['ArrowUp','Enter','Enter','n','ArrowDown','Enter','ArrowUp','Enter']) {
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
