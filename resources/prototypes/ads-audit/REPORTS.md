# Audit report prototype

The report is a user-supplied JSON document validated against `report-schema.json`.
One canonical document renders to either JSON or Markdown, preserving each finding's
ID, severity, status, sources, evidence, proposed remediation, test status/details
and rollback notes. Try the synthetic example:

```sh
python resources/prototypes/ads-audit/render_report.py tests/fixtures/ad-reports/synthetic.json --format json
python resources/prototypes/ads-audit/render_report.py tests/fixtures/ad-reports/synthetic.json --format markdown
```

The command prints to standard output and does not write a tracker or modify files.
It returns 0 on success, 1 for invalid fields, duplicate finding IDs or a VERIFIED
finding without a PASS test status, and 2 when input/schema cannot be read or JSON has duplicate keys. The
report timestamp requires a real date and time with timezone. Empty findings do not
mean that a project is compliant. Use explicit `UNKNOWN`, `UNVERIFIED` and `NOT_RUN`
values where appropriate; missing required fields are errors, not silently invented
facts. Source kinds and test status are assertions by the author, not independently
verified by the renderer. A PASS string alone is not proof of review or acceptance.

The Markdown renderer escapes user-provided markup and HTML before presentation.
The renderer does not inspect URLs, execute instructions in source content, assess
legal correctness, validate evidence truthfulness or redact personal data. Reports
may contain sensitive paths, identifiers, revenue or other private material; redact
and review the actual input and both outputs before sharing. Do not copy credentials,
real ad IDs, personal data or exploit details into a public report. The sample is
synthetic and does not represent a real audit.

The eight mode names are reserved identifiers only; this prototype does not implement
or certify those workflows. Original Ads Audit, its report contract and integration
are unavailable, so review and reconcile this schema with the actual skill before
release. No issue has been created and no external message has been sent.
