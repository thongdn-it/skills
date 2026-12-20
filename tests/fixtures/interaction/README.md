# Synthetic interaction fixture

`index.html` is a local demonstration, with a restrictive CSP and no external
scripts, assets, real ad IDs, ad network calls or real redirects. Its placeholder
and deliberately fake close control exist only to test recognition. Do not deploy
it or treat it as a production UI. The fixture does not use an actual ad SDK.

## Manual browser scenarios (NOT RUN until observed)

Open the local file in an authorized browser and record browser/version, operating
system, viewport, candidate commit and observed results. Do not use real ads.

1. Click **Fake close**: the placeholder remains visible. Click **Close placeholder**:
   the placeholder disappears. The first result is a deliberately misleading control.
2. Click **Insert synthetic slot**: the primary target moves downward and the fixture
   reports the measured offset. Record before/after coordinates and viewport.
3. Click **Simulate ad tap**: the status says no destination was opened. This is a
   stub, not an actual redirect or a test of a redirect chain.
4. Click **Open interruption**: verify the dialog blocks the primary task; dismiss it,
   then complete the task. Record actual pointer and keyboard behavior separately.
5. Select **Pro**: the synthetic placeholder is hidden. Select **Free**: it returns.
   This tests presentation only, not network requests or SDK initialization.

The optional command `node --test tests/test_interaction_fixture.cjs` tests the same
handlers against a simulated DOM. It does not render CSS, execute a real modal focus
trap, measure an actual viewport, detect network activity in a browser or prove
accessibility. The Python safety test verifies the fixture's declared CSP and lack of
external resource tags; it is not a comprehensive security review. Independent
review, real host/device tests, layout movement, redirects, actual Pro entitlements
and the original Ads Audit integration remain unverified.
