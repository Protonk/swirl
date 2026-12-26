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

function options(args) {
  let browser = 'chromium';
  let siteDir = path.join(ROOT, 'site');
  for (let i = 0; i < args.length; i++) {
    const arg = args[i];
    if (arg === '--webkit') browser = 'webkit';
    else if (arg === '--browser') {
      browser = args[++i];
      if (!browser) throw new Error('--browser needs chromium or webkit');
    } else if (arg.startsWith('--browser=')) browser = arg.slice('--browser='.length);
    else if (arg === '--site-dir') {
      siteDir = args[++i];
      if (!siteDir) throw new Error('--site-dir needs a directory');
    } else if (arg.startsWith('--site-dir=')) siteDir = arg.slice('--site-dir='.length);
    else if (arg.startsWith('-')) throw new Error('Unknown option: ' + arg);
    else siteDir = arg;
  }
  if (!['chromium', 'webkit'].includes(browser)) {
    throw new Error('Browser must be chromium or webkit, got ' + browser);
  }
  return {browser, siteDir: path.resolve(ROOT, siteDir)};
}

function mime(file) {
  return ({
    '.css': 'text/css; charset=utf-8',
    '.html': 'text/html; charset=utf-8',
    '.ico': 'image/x-icon',
    '.js': 'text/javascript; charset=utf-8',
    '.json': 'application/json; charset=utf-8',
    '.jpg': 'image/jpeg',
    '.png': 'image/png',
    '.svg': 'image/svg+xml',
  })[path.extname(file).toLowerCase()] || 'application/octet-stream';
}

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
  let playwright;
  try {
    playwright = require('playwright');
  } catch (error) {
    throw new Error('Missing dependency: Playwright for Node.js. Install it in the project environment.\n' +
      error.message);
  }

  const {browser: browserName, siteDir} = options(process.argv.slice(2));
  const source = path.join(siteDir, ENTRY);
  if (!fs.existsSync(source) || !fs.statSync(source).isFile()) {
    throw new Error('Missing staged Wells page: ' + source +
      '\nPass a staged site directory with --site-dir DIR.');
  }
  const browserType = playwright[browserName];
  if (!browserType) throw new Error('Playwright has no browser type ' + browserName);

  const tempDir = fs.mkdtempSync(path.join(os.tmpdir(), 'swirl-wells-alone-'));
  let browser;
  try {
    const loneFile = path.join(tempDir, 'index.html');
    fs.copyFileSync(source, loneFile);
    const copied = fs.readdirSync(tempDir);
    assert.deepEqual(copied, ['index.html'], 'downloaded-file test must contain only Wells HTML');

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
      await route.fulfill({
        status: 200,
        contentType: mime(file),
        body: fs.readFileSync(file),
      });
    });
    const webPage = await webContext.newPage();
    await firstThree(webPage, BASE + 'wells/',
      'intercepted staged site', watch(webPage, 'intercepted staged site'));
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
  console.error(error.stack || error.message || String(error));
  process.exitCode = 1;
});
