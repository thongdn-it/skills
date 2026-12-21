# Ads Audit 1.1.0

This release expands the Ads Audit skill's policy, UX and revenue review tools.

## Changes

- Expanded policy references and synthetic cases for Vietnam, the EU, UK, Switzerland, US and ad networks.
- Added consent lifecycle, responsive placement, script and reporting checks.
- Added realized LTV for complete observed cohorts and rejected duplicate JSON keys.
- Hardened scoped patches and bounded static scans, including special files.
- Improved host installation, activation and troubleshooting guidance.

## Verification

The approved integration candidate passed 561 tests and 13 subtests in an
independent Antigravity run. [PR #12](https://github.com/thongdn-it/skills/pull/12)
and its [CI](https://github.com/thongdn-it/skills/actions/runs/50847089214)
record the integration evidence. Release-specific checks and installation
verification are recorded with the GitHub release.

Static hints and synthetic tests do not establish legal compliance, live ad
delivery or actual revenue. Verify product-specific behavior and applicable
policies with the appropriate reviewers.

## Install

```sh
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0 --skill ads-audit -a codex
```

Other hosts and usage examples are in the [Ads Audit guide](../skills/ads-audit/README.md).
