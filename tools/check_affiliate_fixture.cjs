// Browser exercise. Set PLAYWRIGHT_CORE_PATH and CHROME_EXECUTABLE
// to an installed playwright-core package and Chrome executable.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const http = require("node:http");
const path = require("node:path");
const { chromium } = require(process.env.PLAYWRIGHT_CORE_PATH || "playwright-core");
const fixtures = path.join(__dirname, "../tests/fixtures");
const html = fs.readFileSync(path.join(fixtures, "affiliate-review.html"), "utf8");
const evidence = JSON.parse(fs.readFileSync(
  path.join(fixtures, "affiliate-review-evidence.json"), "utf8"
));

function date(value) {
  assert.match(value, /^\d{4}-\d{2}-\d{2}$/);
  const parsed = new Date(value + "T00:00:00Z");
  assert.ok(!Number.isNaN(parsed.getTime()));
  assert.equal(parsed.toISOString().slice(0, 10), value);
  return parsed.getTime();
}

function checkCommission() {
  const { commission_events: events, attribution, as_of: asOf } = evidence;
  assert.equal(events.length, 3);
  assert.deepEqual(events.map((e) => e.kind), ["click", "confirmed", "reversed"]);
  assert.equal(events[0].amount_minor, null);
  assert.ok(Number.isSafeInteger(attribution.window_days) && attribution.window_days > 0);
  const start = date(attribution.start), end = date(attribution.end);
  assert.ok(start <= date(asOf) && date(asOf) <= end);
  for (const event of events) {
    assert.equal(event.offer, "clear");
    assert.equal(event.currency, "USD");
    assert.ok(date(event.at) >= start && date(event.at) <= date(asOf));
  }
  assert.ok(Number.isSafeInteger(events[1].amount_minor) && events[1].amount_minor > 0);
  assert.equal(events[2].amount_minor, -events[1].amount_minor);
  assert.ok(date(events[0].at) <= date(events[1].at));
  assert.ok(date(events[1].at) <= date(events[2].at));
  assert.ok(date(events[1].at) - date(events[0].at) <= attribution.window_days * 86400000);
}

async function main() {
  const server = http.createServer((request, response) => {
    const redirects = { "/go/valid": "/merchant/product", "/go/mismatch": "/merchant/other" };
    if (request.url === "/") {
      response.writeHead(200, { "content-type": "text/html; charset=utf-8" });
      return response.end(html);
    }
    if (redirects[request.url]) {
      response.writeHead(302, { location: redirects[request.url] });
      return response.end();
    }
    if (["/merchant/product", "/merchant/other"].includes(request.url)) {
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
    checkCommission();
    browser = await chromium.launch({
      headless: true,
      ...(process.env.CHROME_EXECUTABLE ? { executablePath: process.env.CHROME_EXECUTABLE } : {}),
    });
    for (const width of [1280, 390]) {
      const context = await browser.newContext({ viewport: { width, height: 900 } });
      await context.route("**/*", async (route) => {
        const url = route.request().url();
        if (url.startsWith(base + "/")) return route.continue();
        return route.abort();
      });
      const page = await context.newPage();
      const redirects = [];
      page.on("response", (response) => {
        if (response.url().startsWith(base + "/go/")) {
          redirects.push({ url: response.url(), status: response.status(),
            location: response.headers().location });
        }
      });
      await page.goto(base + "/");
      assert.equal(await page.locator("#clear .disclosure").isVisible(), true);
      assert.equal(await page.locator("#clear .disclosure").textContent(),
        "Ad · We earn a commission from this link.");
      assert.equal(await page.locator("#hidden .disclosure").isVisible(), false);
      await page.locator("#clear .disclosure").scrollIntoViewIfNeeded();
      const label = await page.locator("#clear .disclosure").boundingBox();
      const link = await page.locator("#clear a").boundingBox();
      assert.ok(label && link);
      assert.ok(label.y < link.y && link.y - (label.y + label.height) < 200);
      assert.ok(await page.locator("#clear").evaluate((card) =>
        Boolean(card.querySelector(".disclosure").compareDocumentPosition(card.querySelector("a"))
          & Node.DOCUMENT_POSITION_FOLLOWING)));
      assert.ok(await page.evaluate(() =>
        document.documentElement.scrollWidth <= window.innerWidth));
      await page.locator("#hidden summary").click();
      assert.equal(await page.locator("#hidden .disclosure").isVisible(), true);
      assert.equal(await page.locator("#owned .disclosure").textContent(), "Our own product");
      assert.equal(await page.locator("#owned .disclosure").isVisible(), true);
      assert.equal(await page.locator("#owned a").count(), 1);
      assert.equal(await page.locator("#footer-only .disclosure").count(), 0);
      assert.equal(await page.locator("#footer").isVisible(), true);
      assert.equal(await page.locator("#missing .price").count(), 0);
      assert.equal(await page.locator("#clear .price").textContent(), evidence.offers.clear.price);
      assert.equal(await page.locator("#clear .fees").textContent(), evidence.offers.clear.fees);
      assert.equal(await page.locator("#clear .claim").textContent(), evidence.offers.clear.claim);
      assert.equal(await page.locator("#clear time").isVisible(), true);
      assert.equal(await page.locator("#clear time").getAttribute("datetime"), evidence.offers.clear.valid_through);
      assert.equal(await page.locator("#clear time").textContent(), "Offer ends " + evidence.offers.clear.valid_through);
      assert.equal(await page.locator("#stale .price").textContent(), evidence.offers.stale.price);
      assert.equal(await page.locator("#stale .claim").textContent(), evidence.offers.stale.claim);
      assert.ok(evidence.offers.clear.claim_source);
      assert.ok(date(evidence.offers.clear.valid_through) >= date(evidence.as_of));
      assert.ok(date(evidence.offers.stale.valid_through) < date(evidence.as_of));
      assert.equal(evidence.offers.stale.claim_source, null);
      await page.locator("#clear a").click();
      await page.waitForURL(base + evidence.offers.clear.destination);
      assert.ok(redirects.some((r) => r.url === base + "/go/valid"
        && r.status === 302 && r.location === evidence.offers.clear.destination));
      await page.goto(base + "/");
      await page.locator("#hidden a").click();
      await page.waitForURL(base + "/merchant/other");
      assert.ok(redirects.some((r) => r.url === base + "/go/mismatch"
        && r.status === 302 && base + r.location === page.url()));
      assert.notEqual(page.url(), base + evidence.offers.hidden.destination);
      results.push({ width, disclosure: "observed", stale_offer: "flagged",
        commission: "synthetic_reversal", redirect: "mismatch_observed" });
      await context.close();
    }
  } finally {
    if (browser) await browser.close();
    await new Promise((resolve) => server.close(resolve));
  }
  console.log(JSON.stringify({ results, compliance: "NOT_ASSESSED" }, null, 2));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
