// With Playwright installed run node figures/ant-sky/browser.cjs.
// Pass --live to check the published edition using the same observations.
'use strict';
const assert=require('node:assert/strict');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const {chromium}=require('playwright');
const road=require('./road.js'),print=require('./freehand/print.js');
const live=process.argv.includes('--live');
const sky=live?'https://protonk.github.io/swirl/sky/':
  pathToFileURL(resolve(__dirname,'offline/one-ant.html')).href;
const guest='#1/36.500.36.31//9,1';

// Check entire scanlines, including black gaps. Do the horizontal
// projection directly from the integer leg, independent of the renderer.
async function pixels(page,ant){
  await page.goto(sky+'?ant='+ant);
  const {w,h,lines}=await page.locator('#sky canvas').evaluate(canvas=>{
    const {width:w,height:h}=canvas,ctx=canvas.getContext('2d');
    const lines=[0,1,55,56,243,244,257,311,h-1].map(y=>{
      const pixels=ctx.getImageData(0,h-1-y,w,1);
      return {y,row:Array.from(new Uint32Array(pixels.data.buffer))};
    });
    return {w,h,lines};
  });
  const cut=s=>Math.ceil(w*s/256-.5);
  let collisions=0;
  for(const {y,row} of lines){
    const k=(ant+Math.floor(y/Math.ceil(h/2048)))%2048;
    const hits=new Uint16Array(w);
    road.look(k,(s,d,side,r)=>{
      const width=cut(s+1)-cut(s),a=(128*side+r)%(2*r);
      const x=cut(s)+Math.floor(a*width/(2*r));
      if(hits[x]++)collisions++;
    });
    for(let x=0;x<w;x++)assert.equal(row[x],print.colour[hits[x]],'Eye '+k+' column '+x);
  }
  assert.ok(collisions>0);
}

async function select(page){
  const dialog=page.locator('#inspector[open]');
  await page.click('#inspect');
  // Read up from 256 at mark 110 with eye zero at the lower edge.
  await page.mouse.move(585,543);
  await page.mouse.down();
  await page.mouse.move(585,487);
  await page.mouse.up();
  await dialog.waitFor();
  assert.equal(await page.inputValue('#fil-start'),'256');
  assert.equal(await page.inputValue('#fil-length'),'57');
  assert.equal(await page.inputValue('#fil-mark'),'110');
  await page.keyboard.press('Escape');
  await dialog.waitFor({state:'hidden'});
  await page.mouse.move(585,543);
  for(const key of ['i','ArrowRight','ArrowUp','Enter'])await page.keyboard.press(key);
  await dialog.waitFor();
  assert.equal(await page.inputValue('#fil-start'),'257');
  assert.equal(await page.inputValue('#fil-mark'),'111');
  await page.keyboard.press('Escape');
}

async function compare(page){
  await page.goto(sky+'?ant=256&inspect=110,256,57');
  const dialog=page.locator('#inspector[open]');
  await dialog.waitFor();
  assert.equal(await page.inputValue('#fil-start'),'256');
  assert.equal(await page.inputValue('#fil-length'),'57');
  assert.equal(await page.inputValue('#fil-mark'),'110');
  await page.click('#fil-find');
  const first=page.locator('#fil-results article').first();
  await first.waitFor();
  const [edit,match]=await first.locator('a').evaluateAll(anchors=>anchors.map(a=>a.href));
  assert.equal(new URL(edit).hash,guest);
  const link=new URL(match);
  assert.equal(link.hash,guest);
  assert.equal(link.searchParams.get('inspect'),'110,684,57');
  assert.equal(link.searchParams.get('ant'),'684');
  await first.getByText('Compare',{exact:true}).click();
  await page.locator('#fil-row').press('Home');
  for(const resolution of ['2','4']){
    await page.selectOption('#fil-resolution',resolution);
    assert.match(await page.innerText('#fil-split-legend'),/55 \/ 57 readings differ/);
    await page.click('#fil-difference');
    assert.match(await page.innerText('#fil-bin-reading'),/257[\s\S]*685[\s\S]*Different/);
  }
  const reports=await page.innerText('#fil-reveal');
  assert.match(reports,/-537, ?215/);
  assert.match(reports,/#209/);
  assert.ok(await dialog.evaluate(d=>d.scrollWidth<=d.clientWidth));
  // Editing the window and going straight to Find must use the new rows.
  await page.fill('#fil-mark','42');
  await page.fill('#fil-start','243');
  await page.fill('#fil-length','2');
  await page.click('#fil-find');
  await first.waitFor();
  assert.match(await page.innerText('#fil-summary'),/111 arrivals in 2 readings/);
  assert.match(await page.innerText('#fil-active'),/count error [1-9]/);
  await page.goto(match);
  await dialog.waitFor();
  assert.equal(await page.inputValue('#fil-start'),'684');
  await page.keyboard.press('Escape');
  await dialog.waitFor({state:'hidden'});
  assert.equal(new URL(await page.getAttribute('#source','href')).hash,guest);
  await page.goto(edit);
  await page.locator('#tables').waitFor();
  assert.equal(new URL(page.url()).hash,guest);
}

(async()=>{
  const browser=await chromium.launch();
  try{
    for(const [width,height,density,start] of [[1360,800,1,0],[375,812,3,256],[811,540,1,2031]]){
      const page=await browser.newPage({viewport:{width,height},deviceScaleFactor:density,reducedMotion:'reduce'});
      const errors=[];
      page.on('pageerror',error=>errors.push(error.message));
      page.setDefaultTimeout(live?15000:5000);
      await pixels(page,start);
      if(start===0)await select(page);
      if(start!==2031)await compare(page);
      assert.deepEqual(errors,[]);
      await page.close();
    }
    console.log('Original rows, pixel collisions, film seam, two aligned readings and Freehand handoff passed.');
  }finally{await browser.close()}
})().catch(error=>{console.error(error);process.exitCode=1});
