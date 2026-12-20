/* Run only against this synthetic local fixture; requires externally installed playwright-core. */
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright-core');
const fs = require('node:fs');
const http = require('node:http');
const path = require('node:path');

const html = fs.readFileSync(path.join(__dirname, 'fixtures/performance/index.html'));
const chrome = process.env.CHROME_EXECUTABLE;
if (!chrome) throw new Error('Set CHROME_EXECUTABLE to a local Chromium executable');

(async () => {
  const server = http.createServer((req, res) => {
    if (req.url === '/') {
      res.writeHead(200, { 'Content-Type': 'text/html; charset=utf-8', 'Cache-Control': 'no-store' });
      res.end(html);
    } else {
      res.writeHead(404); res.end();
    }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  let browser;
  try {
    browser = await chromium.launch({ executablePath: chrome, headless: true });
    const results = [];
    for (const scenario of ['filled', 'slow', 'offline', 'no-fill']) {
      const context = await browser.newContext();
      const page = await context.newPage();
      const pending = [];
      await page.route('**/synthetic-slot', route => {
        const request = (async () => {
          if (scenario === 'slow') await new Promise(resolve => setTimeout(resolve, 3000));
          if (scenario === 'offline') return route.abort('internetdisconnected');
          return route.fulfill({ status: scenario === 'no-fill' ? 204 : 200, body: '' });
        })();
        pending.push(request);
        return request;
      });
      await page.addInitScript(() => {
        window.fixturePerf = { layoutShiftSum: 0, provisionalLcpMs: null };
        new PerformanceObserver(list => {
          for (const entry of list.getEntries()) if (!entry.hadRecentInput) window.fixturePerf.layoutShiftSum += entry.value;
        }).observe({ type: 'layout-shift', buffered: true });
        new PerformanceObserver(list => {
          const entries = list.getEntries();
          if (entries.length) window.fixturePerf.provisionalLcpMs = entries[entries.length - 1].startTime;
        }).observe({ type: 'largest-contentful-paint', buffered: true });
      });
      await page.goto(`http://127.0.0.1:${server.address().port}/`, { waitUntil: 'domcontentloaded' });
      await page.locator('#task').click({ timeout: 1500 });
      if (await page.locator('#result').textContent() !== 'Completed') throw new Error(`${scenario}: task blocked`);
      if (scenario === 'slow' && await page.locator('#slot').textContent() !== 'Loading placeholder') {
        throw new Error('slow: task was not tested while request was pending');
      }
      await Promise.all(pending);
      await page.waitForFunction(() => document.querySelector('#slot').textContent !== 'Loading placeholder');
      const expected = ['offline', 'no-fill'].includes(scenario) ? 'No placeholder available' : 'Synthetic placeholder loaded';
      if (await page.locator('#slot').textContent() !== expected) throw new Error(`${scenario}: unexpected slot state`);
      const metrics = await page.evaluate(() => window.fixturePerf);
      results.push({ scenario, task: 'completed', slot: expected, ...metrics,
        inpMs: null, inpReason: 'NOT_MEASURED: single synthetic interaction is not representative' });
      await context.close();
    }
    console.log(JSON.stringify({ browserVersion: browser.version(), results }, null, 2));
  } finally {
    if (browser) await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
