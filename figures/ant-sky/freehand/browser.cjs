// Optional Playwright check. Serve the actual Pages artefacts in the browser,
// without a server. An optional directory receives snapshots for inspection.
'use strict';
const {chromium}=require('playwright');
const assert=require('node:assert/strict');
const {resolve}=require('node:path');
const {pathToFileURL}=require('node:url');
const root=resolve(__dirname,'../../..'),packed=resolve(__dirname,'../offline/one-ant.html');
const site='https://protonk.github.io/swirl/',sky=site+'sky/',paper=site+'freehand/';
const glider='#1/13.500/5.3.400,3.5.600/6,1';
const guest='#1/13.500.13.8//6,1';

async function run(browser){
  const ctx=await browser.newContext({reducedMotion:'reduce',viewport:{width:1280,height:800}});
  await ctx.addInitScript(()=>Object.defineProperty(navigator,'clipboard',{configurable:true,value:{
    writeText:async text=>window.copied=text,readText:async()=>window.copied
  }}));
  const errors=[];
  ctx.on('page',p=>p.on('pageerror',e=>{errors.push(e.message);console.error(e)}));
  await ctx.route(site+'**',async route=>{
    const path=new URL(route.request().url()).pathname.slice('/swirl/'.length);
    if(path==='sky/')return route.fulfill({path:packed});
    if(!path.startsWith('freehand/')&&path!=='glider/flight.js'&&path!=='mark.svg'&&path!=='slips.js')
      throw new Error('Unexpected request '+path);
    return route.fulfill({path:resolve(root,'site',path.endsWith('/')?path+'index.html':path)});
  });
  const p=await ctx.newPage();
  p.setDefaultTimeout(5000);
  const shot=async name=>{
    if(process.argv[2])await p.screenshot({path:resolve(process.argv[2],name+'.png')});
  };
  const film=()=>p.evaluate(()=>document.querySelector('canvas').toDataURL());
  async function visit(link,hash){
    await p.goto(link);
    await p.locator('#machine').waitFor();
    assert.equal(await p.locator('#source').getAttribute('href'),paper+hash);
  }
  await visit(sky+'?'+paper+glider,glider);
  await shot('klein');
  const light=await film();
  assert.ok(light.length>20000);
  for(let i=0;i<4;i++)await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 4 · 13');
  const fourth=await film();
  assert.ok(fourth!==light);
  const turn=view=>p.click('[data-view="'+view+'"]');
  const facing=()=>p.getAttribute('#directions [aria-pressed=true]','data-view');
  const prints=new Set([fourth]);
  for(const view of ['ahead','inward','outward','behind']){
    await turn(view);
    await shot(view);
    assert.equal(await facing(),view);
    assert.equal(await p.textContent('#call'),'Call 4 · 13');
    assert.equal(p.url(),sky+'?view='+view+'&align=oldest&freehand='+glider);
    prints.add(await film());
  }
  assert.equal(prints.size,5);
  await turn('all');
  assert.ok(await film()===fourth);
  await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 5 · 13');
  await p.click('#share');
  assert.equal(await p.evaluate(()=>navigator.clipboard.readText()),sky+'?align=oldest&freehand='+glider);
  await visit(sky+'?freehand='+encodeURIComponent(paper+glider),glider);
  assert.ok(await film()===light);

  // Five copies coincide at the centre on eye 768. Its immediate
  // neighbour in the same mark must remain completely black.
  const pass=sky+'?ant=448&view=inward&freehand='+guest;
  await visit(pass,guest);
  assert.equal(await facing(),'inward');
  await shot('transit');
  const transit=await film();
  const columns=await p.evaluate(()=>{
    const ctx=document.querySelector('canvas').getContext('2d');
    const pixels=ctx.getImageData(639,479,3,1).data;
    const draw=ctx.fillText.bind(ctx);
    window.labels=[];
    ctx.fillText=(text,...args)=>{window.labels.push(text);draw(text,...args)};
    return Array.from(new Uint32Array(pixels.buffer));
  });
  assert.deepEqual(columns,[0xff000000,require('./print.js').colour[5],0xff000000]);
  await p.mouse.move(640,479);await p.mouse.down();
  assert.deepEqual(await p.evaluate(()=>window.labels.slice(-2)),
    ['Call 0 · eye 768 · mark 32 · 5 arrivals','inward · 5 in this pixel']);
  await shot('reading');
  await p.mouse.move(641,479);
  assert.deepEqual(await p.evaluate(()=>window.labels.slice(-2)),
    ['Call 0 · eye 768 · mark 32 · 5 arrivals','inward · 0 in this pixel']);
  await p.mouse.up();
  await turn('outward');await turn('inward');
  await p.click('#share');
  assert.equal(await p.evaluate(()=>navigator.clipboard.readText()),pass.replace('&freehand=','&align=oldest&freehand='));
  await p.reload();
  assert.ok(await film()===transit);
  await p.keyboard.press('d');
  assert.ok(await film()!==transit);
  await p.keyboard.press('d');
  assert.ok(await film()===transit);
  await visit(sky+'?view=unknown&freehand='+glider,glider);
  assert.equal(await facing(),'all');
  await visit(sky+'?freehand='+glider,glider);
  await p.click('.note');
  await p.locator('#paper[open]').waitFor();
  await p.keyboard.press('Escape');
  assert.equal(new URL(p.url()).hash,glider);
  await p.keyboard.press('c');await p.keyboard.press('c');
  await p.keyboard.press('d');await p.keyboard.press('p');await p.keyboard.press('l');
  await p.keyboard.press('l');
  await p.click('canvas');await p.keyboard.down('Space');
  await p.keyboard.press('ArrowRight');await p.keyboard.up('Space');
  await p.click('#toggle');await p.click('#import');
  await p.fill('#address',paper+guest);
  await p.click('#paper .action');
  await p.waitForURL(sky+'?align=fixed&freehand='+guest);
  await p.waitForFunction(()=>document.querySelector('#call').textContent.includes('At rest'));
  assert.ok(await film()!==light);
  await p.setViewportSize({width:390,height:844});
  await p.waitForTimeout(180);await shot('guest');
  await turn('inward');await shot('phone');
  assert.equal(await facing(),'inward');
  assert.ok(await p.evaluate(()=>[...document.querySelectorAll('#machine button')].every(b=>
    b.getBoundingClientRect().right<=innerWidth&&b.getBoundingClientRect().left>=0)));
  await p.click('#pause');await p.click('#pause');
  await p.click('#source');await p.locator('#tables').waitFor();
  assert.equal(p.url(),paper+guest);await shot('freehand');
  const opened=ctx.waitForEvent('page');await p.click('#sky');
  const q=await opened;
  await q.waitForLoadState('load');
  assert.equal(q.url(),sky+'?align=fixed&freehand='+guest);
  assert.ok(await q.locator('#machine').isVisible());
  await q.close();
  for(const hash of ['#1///6,1','#1/13.500.13.2//6,1','#bad']){
    await p.goto(sky+'?freehand='+hash);
    await p.waitForFunction(()=>document.querySelector('#paper').open&&document.querySelector('.message').textContent);
    await p.goto('about:blank');
  }
  await visit(sky+'?freehand=#1/13.500/5.3.400,5.3.600/6,1','#1/13.500/5.3.400,5.3.600/6,1');
  for(let i=0;i<5;i++)await p.click('#advance');
  assert.equal(await p.textContent('#call'),'Call 5 · 68');
  await p.goto(sky);
  assert.ok(await p.locator('#machine').isHidden());
  await p.click('.note');await p.waitForFunction(()=>document.getElementById('sky').inert);
  await p.keyboard.press('Escape');await p.locator('#apology').waitFor({state:'hidden'});
  await p.click('#toggle');await p.click('#import');await p.click('#example');
  await p.locator('#machine').waitFor();
  assert.equal(p.url(),sky+'?align=fixed&freehand='+glider);
  // The established construction is still the earlier drawing. The
  // candidate's address must preserve its actual alignment and cut.
  await p.goto(sky+'?inspect=110,256,57&motion=off');
  await p.locator('#inspector[open]').waitFor();
  await p.click('#fil-find');
  const match=p.locator('#fil-active a').filter({hasText:'Open matching sky'});
  await match.waitFor({timeout:20000});
  const address=await match.getAttribute('href');
  assert.equal(new URL(address).searchParams.get('align'),'oldest');
  assert.equal(new URL(address).searchParams.get('inspect'),'110,684,57');
  assert.equal(new URL(address).hash,'#1/36.500.36.31//9,1');
  await p.goto(address);
  await p.locator('#inspector[open]').waitFor();
  assert.equal(await p.inputValue('#alignment'),'oldest');
  assert.match(await p.textContent('#fil-summary'),/^55 arrivals in 57 readings/);
  await p.keyboard.press('Escape');
  // The earned detector only draws its own acquired prefix. Replaying
  // an earlier cut must hide the future note and every later pixel.
  const meeting='#1/21.100,34.200,17.300,13.400/8.9.500,5.8.600/7,1';
  const missed=meeting.replace('8.9.500,5.8.600','5.8.600,8.9.500');
  const meetingLink=hash=>sky+'?ant=0&motion=off&align=meeting&freehand='+hash;
  await p.goto(meetingLink(meeting));
  assert.equal(await p.inputValue('#alignment'),'meeting');
  assert.equal(await p.textContent('#call'),'No local note · detector unshifted');
  assert.ok(await p.locator('#directions').isHidden());
  assert.ok(await p.locator('#inspect').isHidden());
  await p.keyboard.press('i');
  assert.ok(await p.locator('#inspector').isHidden());
  const rowIsBlack=async where=>p.evaluate(where=>{
    const canvas=document.querySelector('canvas'),ctx=canvas.getContext('2d');
    const y=where==='top'?0:canvas.height-1;
    return new Uint32Array(ctx.getImageData(0,y,canvas.width,1).data.buffer).every(n=>n===0xff000000);
  },where);
  assert.ok(await rowIsBlack('top'));
  // At the opening the lower edge is the only acquired eye.
  assert.ok(!await rowIsBlack('bottom'));
  await p.click('#advance');
  assert.equal(await p.inputValue('#eye'),'128');
  assert.equal(await p.textContent('#call'),'Note received · detector shifted');
  await p.click('#advance');
  assert.equal(await p.inputValue('#eye'),'256');
  assert.equal(await p.textContent('#tally'),'Mark 0 · 4 of 254');
  const shifted=await film();
  async function readBack(readings){
    await p.evaluate(()=>{
      window.meetingLabels=[];
      if(window.meetingLabelHook)return;
      window.meetingLabelHook=true;
      const ctx=document.querySelector('canvas').getContext('2d'),draw=ctx.fillText.bind(ctx);
      ctx.fillText=(text,...args)=>{window.meetingLabels.push(text);draw(text,...args)};
    });
    const box=await p.locator('canvas').boundingBox();
    await p.mouse.move(box.x+box.width-2,box.y+box.height-readings-.5);
    await p.mouse.down();await p.mouse.up();
    return p.evaluate(()=>window.meetingLabels.slice(-2));
  }
  let labels=await readBack(129);
  assert.ok(labels[0].startsWith('Reading 127'),labels);
  assert.ok(labels[1].startsWith('Original detector'),labels);
  labels=await readBack(0);
  assert.ok(labels[0].startsWith('Reading 256'),labels);
  assert.ok(labels[1].startsWith('Shifted detector'),labels);
  await p.goto(meetingLink(missed));
  await p.click('#advance');await p.click('#advance');
  assert.equal(await p.textContent('#call'),'No local note · detector unshifted');
  assert.equal(await p.textContent('#tally'),'Mark 0 · 3 of 254');
  assert.notEqual(await film(),shifted);
  labels=await readBack(0);
  assert.ok(labels[1].startsWith('Original detector'),labels);
  await p.goto(meetingLink(meeting));
  await p.click('#advance');await p.click('#advance');
  await p.fill('#eye','127');await p.press('#eye','Tab');
  assert.equal(await p.textContent('#call'),'No local note · detector unshifted');
  assert.ok(await rowIsBlack('top'));
  await p.click('#share');
  assert.equal(await p.evaluate(()=>navigator.clipboard.readText()),sky+'?ant=127&motion=off&align=meeting&freehand='+meeting);
  await p.selectOption('#alignment','fixed');
  await p.waitForURL(sky+'?ant=127&motion=off&align=fixed&freehand='+meeting);
  assert.ok(await p.locator('#directions').isVisible());
  await p.selectOption('#alignment','oldest');
  await p.waitForURL(sky+'?ant=127&motion=off&align=oldest&freehand='+meeting);
  assert.equal(await p.inputValue('#alignment'),'oldest');
  await p.goto(pathToFileURL(packed).href+'?freehand='+guest);
  await p.locator('#machine').waitFor();
  await turn('behind');
  assert.equal(new URL(p.url()).searchParams.get('view'),'behind');
  await p.click('#source');await p.locator('#tables').waitFor();
  assert.equal(p.url(),pathToFileURL(resolve(root,'site/freehand/index.html')).href+guest);
  assert.deepEqual(errors,[]);
  console.log('Freehand round trip, five views, historical filament link, local meeting replay, pixels and sharing passed.');
  await ctx.close();
}
(async()=>{
  const browser=await chromium.launch();
  try{await run(browser);}finally{await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
