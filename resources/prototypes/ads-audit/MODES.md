# Audit modes: prototype scope

The router runs only the local read-only prototype checks listed below. It is not
Ads Audit, cannot complete an audit by itself, cannot change source code or tracker
state, and never approves a release. Each result says `assessment: INCOMPLETE`,
`compliance: UNKNOWN` and lists steps not run. `COMPLETED` on an individual check
means only that the local command returned; check its warnings and limitations.
The underlying scanner reads selected source files as text without running them.

Let `P` be a synthetic project directory, for example
`tests/fixtures/ads-audit/web-react`. Run the following from the repository root:

| Mode and example | Prototype behavior | Important missing work |
| --- | --- | --- |
| `quick-audit --project P` | Platform and ad-related static hints | Runtime, legal applicability, independent review |
| `full-audit --project P` | Same static hints as a starting point | Runtime consent/ads, sources, revenue, UX, independent review |
| `pre-release --project P` | Static hints only | Host/device tests, release gates, approval and current policy |
| `revenue-review --metrics tests/fixtures/revenue/synthetic-day.json` | Historical ratios from explicitly supplied local data | Reconciliation, UX guardrails and forecasts; no data gives NOT RUN |
| `ux-review --project P` | Static hints only | Rendered UX, accessibility, runtime and user research |
| `placement-plan --project P` | Static hints only | No recommendations, experiments or policy review are generated |
| `re-audit --project P` | Static hints only | No previous finding comparison or fix verification is implemented |
| `policy-update` | Validates draft rule-record structure | No current source retrieval, legal review or integration |

Prefix each example with `python resources/prototypes/ads-audit/run_mode.py` and replace `P`
with a path argument. Modes requiring a project reject a missing directory;
`--metrics` is accepted only for revenue review. All outputs may contain relative
paths or financial values supplied by the user: review and redact before sharing.
Do not use real ad traffic, IDs or credentials in fixtures. No previous finding is
marked fixed and no policy is marked verified by this router.

These examples establish interface behavior, not platform, legal, runtime or
end-to-end coverage. The original personal Ads Audit skill and ADS-03 remain
unavailable; reconcile these mode contracts with that skill and add the missing
executors, authorization handling and independent tests before handoff/release.
