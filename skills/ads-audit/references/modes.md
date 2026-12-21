# Modes

| Mode | Work and evidence |
| --- | --- |
| quick-audit | Identify platform and ad hints; inspect the most relevant files and list unknowns. |
| full-audit | Add consent, SDK lifecycle, placement, policy, UX and revenue review. Request runtime evidence for unobserved behavior. |
| pre-release | Check release gates, test ads, consent states, fallback and rollback on supported devices; record owner approval separately. |
| revenue-review | Use supplied historical metrics and units. Reconcile totals and time windows; compare UX guardrails before proposing changes. |
| ux-review | Inspect rendered placements, accessibility, proximity to controls, close behavior, latency and no-fill on relevant viewports. |
| placement-plan | Propose placements with user journey, policy checks, expected benefit, guardrails, experiment and rollback. |
| re-audit | Compare prior finding IDs and evidence against the new revision. Mark fixed only after the relevant checks pass. |
| policy-update | Reopen official sources, record version and date, scope, exceptions and reviewer; retain unknowns. |

The scanner automates static hints for project modes and historical calculations
for supplied metrics. Other steps require agent review and evidence. For
revenue-review use `python3 scripts/audit.py revenue-review --metrics FILE`.
For policy-update run the source review described in policy.md; no network
retrieval is performed by the scanner.


## Historical revenue inputs

The local revenue calculator accepts monetary amounts as decimal strings with
a three-letter currency and counts as non-negative integers. Use matching
periods and populations. Missing values and zero denominators produce explicit
reasons. JSON objects must not contain duplicate keys. The CLI rejects
ambiguous inputs before calculating metrics. Currency conversion and
forecasting are never performed.

For realized LTV, supply `cohort_net_revenue` (amount and currency),
`cohort_users`, a positive `cohort_observed_days`, and
`cohort_lifetime_complete: true` only when the entire cohort lifetime has
actually been observed. The result divides net revenue by the original cohort
size. A partial observation window yields no realized LTV. The caller must
verify cohort completeness and net revenue accounting.
Net cohort revenue may be negative after refunds or costs. Other monetary
inputs remain non-negative.
