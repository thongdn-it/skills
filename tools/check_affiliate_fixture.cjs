// Optional browser exercise. Set PLAYWRIGHT_CORE_PATH and CHROME_EXECUTABLE
// to an installed playwright-core package and Chrome executable.
const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const { chromium } = require(process.env.PLAYWRIGHT_CORE_PATH || "playwright-core");
const fixtures = path.join(__dirname, "../tests/fixtures");
const html = fs.readFileSync(path.join(fixtures, "affiliate-review.html"), "utf8");
const evidence = JSON.parse(fs.readFileSync(
  path.join(fixtures, "affiliate-review-evidence.json"), "utf8"
));

async function main() {
  const browser = await chromium.launch({
    headless: true,
    ...(process.env.CHROME_EXECUTABLE ? { executablePath: process.env.CHROME_EXECUTABLE } : {}),
  });
  const results = [];
  try {
    for (const width of [1280, 390]) {
      const context = await browser.newContext({ viewport: { width, height: 900 } });
      await context.route("**/*", async (route) => {
        const url = route.request().url();
        if (url === "https://fixture.test/") {
          return route.fulfill({ contentType: "text/html", body: html });
        }
        if (url === "https://affiliate.test/go/valid") {
          return route.fulfill({ status: 302, headers: { location: "https://merchant.test/product" } });
        }
        if (url === "https://affiliate.test/go/mismatch") {
          return route.fulfill({ status: 302, headers: { location: "https://merchant.test/other" } });
        }
        if (url.startsWith("https://merchant.test/")) {
          return route.fulfill({ contentType: "text/plain", body: "Synthetic destination" });
        }
        return route.abort();
      });
      const page = await context.newPage();
      await page.goto("https://fixture.test/");
      assert.equal(await page.locator("#clear .disclosure").isVisible(), true);
      assert.equal(await page.locator("#clear .disclosure").textContent(),
        "Ad · We earn a commission from this link.");
      assert.equal(await page.locator("#hidden .disclosure").isVisible(), false);
      await page.locator("#hidden summary").click();
      assert.equal(await page.locator("#hidden .disclosure").isVisible(), true);
      assert.equal(await page.locator("#owned .disclosure").textContent(), "Our own product");
      assert.equal(await page.locator("#clear .price").textContent(), evidence.offers.clear.price);
      assert.equal(await page.locator("#clear .claim").textContent(), evidence.offers.clear.claim);
      assert.equal(await page.locator("#stale .price").textContent(), evidence.offers.stale.price);
      assert.equal(await page.locator("#stale .claim").textContent(), evidence.offers.stale.claim);
      assert.ok(evidence.offers.clear.claim_source);
      assert.ok(evidence.offers.stale.valid_through < evidence.as_of);
      assert.equal(evidence.offers.stale.claim_source, null);
      assert.equal(evidence.commission_events[0].amount, null);
      const settled = evidence.commission_events.filter((e) => e.kind !== "click");
      assert.ok(settled.every((e) => e.currency === "USD"));
      assert.equal(settled.reduce((sum, e) => sum + Number(e.amount), 0), 0);
      await page.locator("#clear a").click();
      await page.waitForURL(evidence.offers.clear.destination);
      await page.goto("https://fixture.test/");
      await page.locator("#hidden a").click();
      await page.waitForURL("https://merchant.test/other");
      assert.notEqual(page.url(), evidence.offers.clear.destination);
      results.push({ width, disclosure: "observed", stale_offer: "flagged",
        commission: "synthetic_reversal", redirect: "mismatch_observed" });
      await context.close();
    }
  } finally {
    await browser.close();
  }
  console.log(JSON.stringify({ results, compliance: "NOT_ASSESSED" }, null, 2));
}

main().catch((error) => { console.error(error); process.exitCode = 1; });
