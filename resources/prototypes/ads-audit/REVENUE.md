# Historical revenue metrics prototype

This read-only prototype accepts a local JSON file and calculates a few historical
ratios. It is not connected to Ads Audit, ad networks or a tracker. Run the synthetic
example with:

```sh
python resources/prototypes/ads-audit/revenue_metrics.py tests/fixtures/revenue/synthetic-day.json
```

Results are rounded to six decimal places, half up. Each monetary input has a decimal
string `amount` and a three-uppercase-letter `currency` code. Codes are checked for
shape, not against an ISO list. No currency conversion or cross-currency aggregation
is performed. Percentages are expressed on a 0–100 scale; a result above 100 is not
clamped, because different reporting scopes or network definitions can cause
mismatches. The tool warns for selected inconsistent counts, but cannot reconcile
sources. Use counts and money from the same source, time window, attribution and
population; mismatched dimensions make a ratio unreliable.

| Output | Defined calculation | Scope and caveat |
| --- | --- | --- |
| `ecpm` | ad revenue / impressions × 1,000 | Historical estimated earnings; not an ad-price prediction |
| `match_rate_percent` | matched requests / requests × 100 | A fill proxy using AdMob's match definition; provider terminology may differ |
| `show_rate_percent` | impressions / matched requests × 100 | AdMob definition; verify attribution and period |
| `page_rpm` | ad revenue / page views × 1,000 | Page RPM, not session RPM or eCPM |
| `ad_arpdau` | daily ad revenue / daily active users | Available only when `period_type` is `day`; excludes purchase revenue |
| `viewability_percent` | viewable / measurable impressions × 100 | Does not use all served impressions as denominator |
| `affiliate_epc` | affiliate revenue / attributed clicks | Revenue per click, not necessarily net profit |
| `affiliate_conversion_percent` | attributed conversions / clicks × 100 | Requires matching attribution window and definitions |
| `observed_cohort_revenue_per_user` | observed cohort revenue / cohort users | Fixed observed window only; not predicted lifetime value |

A missing numerator or denominator returns `missing_data`; zero denominator returns
`zero_denominator`, not zero. A non-daily ARPDAU or missing/zero cohort observation
window is not calculated. The current prototype rejects negative amounts/counts,
including refunds or corrections, rather than silently netting them; reconcile those
upstream. Invalid counts, malformed monetary objects and non-finite values are errors.
The output explicitly says forecast and conversion are not calculated. It does not
check statistical significance, consent, attribution validity, sampling, dates,
source freshness, profitability or whether revenue is estimated versus finalized.
Financial inputs and outputs may be sensitive: use synthetic data for fixtures and
review/redact results before sharing.

Reference definitions verified 2026-12-21: [AdMob match rate and eCPM](https://support.google.com/admob/answer/7356428?hl=en),
[AdMob show rate](https://support.google.com/admob/answer/10979428?hl=en),
[AdSense page RPM](https://support.google.com/adsense/answer/112030?hl=en),
[AdMob daily active-user metrics](https://support.google.com/admob/answer/10200963?hl=en),
and [Ad Manager viewability](https://support.google.com/admanager/answer/6233478?hl=en).
Provider-specific definitions change; recheck them for the actual source and period.
Affiliate and observed-cohort definitions here are explicit local formulas, not
claims of a universal industry definition. UX guardrails and experiment design are
separate work and must not be inferred from revenue ratios.
