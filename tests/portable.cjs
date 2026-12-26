#!/usr/bin/env node
'use strict';

const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const {pathToFileURL} = require('node:url');

const ROOT = path.resolve(__dirname, '..');
const BASE = 'https://protonk.github.io/swirl/';
const ENTRY = 'wells/index.html';

const {parseArgs} = require('node:util');
const {execFileSync} = require('node:child_process');

function stagedFile(siteDir, url) {
  const prefix = '/swirl/';
  if (!url.pathname.startsWith(prefix)) return null;
  let relative;
  try {
    relative = decodeURIComponent(url.pathname.slice(prefix.length));
  } catch {
    return null;
  }
  if (!relative || relative.endsWith('/')) relative += 'index.html';
  const file = path.resolve(siteDir, relative);
  if (file !== siteDir && !file.startsWith(siteDir + path.sep)) return null;
  return file;
}

function watch(page, label) {
  page.setDefaultTimeout(5000);
  const errors = [];
  page.on('pageerror', error => errors.push(label + ' page error: ' + error.stack));
  page.on('console', message => {
    if (message.type() === 'error') errors.push(label + ' console error: ' + message.text());
  });
  page.on('requestfailed', request => {
    errors.push(label + ' failed request: ' + request.url() + ' (' +
      (request.failure()?.errorText || 'unknown failure') + ')');
  });
  page.on('response', response => {
    if (response.status() >= 400) {
      errors.push(label + ' HTTP ' + response.status() + ': ' + response.url());
    }
  });
  return errors;
}

async function firstThree(page, url, label, errors) {
  try {
    await page.goto(url, {waitUntil: 'load'});
    if (errors.length) throw new Error('Player failed to load');
    await page.locator('#knock').waitFor({state: 'visible'});

    // Pause synchronously after sending, before the automatic timer can tick.
    await page.evaluate(() => {
      document.querySelector('#knock').click();
      if (document.querySelector('#run').textContent === 'Pause') {
        document.querySelector('#run').click();
      }
    });
    assert.equal((await page.locator('#clock').textContent()).trim(), 'Your clock · 0',
      label + ': pulse must start paused at beat zero');

    for (let beat = 1; beat <= 3; beat++) {
      await page.locator('#step').click();
      await page.waitForFunction(expected =>
        document.querySelector('#clock')?.textContent.trim() === 'Your clock · ' + expected,
      beat);
    }
    assert.equal((await page.locator('#clock').textContent()).trim(), 'Your clock · 3',
      label + ': expected three one-beat steps');
    assert.equal((await page.locator('#received').textContent()).trim(), '161',
      label + ': expected 161 replies after three beats');
    if (errors.length) throw new Error(errors.join('\n'));
  } catch (error) {
    if (errors.length) {
      throw new Error((error.stack || error.message) + '\nBrowser diagnostics:\n' + errors.join('\n'));
    }
    throw error;
  }
  console.log(label + ': 161 replies at clock 3');
}

async function main() {
  const {values} = parseArgs({options: {
    'site-dir': {type: 'string'}, webkit: {type: 'boolean'}, help: {type: 'boolean', short: 'h'}
  }});
  if (values.help) {
    console.log('Usage: node tests/portable.cjs [--webkit] [--site-dir DIR]\n' +
      'Play the download and the staged site offline in Chromium or WebKit.\n' +
      'Without --site-dir the test stages a fresh copy.');
    return;
  }
  if (values['site-dir'] === '') throw new Error('--site-dir needs a directory');
  const browserName = values.webkit ? 'webkit' : 'chromium';
  let playwright;
  try {
    playwright = require('playwright');
  } catch (error) {
    throw new Error('Missing dependency: Playwright for Node.js. Install it in the project environment.\n' +
      error.message);
  }

  const browserType = playwright[browserName];
  const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'swirl-reader-'));
  let browser;
  try {
    const siteDir = values['site-dir'] ? path.resolve(values['site-dir']) : path.join(tempDir, 'site');
    if (!values['site-dir']) {
      execFileSync('python3', ['-m', 'swirl.stage', siteDir], {cwd: ROOT, stdio: 'inherit'});
    }
    const download = path.join(tempDir, 'download');
    fs.mkdirSync(download);
    const loneFile = path.join(download, 'index.html');
    fs.copyFileSync(path.join(siteDir, ENTRY), loneFile);
    try {
      browser = await browserType.launch({headless: true});
    } catch (error) {
      throw new Error('Could not launch Playwright ' + browserName +
        '. Install its browser with `npx playwright install ' + browserName + '` if needed.\n' +
        error.message);
    }

    const fileContext = await browser.newContext();
    await fileContext.route(/^https?:/i, route => route.abort('blockedbyclient'));
    const filePage = await fileContext.newPage();
    await firstThree(filePage, pathToFileURL(loneFile).href,
      'downloaded file', watch(filePage, 'downloaded file'));
    await fileContext.close();

    const webContext = await browser.newContext();
    await webContext.route('**/*', async route => {
      const requestUrl = new URL(route.request().url());
      if (requestUrl.origin !== 'https://protonk.github.io') {
        await route.abort('blockedbyclient');
        return;
      }
      const file = stagedFile(siteDir, requestUrl);
      if (!file) {
        await route.fulfill({status: 400, contentType: 'text/plain', body: 'Outside staged Swirl site'});
        return;
      }
      if (!fs.existsSync(file) || !fs.statSync(file).isFile()) {
        await route.fulfill({status: 404, contentType: 'text/plain', body: 'Missing staged file: ' + file});
        return;
      }
      await route.fulfill({path: file});
    });
    const webPage = await webContext.newPage();
    await firstThree(webPage, BASE + 'wells/',
      'intercepted staged site', watch(webPage, 'intercepted staged site'));
    const errors = watch(webPage, 'After you, Sky and Eclipse');
    await webPage.goto(BASE + 'after-you/');
    await webPage.click('#one');
    assert.equal(await webPage.isEnabled('#undo'), true);
    assert.match(await webPage.textContent('#word'), /1/);
    const links = await webPage.locator('a').evaluateAll(as => as.map(a => a.href));
    assert(links.includes('https://github.com/Protonk/swirl/blob/main/notes/AFTER-YOU.md'));
    assert(!links.some(link => link.startsWith('https://protonk.github.io/notes/')));
    await webPage.goto(BASE + 'sky/');
    const pause = webPage.locator('#pause');
    const before = await pause.textContent();
    await pause.click();
    await webPage.waitForFunction(old => document.querySelector('#pause').textContent !== old, before);
    assert(await webPage.locator('#sky canvas').first().isVisible());
    await webPage.goto(BASE + 'eclipse/?call=84');
    const horizon = webPage.locator('#horizon');
    await horizon.press('ArrowRight');
    assert.match(await webPage.innerText('#count'), /sights? in this pixel/);
    assert.equal(await webPage.innerText('#call'), 'Call 84');
    await webPage.setViewportSize({width: 320, height: 610});
    await webPage.waitForFunction(() => {
      const pixel = document.querySelector('#pixel').getBoundingClientRect();
      const sky = document.querySelector('#horizon').getBoundingClientRect();
      return pixel.left > sky.left && pixel.right < sky.right &&
        pixel.top > sky.top && pixel.bottom < sky.bottom;
    });
    await horizon.press('Space');
    await webPage.keyboard.press('Tab');
    assert.equal(await webPage.isVisible('#pixel'), false);
    assert.equal(await webPage.innerText('#play'), 'Pause');
    await horizon.press('Enter');
    assert.equal(await webPage.innerText('#play'), 'Play');
    await horizon.click();
    await webPage.waitForFunction(() => document.querySelector('#play').textContent === 'Pause');
    if (errors.length) throw new Error(errors.join('\n'));
    console.log('After you, Sky and Eclipse responded at their staged addresses');
    await webContext.close();
  } finally {
    try {
      if (browser) await browser.close();
    } finally {
      fs.rmSync(tempDir, {recursive: true, force: true});
    }
  }
}

main().catch(error => {
  console.error(error.message || String(error));
  process.exitCode = 1;
});
