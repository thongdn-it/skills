# Antigravity review packet

This initial packet is historical. See [the independent results](antigravity-results.md)
and [owner decisions](owner-decisions.md) for subsequent reviews and approvals.

Initial candidate: `b3b1e1b` on `feature/ads-audit-cleanroom-candidate`.
Subsequent commits add scoped patch checks and this packet.
This packet is prepared for independent review. Record the full commit actually
checked out with `git rev-parse HEAD` and any subsequent documentation commits.
No independent Antigravity result, PR, merge or owner acceptance is recorded yet.

## Review scope

| Epic | Review and remaining evidence |
| --- | --- |
| DEV-503 | Verify history, backup restore and old/new installs. Rename and remote metadata changes require separate approval; no rename has occurred. |
| DEV-504 | Check both skill directories, metadata, independent versions and unchanged TaskRudder tests. |
| DEV-505 | Review Ads Audit scanner, eight modes, reports and authorization guidance. Compare against the private original when provided; this is a new implementation, not an export. Test real scoped editing and re-audit in an isolated sandbox. |
| DEV-506 | Run positive and negative discovery and host activation on each available host. Run authorized integration cases with test data; record hosts unavailable. |
| DEV-507 | Review source dates, legal applicability, network terms and gaps. Obtain qualified review; draft records are unverified. |
| DEV-508 | Review revenue units and UX guardrails. Exercise rendered placements, consent, slow/offline and no-fill with test ads; synthetic fixtures alone do not prove production behavior. |
| DEV-509 | Review brand assets and channel drafts with the owner. Public posting requires separate approval. |
| DEV-510 | Verify install, archive and CI evidence per skill. Verify actual release only after separate approval. |

## Reproduce locally

Use Python 3.11+ in a clean virtual environment. From the checkout:

```sh
python -m pip install -e '.[dev]'
python tools/validate_skills.py
python -m pytest -q
ruff check .
python tools/package_skill.py --output /tmp/taskrudder-review.zip
python tools/smoke_package.py /tmp/taskrudder-review.zip
python tools/package_skill.py --skill ads-audit --output /tmp/ads-review.zip
python tools/check_ads_package.py /tmp/ads-review.zip
python tools/plan_skill_release.py ads-audit 0.1.0-alpha.1
```

With Codex CLI available:

```sh
python tools/eval_codex_discovery.py --skill taskrudder
python tools/eval_codex_discovery.py --skill ads-audit
```

Discovery is not activation. In isolated projects test a relevant prompt with
and without the skill name and an unrelated control prompt for each available
host. Record actual host versions, skill selection, observed references and
outputs. Do not use production ads, private identifiers or live tracker writes.

## Record each result

For each epic and child criterion record: full commit, environment and host
version, command or prompt, expected result, actual result, PASS/FAIL/NOT RUN,
redacted evidence, reviewer and rework. Return failures to Codex for a fix and
rerun on the new commit. Keep legal review, missing access and release approval
explicit. Only the owner may accept the work and mark issues Done.
