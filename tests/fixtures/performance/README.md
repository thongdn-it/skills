# Synthetic loading and no-fill fixture

This is a local browser harness, not Ads Audit, an ad SDK, a network outage test for
an entire app, or an actual product. It serves one synthetic page on an ephemeral
loopback port. Playwright intercepts only the placeholder request to simulate an
immediate fill, a three-second delay, a network failure or HTTP 204 no-fill. In all
four cases the test clicks the primary task and checks it completes; for slow fill it
also checks the click happens while the placeholder remains pending. It then checks
the final placeholder state. The fixture does not request or display real ads.

Install a reviewed `playwright-core` version in a disposable directory and provide
its absolute module path plus a local Chrome/Chromium executable. For example:

```sh
npm install --prefix /tmp/dev-539-browser --no-save --no-package-lock playwright-core@1.66.1
PLAYWRIGHT_MODULE=/tmp/dev-539-browser/node_modules/playwright-core \
CHROME_EXECUTABLE='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' \
node tests/performance_fixture.cjs
```

On 2026-12-21, Chrome headless 159.0.8154.112 and playwright-core 1.66.1 completed
all four cases. No claim is made about host browser UI, real-device performance,
real ad SDK behavior or a production app. The script records the sum of observed
layout-shift entries without recent input; **this is not the CLS session-window
metric**. `provisionalLcpMs` is merely the latest LCP candidate observed by the
time the fixture is sampled and may be null or incomplete. INP is NOT_MEASURED:
one synthetic click is not a representative interaction distribution. A single
run does not support a meaningful performance comparison or establish thresholds.
Startup, crash and ANR are not measured. Actual LCP/CLS/INP, native startup,
crash/ANR and accessible task behavior require comparable real builds, devices,
controlled network conditions, multiple samples and appropriate instrumentation.

## Reserved slot comparison

Run `CHROME_EXECUTABLE="/path/to/chrome" node tests/ads_viewport_performance.cjs`
from the repository root with `playwright-core` installed. This serves a
synthetic page using the Web slot template and compares delayed insertion
with space reserved in the initial HTML. It records five runs per mode at
375 × 812 and 1280 × 800. CLS uses the maximum layout-shift session window
with the 1-second gap and 5-second duration limits. The LCP value is the
latest candidate observed at the sampling cutoff. No user interaction occurs.

The local Chrome 159 run recorded median CLS of 0.0211 and 0.0098 for
unreserved mobile and desktop respectively, and 0 for both reserved cases.
Median observed LCP was 28 ms in all four groups. These results describe
the local synthetic fixture only. Measure the actual application under
representative conditions before drawing production conclusions.
