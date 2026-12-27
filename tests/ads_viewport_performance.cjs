/* Synthetic local comparison. Requires playwright-core and CHROME_EXECUTABLE. */
const { chromium } = require('playwright-core');
const http = require('node:http');
const fs = require('node:fs');
const path = require('node:path');

const slot = fs.readFileSync(path.join(__dirname, '../skills/ads-audit/assets/templates/web/slot.mjs'));
const html = `<!doctype html><html><head><meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{font:18px system-ui;margin:20px} h1{font-size:36px} aside{box-sizing:border-box}
.creative{height:200px;background:#ddd} button{padding:14px}</style></head><body>
<h1>Practice questions</h1><p>Choose a lesson to continue your learning session.</p>
<div id="slot"></div><button>Continue lesson</button><p>Primary task remains available.</p>
<script type="module">
import { mountSlot } from '/slot.mjs';
const host = document.querySelector('#slot');
const load = async node => {
  await new Promise(resolve => setTimeout(resolve, 350));
  const creative = document.createElement('div');
  creative.className = 'creative'; creative.textContent = 'Synthetic ad';
  node.append(creative); window.loaded = true;
  return () => creative.remove();
};
if (new URL(location.href).searchParams.get('mode') === 'reserved') {
  mountSlot(host, { allowed: () => true, reserveHeight: 200, load });
} else {
  setTimeout(async () => {
    const node = document.createElement('aside'); host.append(node);
    await load(node);
  }, 0);
}
</script></body></html>`;

async function main() {
  if (!process.env.CHROME_EXECUTABLE) throw new Error('Set CHROME_EXECUTABLE');
  const server = http.createServer((req, res) => {
    if (req.url === '/slot.mjs') {
      res.writeHead(200, { 'Content-Type': 'text/javascript' }); res.end(slot);
    } else {
      const reserved = new URL(req.url, 'http://localhost').searchParams.get('mode') === 'reserved';
      const page = reserved ? html.replace('</head>', '<style>#slot{min-height:200px}</style></head>') : html;
      res.writeHead(200, { 'Content-Type': 'text/html', 'Cache-Control': 'no-store' }); res.end(page);
    }
  });
  await new Promise(resolve => server.listen(0, '127.0.0.1', resolve));
  let browser;
  try {
    browser = await chromium.launch({ executablePath: process.env.CHROME_EXECUTABLE });
    const results = [];
    for (const viewport of [{ width: 375, height: 812 }, { width: 1280, height: 800 }]) {
      for (let run = 0; run < 5; run++) {
        for (const mode of ['unreserved', 'reserved']) {
          const page = await browser.newPage({ viewport });
          await page.addInitScript(() => {
            let start = 0, last = 0, session = 0, cls = 0, lcp = null;
            new PerformanceObserver(list => {
              for (const e of list.getEntries()) {
                if (e.hadRecentInput) continue;
                if (session && e.startTime - last < 1000 && e.startTime - start < 5000) session += e.value;
                else { start = e.startTime; session = e.value; }
                last = e.startTime; cls = Math.max(cls, session);
              }
            }).observe({ type: 'layout-shift', buffered: true });
            new PerformanceObserver(list => {
              const entries = list.getEntries();
              if (entries.length) lcp = entries[entries.length - 1].startTime;
            }).observe({ type: 'largest-contentful-paint', buffered: true });
            window.readMetrics = () => ({ cls, lcpMs: lcp });
          });
          await page.goto(`http://127.0.0.1:${server.address().port}/?mode=${mode}`);
          await page.waitForFunction(() => window.loaded === true);
          await page.waitForTimeout(200);
          results.push({ viewport, run, mode, ...await page.evaluate(() => window.readMetrics()) });
          await page.close();
        }
      }
    }
    console.log(JSON.stringify({ browser: browser.version(), results }, null, 2));
  } finally {
    if (browser) await browser.close();
    await new Promise(resolve => server.close(resolve));
  }
}
main().catch(error => { console.error(error); process.exitCode = 1; });
