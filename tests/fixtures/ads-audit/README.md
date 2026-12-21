# Synthetic ad-audit fixtures

These are static source snippets, not runnable applications. Do not install their
dependencies, build them, invoke real SDKs, make network requests or use real ad
identifiers. Package versions and placement IDs are deliberately invalid test
placeholders. There is no real traffic, account, creative or telemetry.

`expectations.json` records source-level signals and file/line evidence. `UNKNOWN`
runtime means these snippets cannot show whether an ad was displayed, a flag was
true for a user, consent was valid or an app complied with policy. The clean fixture
uses an ordinary `address` identifier to catch substring-based false positives. The
adapter case indicates a dependency, not proof that a transitive SDK is present or
loaded. The React Native case describes a possible config gate, not a verified
Remote Config service. Absence of an expected static signal is scoped to the listed
fixture files, not to a production build or an entire ad ecosystem.

After ADS-05 exists, connect the scanner to these fixtures in an isolated test,
normalize its evidence to the expected kinds, and report false positives and false
negatives per group. Do not claim scanner coverage from validating this answer key.
The set is illustrative: it does not cover every framework, mediation stack, build
variant, indirect dependency or runtime configuration.
