'use strict';
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const {pathToFileURL} = require('node:url');
const {chromium} = require('playwright');

const file = path.resolve(__dirname, '../../site/appointment/index.html');
const live = process.argv.includes('--live');
const url = live ? 'https://protonk.github.io/swirl/appointment/' : pathToFileURL(file).href;
async function run(browser) {
  const p = await browser.newPage({viewport:{width:1230,height:860}});
  const errors = [];
  p.on('pageerror', e => errors.push(e.message));
  p.setDefaultTimeout(4000);
  const response = await p.goto(url, {timeout:22000});
  if (live) assert.ok((await response.body()).equals(fs.readFileSync(file)));
  const el = id => p.locator('#' + id);
  const click = id => el(id).click();
  const cards = () => p.locator('.card strong').allTextContents();
  const answer = () => el('answer').textContent();
  const photo = async name => {
    if (process.env.SWIRL_SCREENSHOTS) {
      await p.screenshot({path:path.join(process.env.SWIRL_SCREENSHOTS, name+'.png'),fullPage:true});
    }
  };
  const rows = [];
  for (const story of [/^They met\.$/, /walked on/, /after all/]) {
    assert.deepEqual(await cards(), ['No receipt','No receipt']);
    assert.ok(await el('another').isHidden());
    const row = [];
    for (let i=0;i<7;i++) {
      await click('step');
      row.push([await cards(),await answer()]);
      if (i===0) {
        assert.deepEqual(await cards(), ['No receipt','Stamped']);
        assert.ok(await el('delay').isDisabled());
      }
      if (i===1) {
        assert.equal((await answer()).includes('can sign'), rows.length===0);
        await photo('hand'+rows.length);
      }
    }
    rows.push(row);
    await click('open');
    assert.ok(await el('step').isDisabled());
    assert.match(await answer(),story);
    for (const width of [1280,960,780,710,450,390,320]) {
      await p.setViewportSize({width,height:804});
      assert.ok(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),'overflow at '+width);
    }
    await p.setViewportSize({width:390,height:804});
    await click('another');
  }
  assert.deepEqual(rows[1],rows[2]);
  await p.evaluate(()=>{for(let i=0;i<37;i++)document.getElementById('delay').click();});
  assert.deepEqual(await cards(),['No receipt','No receipt']);
  await click('step');
  await click('step');
  assert.match(await answer(),/can sign/);
  assert.deepEqual(errors,[]);
  console.log('Three handoffs, the two identical records, late custody and 320–1280 widths passed',url);
}
(async()=>{
  const browser=await chromium.launch();
  try { await run(browser); } finally { await browser.close(); }
})().catch(e=>{console.error(e);process.exitCode=1;});
