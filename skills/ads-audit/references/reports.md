# Report format

Use `assets/report-example.json` as a synthetic template. Record a unique
report ID, timestamp with timezone, mode, summary and findings. Each finding
has a stable ID, severity, status, sources, evidence, remediation, test result
and rollback. Use UNKNOWN or NOT_RUN when evidence is missing. A VERIFIED
finding requires a passing test and supporting evidence.

The optional renderer requires `scripts/requirements.txt`. From this skill
directory, use:

```sh
python3 scripts/render_report.py assets/report-example.json --format markdown
python3 scripts/render_report.py assets/report-example.json --format json
```

The renderer validates structure, not truth or legal compliance. It does not
redact content. Review and remove personal data, ad identifiers, credentials,
private paths and financial details before sharing.

## Comparing audits

Use `scripts/compare_audits.py` with matching scope, currency and period
length. Supply owner-approved thresholds for adverse changes in each UX metric.
Record missing data as unknown. Investigate breaches and propose adjustment
or rollback, with an A/B hypothesis and stop criteria. Confirm live changes.
