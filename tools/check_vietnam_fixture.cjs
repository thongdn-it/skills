// Exercise only a local, fictional fixture. No legal verdict or live ads.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const { chromium } = require(process.env.PLAYWRIGHT_CORE_PATH || "playwright-core");
const html = fs.readFileSync(path.join(__dirname, "../tests/fixtures/vietnam-review.html"), "utf8");

async function main() {
  const server = http.createServer((request, response) => {
    if (request.url === "/") {
      response.writeHead(200, { "content-type": "text/html; charset=utf-8" });
      return response.end(html);
    }
    if (request.url === "/go/valid" || request.url === "/go/mismatch") {
      response.writeHead(302, {
        location: request.url === "/go/valid" ? "/destination/expected" : "/destination/other",
      });
      return response.end();
    }
    if (["/destination/expected", "/destination/other"].includes(request.url)) {
      response.writeHead(200, { "content-type": "text/plain" });
      return response.end("Synthetic destination");
    }
    response.writeHead(404);
    response.end();
  });
  await new Promise((resolve, reject) => {
    server.once("error", reject);
    server.listen(0, "127.0.0.1", resolve);
  });
  const base = "http://127.0.0.1:" + server.address().port;
  let browser;
  const results = [];
  try {
    browser = await chromium.launch({
      headless: true,
      ...(process.env.CHROME_EXECUTABLE ? { executablePath: process.env.CHROME_EXECUTABLE } : {}),
    });
    for (const width of [1280, 390]) {
      const page = await browser.newPage({ viewport: { width, height: 900 } });
      await page.route("**/*", (route) => route.request().url().startsWith(base + "/")
        ? route.continue() : route.abort());
      const redirects = [];
      page.on("response", (response) => {
        if (response.url().startsWith(base + "/go/")) {
          redirects.push({ status: response.status(), location: response.headers().location });
        }
      });
      const start = new Date("2026-12-21T00:00:00Z");
      await page.clock.install({ time: start });
      await page.clock.pauseAt(new Date(start.getTime() + 1000));
      await page.goto(base + "/");
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
      const mount = (mode) => page.evaluate(({ mode, base }) => window.mount(mode, base), { mode, base });
      const overlay = page.locator("#overlay");
      const close = page.locator("#close");
      const slot = page.locator("#slot");
      const slotBefore = await slot.boundingBox();
      await page.evaluate(() => window.scrollTo(0, 100));
      const slotAfter = await slot.boundingBox();
      assert.ok(slotBefore && slotAfter && slotBefore.y > slotAfter.y);
      await page.evaluate(() => window.scrollTo(0, 0));
      await mount("static");
      assert.ok(await page.evaluate(() => document.documentElement.scrollWidth <= window.innerWidth));
      const box = await overlay.boundingBox();
      const content = await page.locator("#content").boundingBox();
      assert.ok(box && content && box.y < content.y + content.height && box.y >= content.y);
      assert.equal(await close.isEnabled(), true);
      await close.click();
      assert.equal(await overlay.isVisible(), false);
      await mount("late-video");
      await page.clock.fastForward(5000);
      assert.equal(await close.isEnabled(), false);
      await page.clock.fastForward(1);
      assert.equal(await close.isEnabled(), true);
      await mount("delayed-static");
      assert.equal(await close.isEnabled(), false);
      await page.clock.fastForward(1);
      assert.equal(await close.isEnabled(), true);
      await mount("two-tap");
      await close.click();
      assert.equal(await overlay.isVisible(), true);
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
      await page.waitForURL(base + "/destination/expected");
      assert.ok(redirects.some((r) => r.status === 302 && r.location === "/destination/expected"));
      await page.goto(base + "/");
      await mount("redirect");
      await page.locator("#landing").click();
      await page.waitForURL(base + "/destination/other");
      assert.ok(redirects.some((r) => r.status === 302 && r.location === "/destination/other"));
      results.push({ width, static: "immediate", video: "5s_boundary", fake: "detected",
        report: "observed", landing: "mismatch_detected" });
      await page.close();
    }
  } finally {
    if (browser) await browser.close();
    await new Promise((resolve) => server.close(resolve));
  }
  console.log(JSON.stringify({ results, compliance: "NOT_ASSESSED" }, null, 2));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
