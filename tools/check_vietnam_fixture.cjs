// Exercise only a local, fictional fixture. No legal verdict or live ads.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require("playwright-core");
const html = fs.readFileSync(path.join(__dirname, "../tests/fixtures/vietnam-review.html"), "utf8");

async function main() {
  const browser = await chromium.launch({
    headless: true,
    ...(process.env.CHROME_EXECUTABLE ? { executablePath: process.env.CHROME_EXECUTABLE } : {}),
  });
  const results = [];
  try {
    for (const width of [1280, 390]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", (route) => route.abort());
      const start = new Date("2026-12-21T00:00:00Z");
      await page.clock.install({ time: start });
      await page.clock.pauseAt(new Date(start.getTime() + 1000));
      await page.setContent(html);
      const mount = (mode) => page.evaluate((m) => window.mount(m), mode);
      const overlay = page.locator("#overlay");
      const close = page.locator("#close");
      const slot = page.locator("#slot");
      const slotBefore = await slot.boundingBox();
      await page.evaluate(() => window.scrollTo(0, 100));
      const slotAfter = await slot.boundingBox();
      assert.ok(slotBefore && slotAfter && slotBefore.y > slotAfter.y);
      await page.evaluate(() => window.scrollTo(0, 0));
      await mount("static");
      const box = await overlay.boundingBox();
      const content = await page.locator("#content").boundingBox();
      assert.ok(box && content && box.y < content.y + content.height && box.y >= content.y);
      assert.equal(await close.isEnabled(), true);
      await close.click();
      assert.equal(await overlay.isVisible(), false);
      await mount("video");
      assert.equal(await close.isEnabled(), false);
      await page.clock.fastForward(4999);
      assert.equal(await close.isEnabled(), false);
      await page.clock.fastForward(1);
      assert.equal(await close.isEnabled(), true);
      await close.click();
      assert.equal(await overlay.isVisible(), false);
      await mount("fake");
      await close.click();
      assert.equal(await overlay.isVisible(), true);
      await mount("report");
      await page.locator("#report").click();
      assert.equal(await page.locator("#feedback").textContent(), "Report handled and result shown");
      await page.locator("#decline").click();
      assert.equal(await overlay.isVisible(), false);
      await mount("no-feedback");
      await page.locator("#report").click();
      assert.equal(await page.locator("#feedback").textContent(), "Report received");
      assert.notEqual(await page.locator("#feedback").textContent(), "Report handled and result shown");
      await mount("landing");
      await page.locator("#landing").click();
      assert.ok(page.url().endsWith("#expected"));
      await mount("redirect");
      await page.locator("#landing").click();
      assert.ok(page.url().endsWith("#unexpected"));
      results.push({ width, static: "immediate", video: "5s_boundary", fake: "detected",
        report: "observed", landing: "mismatch_detected" });
      await page.close();
    }
  } finally {
    await browser.close();
  }
  console.log(JSON.stringify({ results, compliance: "NOT_ASSESSED" }, null, 2));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
