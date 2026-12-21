# Offline draft handoff prototype

This is a synthetic interface experiment, not an integration with the missing Ads Audit skill or a tracker. It reads validated redacted report JSON and prints JSON to stdout; it makes no network calls or tracker updates.

```
python resources/prototypes/ads-audit/offline_handoff.py draft tests/fixtures/ad-reports/synthetic.json project:synthetic
python resources/prototypes/ads-audit/offline_handoff.py compare previous.json current.json
```

The draft output contains `work_items`, a TaskRudder domain-v1 bundle, and `links`, a separate provenance sidecar. IDs encode the project ID and finding ID, so the same IDs must be used consistently across re-audits. The report ID is provenance, not identity. Review the mapping before any use: IDs alone cannot establish that two findings or audit scopes are equivalent. No report prose or evidence is copied to work items. Every item is unassigned, uncommitted and in backlog, even when a source claims VERIFIED/PASS. An authorized human must review evidence, authorize changes and accept the outcome.

Comparison reports new, present and unobserved finding IDs. An absent finding is not proof of resolution. Reported statuses are source assertions, not independent verification or acceptance. Callers must confirm the same project, scope and finding identity before interpreting a comparison. No lifecycle transition is performed.

Only the synthetic contract has been checked. Separate and joint installation of the original Ads Audit skill, real re-audit, human acceptance and independent Antigravity testing remain outstanding.
