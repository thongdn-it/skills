# Advertising network review draft

Source review: 2026-12-21. This is a source-linked checklist, not an automated
compliance decision or a review of a specific account. Product terms, applicable
law, formats, account features, regions and policies may change. Verify source
versions and actual configuration with the authorized owner and a qualified
reviewer. Unknown or inaccessible settings are UNKNOWN. Do not change ad code,
dashboard settings or production from this document.

## Separate product rules and evidence

| Topic | Source and scope | Evidence needed |
| --- | --- | --- |
| AdSense refresh | [AdSense placement policies](https://support.google.com/adsense/answer/1346295?hl=en) address automatic refresh without a user request. Do not infer the Ad Manager or AdMob rules apply unchanged to AdSense. | Capture trigger and actual slot/page reload behavior, product and demand path, including fallback; compare with the current policy and its context. |
| AdMob refresh | [AdMob banner refresh](https://support.google.com/admob/answer/3245199?hl=en) describes banner-unit automatic refresh settings, including an optimized option, a custom range and disabling it. This is not permission to refresh every format or artificially generate requests. | Review per-unit configuration, SDK and code-driven reloads, format, lifecycle, visibility and observed intervals. Do not assume dashboard and code settings agree. |
| Google Ad Manager refresh | [GAM refresh declarations](https://support.google.com/admanager/answer/6286179?hl=en) separates trigger types, intervals, inventory declarations and demand sources. In particular, AdSense demand through GAM remains subject to AdSense rules; declarations alone do not implement or authorize refresh behavior. | Determine network/product eligibility, demand path, targeted units, trigger/interval declarations and observed behavior. Inspect direct and fallback demand independently; use current policy's precise thresholds and exceptions. |
| Accidental or invalid clicks | [AdMob implementation guidance](https://support.google.com/admob/answer/10094971?hl=en) discusses placements near navigation and the Confirmed Click mechanism; [AdSense placement policies](https://support.google.com/adsense/answer/1346295?hl=en) covers its own placements. | Review screenshots and test-ad interactions across viewport, loading, layout shift, closable UI and overlapping controls. Confirmed Click is not an assurance of safety; never click live ads as a test. |
| CMP and UMP | [Google CMP requirements](https://support.google.com/admob/answer/13554020) describe certified CMP/TCF expectations for publisher products and regions, including personalized ads; [Android UMP guidance](https://developers.google.com/admob/android/privacy?hl=en) describes current-session update, form and `canRequestAds` flow. [Google's consent status reference](https://developers.google.com/admob/android/reference/privacy/com/google/android/ump/ConsentInformation.ConsentStatus) leaves personalized versus non-personalized undefined for `OBTAINED`. | Identify CMP, certification, versions, regions, partners and declared choices; test request timing, deny/withdraw, error and returning-user cases using test devices and test ads. `canRequestAds`, `OBTAINED` and `NOT_REQUIRED` do not establish consent to every purpose or vendor. Verify purpose and vendor choices and consent-mode defaults before enabling personalization. Do not treat Google UMP as the only possible CMP. |
| ads.txt and app-ads.txt | [GAM authorized-seller FAQ](https://support.google.com/admanager/answer/9422067?hl=en) distinguishes seller records, crawler timing and redirect handling; [AdMob troubleshooting](https://support.google.com/admob/answer/9776740) ties app discovery to the store listing and developer website. | Compare domain, store listing, fetched file, seller ID and relationship with the owner-approved account record. Record HTTP response, redirect chain, crawler and last verification time; do not publish or modify files in a read-only audit. Syntax alone cannot prove authorization. |
| Adsterra | [Adsterra's publisher guide](https://adsterra.com/blog/guide-for-working-with-direct-links/) describes exclusions for a Smart Direct Link and contacting support; [publisher setup guide](https://adsterra.com/blog/set-up-publishers-dashboard/) describes a setting that allows all ad types. These are vendor materials, not proof of controls for every account, format, country or creative. | Inspect authorized account's actual filters, their scope, effective state, fallback paths and any support confirmation. Do not claim that a category block is comprehensive or that one product's defaults apply to another. |

## Risk categories and fallback test plan: NOT RUN

For each network, placement and mediation/fallback branch, inventory allowed and
blocked categories and map the provider's actual labels to the product's policy:
adult/18+, gambling, deceptive/scam offers, risky financial products and unintended
redirects. Some offerings may be lawful in one market and prohibited or unsuitable
in another; category names and available controls differ. If an explicit control,
classification, age/geo rule or inherited setting cannot be established, record
UNKNOWN and request owner/vendor review. Don't infer a category is blocked simply
because no sample appeared. Network moderation, filtering or a clean sample cannot
prove the absence of malicious or unsuitable creative.

Use authorized test inventory, test devices and provider-supported diagnostics.
Record product/build, unit alias, network and mediation order, no-fill/error fallback,
region, age/consent state, account setting snapshot and timestamp. Exercise no-fill,
network error and fallback selection; confirm the effective settings and choice
propagation for every downstream partner. Test a controlled synthetic redirect and
its expected destination in a safe environment; never intentionally visit a suspect
landing page or click live ads to probe it. Preserve redacted evidence and use the
provider's reporting process for suspicious creatives. A synthetic redirect cannot
prove the behavior of real ads or all redirect chains.

For each observation record source/provision and date, applicable facts, expected and
observed behavior, test method, reviewer and status PASS/FAIL/UNKNOWN/NOT RUN. PASS
applies only to a sufficiently observed specific case, not the entire account or
network. Real dashboards, CMP behavior, ad inventory and provider fallbacks
require authorized account evidence and remain unverified here.

## Synthetic network review cases

In the repository, run `python tools/evaluate_network_review_cases.py` and
`python -m pytest tests/test_network_review_cases.py`. The 82 cases exercise
AdMob, AdSense, GAM and Adsterra observations across primary, no-fill, error
and fallback branches. They cover adult, gambling, scam, high-risk finance
and redirect evidence. The reviewer supplies each branch's expected policy
and effective setting. A clean sample never proves a block. An observed
setting remains subject to delivery verification, and missing evidence stays
UNKNOWN. These cases do not query provider accounts or real ads.
