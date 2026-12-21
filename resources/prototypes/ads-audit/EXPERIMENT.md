# Synthetic A/B design and rollback draft

This is an illustrative design, not an approval, recommendation to launch, or
measurement of real users. Values below are invented for a test case and must be
replaced, reviewed and approved for the actual product. Nothing here starts an
experiment, changes Remote Config, requests ads, deploys or modifies production.

## Hypothesis and population

For eligible Free users, compare the current placement (control) with a proposed
placement adjustment (variant). Randomize eligible users 1:1, keep assignment stable
across sessions, and document device, country, consent, version, eligibility,
exclusions and contamination. Do not expose Pro or users who opted out to advertising
that their entitlement or consent disallows. Monitor entitlement mismatches separately;
absence of a UI placement alone does not prove no network request was made.

Illustrative primary endpoint: proportion completing a defined core task within a
predefined time window, per randomized eligible user. Define the event, window,
denominator, missing events and intention-to-treat analysis before enrollment.
Secondary descriptive endpoints: ad revenue per daily active Free user, eCPM,
viewability and ad exposure; specify currency, provider, time window and attribution.
A rise in revenue alone is not a release decision. Do not treat missing revenue,
consent or events as zero or infer a policy PASS.

## Example sample-size calculation

```sh
python resources/prototypes/ads-audit/binary_sample_size.py tests/fixtures/experiments/synthetic-assumptions.json
```

The example assumes baseline task completion 0.80, variant 0.82, two-sided alpha
0.05, power 0.80, equal arms and 10% loss: **6,039 analyzable users per arm** and
**6,710 enrolled per arm** after the loss allowance. This is a normal approximation
for two independent proportions and a two-sided difference test, not a
non-inferiority design, sequential design, clustered test, continuous-revenue power
calculation or guaranteed power. The input must be based on real pre-experiment
estimates and a meaningful minimum effect; expert review is needed for variance,
cluster effects, repeated users, multiple metrics, skew and feasibility. For the
formula and an illustrative numerical check see [NSW Health's research lecture](https://nnswlhd.health.nsw.gov.au/sites/default/files/inline-files/Research-introduction_Lecture-2.pdf#page=15).

## Illustrative guardrails: NOT APPROVED

These thresholds are placeholders to exercise the decision process, not suggested
safe limits. Define and approve product-specific thresholds, observation windows,
minimum data, uncertainty treatment, event quality and responsible owner before any
experiment. Calculate absolute differences in percentage points on comparable
eligible users and matured cohorts. A missing/immature metric is **UNKNOWN**, not a
pass; investigate or stop rather than assume safety.

| Metric | Example stop/review signal relative to control | Measurement condition |
| --- | --- | --- |
| Task completion | Drop greater than 2 percentage points | Defined task, same observation window |
| D1 retention | Drop greater than 2 percentage points | Cohorts old enough for D1 |
| D7 retention | Drop greater than 1.5 percentage points | Cohorts old enough for D7 |
| D30 retention | Drop greater than 1 percentage point | Cohorts old enough for D30 |
| Pro conversion | Drop greater than 1 percentage point | Same eligible population and attribution window |
| Pro ad exposure | Any verified unauthorized ad request or display | Validate entitlement and consent with test ads |

A critical confirmed entitlement, privacy or policy issue calls for immediate human
incident response and disabling the variant where authorized. Predefine a separate,
statistically valid monitoring and stopping design: repeated significance checks and
multiple comparisons can inflate false positives. Fixed-horizon sample estimates do
not automatically justify optional peeking or prove the guardrails are powered.
Retain D30 as pending until the cohort matures; do not claim a full pass early.
[Firebase's experiment guidance](https://firebase.google.com/docs/ab-testing/ab-concepts)
notes the need for sufficient data and review of secondary metrics, but an actual
platform's implementation and current terms must be checked independently.

## Rollback and evidence

Before launch, an authorized owner must approve the exact candidate, test-ads setup,
control configuration, abort threshold and rollback owner. Preserve the known-good
configuration and version; document how to revert the variant, disable affected
placements without altering Pro/consent protections, verify the rollback in a safe
environment, and monitor the relevant UX, crash, entitlement and revenue indicators.
Record the action and timestamp only if it actually occurs. If an external partner or
cached configuration delays rollback, record and test that limitation. Any real
launch, production configuration change or deployment needs separate authorization.
