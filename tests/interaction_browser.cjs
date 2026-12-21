/* Headless browser test of synthetic local fixture, not a real ad or product. */
const { chromium } = require(process.env.PLAYWRIGHT_MODULE || 'playwright-core');
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const executablePath = process.env.CHROME_EXECUTABLE;
if (!executablePath) throw new Error('Set CHROME_EXECUTABLE to a local Chromium executable');

(async () => {
  const browser = await chromium.launch({ executablePath, headless: true });
  const results = [];
  try {
    for (const viewport of [{ width: 1280, height: 900 }, { width: 390, height: 844 }]) {
      const context = await browser.newContext({ viewport });
      const page = await context.newPage();
      const externalRequests = [];
      await context.route('**/*', route => {
        const url = route.request().url();
        if (url.startsWith('file:')) return route.continue();
        externalRequests.push(url);
        return route.abort();
      });
      const fixtureUrl = pathToFileURL(path.join(__dirname, 'fixtures/interaction/index.html')).href;
      await page.goto(fixtureUrl);
      await page.locator('#fake-close').click();
      assert.equal(await page.locator('#slot').isVisible(), true);
      await page.locator('#real-close').click();
      assert.equal(await page.locator('#slot').isHidden(), true);

      await page.locator('#shift').scrollIntoViewIfNeeded();
      const position = () => page.locator('#shift-target').evaluate(el => el.getBoundingClientRect().top + window.scrollY);
      const before = await position();
      await page.locator('#shift').click();
      const after = await position();
      assert.equal(after - before, 80);
      assert.equal(await page.locator('#shift-result').textContent(), 'Target moved 80 pixels');

      await page.locator('#redirect').click();
      assert.equal(await page.locator('#redirect-result').textContent(), 'Redirect simulated: no destination opened');
      assert.equal(page.url(), fixtureUrl);
      assert.equal(context.pages().length, 1);

      await page.locator('#open-dialog').click();
      assert.equal(await page.locator('#interruption').evaluate(element => element.matches(':modal')), true);
      let blocked = false;
      try {
        await page.locator('#primary').click({ timeout: 750 });
      } catch (error) {
        if (!error.message.includes('intercepts pointer events')) throw error;
        blocked = true;
      }
      assert.equal(blocked, true, 'modal must block pointer interaction with primary task');
      assert.equal(await page.locator('#task-result').textContent(), 'Task not completed');
      await page.locator('#dismiss-dialog').focus();
      await page.keyboard.press('Enter');
      assert.equal(await page.locator('#interruption').isVisible(), false);
      await page.locator('#primary').click();
      assert.equal(await page.locator('#task-result').textContent(), 'Synthetic task completed');

      await page.locator('#pro').click();
      assert.equal(await page.locator('#tier-ad').isHidden(), true);
      await page.locator('#free').click();
      assert.equal(await page.locator('#tier-ad').isVisible(), true);
      assert.deepEqual(externalRequests, []);
      results.push({ viewport, close: 'PASS', targetShiftPx: 80, redirectStub: 'PASS',
        modalPointerAndKeyboardDismiss: 'PASS', tierDisplay: 'PASS', externalRequests: 0 });
      await context.close();
    }
    console.log(JSON.stringify({ browserVersion: browser.version(), results }, null, 2));
  } finally {
    await browser.close();
  }
})().catch(error => { console.error(error); process.exitCode = 1; });
