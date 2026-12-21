# Placement strategy examples for review

These are synthetic hypotheses, not measured outcomes or instructions to launch.
The original Ads Audit skill is unavailable, so this document is not integrated into
it. Before selecting any strategy, the product owner must review current provider,
store and applicable legal requirements, consent and accessibility; approve a test
plan and rollback; and separately authorize any production change. No example below
asserts a policy pass or predicts revenue. Use test ads for functional checks.

## Shared measurement contract

For each candidate, record a redacted placement ID, product/build and environment,
user eligibility and entitlements, platform, device/viewport, screen state, consent,
country, provider, period and evidence source. Establish a control and compare like
populations and windows. Inspect normal, loading, offline, no-fill and error states,
including whether an ad slot reserves space or shifts controls. Use viewport geometry
as a descriptive snapshot, not proof of safe interaction. Capture task completion,
accidental-interaction reports, retention and performance alongside monetization;
predefine events, denominators, attribution, missing-data handling, sample size,
minimum meaningful effect, guardrails and decision owner. A missing metric is
UNKNOWN, not a pass. Guardrails and rollback are defined before exposure, with
immediate human review of verified entitlement, privacy or policy problems. Follow
[EXPERIMENT.md](EXPERIMENT.md); its thresholds are unapproved examples.

The metrics below use definitions in [REVENUE.md](REVENUE.md): same currency,
provider, window and population for each ratio, and no inferred conversion between
ad and affiliate revenue. Page RPM = page ad revenue / page views × 1,000; ad ARPDAU
= daily ad revenue / daily active users; affiliate EPC = attributed affiliate revenue
/ attributed outbound clicks. Define whether a click is unique, the attribution
window, refunds, consent and source before comparing values. Those ratios describe
observed history, not predicted uplift or profit. Prototype rejects negative monetary
inputs; reconcile adjustments and refunds upstream instead of hiding them.

## 1. Content website: article placement

- **Placement and baseline:** an in-article ad slot on a synthetic article page;
  compare its current position with a candidate farther from navigation and links.
- **Hypothesis:** moving the slot may reduce unintended interaction without materially
  reducing article completion; ad visibility and page RPM may rise or fall.
- **Measure:** for each randomized eligible page-viewer, record article completion
  (defined scroll/read event), unintended-interaction reports per 1,000 eligible
  sessions and page RPM by page views. Review viewable/measurable impressions,
  layout shift and overlap of supplied ad/control rectangles by viewport and state.
  Count page views and impressions separately; do not multiply RPM by impressions.
- **Decision:** compare task and monetization outcomes with approved thresholds;
  keep the control if evidence is insufficient or guardrails fail. Missing no-fill or
  small-screen evidence remains UNKNOWN.

## 2. Utility app: result screen

- **Placement and baseline:** a banner on a synthetic result screen; compare the
  existing slot with a reserved slot away from the primary copy/share control.
- **Hypothesis:** reserving space may reduce layout movement and accidental taps,
  but could consume useful screen space and reduce task completion or viewability.
- **Measure:** result-to-copy/share completion per eligible user, interaction error
  reports per 1,000 eligible sessions, crash-free sessions, startup/result latency,
  viewability and daily ad ARPDAU. Compare same app version, platform and consent
  population. Observe the screen at loading, offline, no-fill and ad refresh using
  test ads; capture timestamps and viewport dimensions.
- **Decision:** a geometry overlap is a review signal, not proof of a misclick.
  Verify actual interaction and accessibility; roll back an approved candidate if
  predefined guardrails fail.

## 3. Free/Pro app: entitlement-aware placement

- **Placement and baseline:** a Free-only result-screen ad slot, compared with a
  candidate Free-only placement. The Pro experience has no ad exposure when that is
  the product's entitlement promise; the promise must be confirmed by its owner.
- **Hypothesis:** a Free placement adjustment may change Free revenue and task
  completion, while Pro entitlement behavior should remain unchanged.
- **Measure:** randomize eligible Free users; measure task completion and daily Free
  ad revenue / daily active Free users, plus Pro conversion within a defined window.
  Separately test Free, active Pro, expired entitlement and consent states, including
  request logs and rendered test ads; a missing visual slot does not prove no request.
  D1/D7/D30 retention must use cohorts mature enough for each window.
- **Decision:** any verified unauthorized Pro request or display triggers human
  incident response and disabling the variant where authorized. Do not call Pro safe
  solely because a sample displayed no ads.

## 4. Affiliate content: contextual link

- **Placement and baseline:** a clearly identified affiliate link in a synthetic
  product comparison; compare its current position with a contextually relevant
  position away from the primary navigation. Actual disclosures and link handling
  require jurisdiction- and partner-specific review.
- **Hypothesis:** clearer context may improve informed engagement, but could reduce
  outbound clicks or change conversion quality; no direction is assumed.
- **Measure:** disclosure visibility and comprehension from a reviewed usability
  test; attributed outbound clicks per eligible article session; affiliate EPC; and
  attributed conversions per outbound click, all under a fixed attribution window.
  Reconcile returned, reversed or unpaid commissions separately and avoid collecting
  personal or sensitive user data in shared examples.
- **Decision:** compare engagement, comprehension and reconciled earnings together;
  do not optimize clicks at the expense of disclosure or task quality. A zero-click
  denominator is undefined, not zero EPC or a policy pass.

## Reproduction and handoff

Reviewers can run the synthetic examples from the repository root:

```sh
python resources/prototypes/ads-audit/revenue_metrics.py tests/fixtures/revenue/synthetic-day.json
python resources/prototypes/ads-audit/viewport_geometry.py tests/fixtures/viewport/synthetic-mobile.json
python resources/prototypes/ads-audit/binary_sample_size.py tests/fixtures/experiments/synthetic-assumptions.json
```

Expected synthetic results: page RPM USD 2.000000 and ad ARPDAU USD 0.060000;
viewport coverage 21.000000% with assessment NOT_ASSESSED; 6,039 analyzable
users per arm and 6,710 enrolled per arm after loss allowance. These commands
exercise separate example inputs, not the four products above and not an actual A/B test. Record commit, environment, commands, expected and actual
results, and redacted evidence. Antigravity must independently repeat against the
same version, report PASS/FAIL or NOT RUN and return defects for rework. Human
acceptance remains outstanding; no experiment, production configuration, tracker
update or publication is performed by this document.
