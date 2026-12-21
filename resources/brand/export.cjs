/* Requires a local playwright-core and Chromium; writes only this draft directory. */
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright-core');
const { pathToFileURL } = require('node:url');
const path = require('node:path');
const fs = require('node:fs/promises');
const dir = __dirname;
if (!process.env.CHROME_EXECUTABLE) throw new Error('Set CHROME_EXECUTABLE');
(async () => {
  const browser = await chromium.launch({ executablePath: process.env.CHROME_EXECUTABLE, headless: true });
  try {
    const page = await browser.newPage({ viewport: { width: 1280, height: 640 }, deviceScaleFactor: 1 });
    if (!process.argv.includes('--icons-only') && !process.argv.includes('--dark-icons-only')) {
      await page.goto(pathToFileURL(path.join(dir, 'preview.html')).href);
      for (const n of ['one', 'two', 'three']) {
        await page.locator('#' + n).screenshot({ path: path.join(dir, `social-${n}.png`) });
      }
      await page.setViewportSize({ width: 1500, height: 500 });
      await page.addStyleTag({ content: '#one{width:1500px;height:500px} #one .line{top:55px} #one .brand{top:80px} #one .eyebrow{top:185px} #one .headline{top:218px;font-size:76px} #one .sub{bottom:40px} #one .index{bottom:45px} #one .shapes{top:110px;right:150px}' });
      await page.locator('#one').screenshot({ path: path.join(dir, 'banner-1500x500.png') });
    }
    const standard = [
      ['wordmark', 500, 96], ['wordmark-dark', 500, 96],
      ['mark', 512, 512], ['icon-taskrudder', 512, 512], ['icon-ads-audit', 512, 512],
    ].map(([name, width, height]) => ({ name, source: name, width, height, color: '#141414' }));
    const dark = ['mark', 'icon-taskrudder', 'icon-ads-audit'].map(source => ({
      name: source + '-dark', source, width: 512, height: 512, color: '#f6f6f1'
    }));
    const exports = process.argv.includes('--dark-icons-only') ? dark : [...standard, ...dark];
    for (const { name, source, width, height, color } of exports) {
      await page.setViewportSize({ width, height });
      const svg = await fs.readFile(path.join(dir, source + '.svg'), 'utf8');
      await page.setContent('<style>html,body{margin:0;padding:0}svg{display:block;width:100vw;height:100vh;color:' + color + '}</style>' + svg);
      await page.evaluate(() => document.fonts.ready);
      await page.screenshot({ path: path.join(dir, name + '.png'), omitBackground: true });
    }
  } finally { await browser.close(); }
})().catch(error => { console.error(error); process.exitCode = 1; });
