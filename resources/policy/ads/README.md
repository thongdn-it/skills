# Draft advertising policy source records

## EU synthetic review exercise

Run `python tools/evaluate_eu_review_cases.py` and
`python -m pytest tests/test_eu_review_cases.py` from the repository root.
The fixture in `eu-review-cases.json` covers territorial scope, controller and
processor roles, terminal access and exceptions, child consent and DSA platform
advertising. Each case stipulates facts for one processing activity. The fixture
defaults explicitly set facts to false. Cases override them, and
`use_defaults: false` starts with unknown facts. Omitted or null facts after
that step are unknown. False means the scenario explicitly rules out the
fact. `REVIEW` requests examination of the provision, `UNKNOWN` requires
more evidence and `NO_TRIGGER_ON_FACTS` applies only to the specific check.

The reviewer must establish the meaning of each fact before using the exercise.
For example, `eu_offer` and `eu_monitoring` refer to relevant processing
connected with offering goods or services to people in the EU or monitoring
their behavior there. `dsa_eu_recipient` records whether the service is offered
to recipients in the EU under DSA Article 2. Establish this separately from GDPR
territorial scope. `section3_exempt` reflects the applicable DSA Article 19
exclusion, including its timing conditions. `strictly_necessary` refers to the
requested service and the applicable ePrivacy exception. A child's national
consent age requires the relevant Member State's law. The exercise cannot
establish these facts, resolve national law or certify compliance.

Controller and joint-controller facts refer to determining purposes and means
for the specific processing activity. Processor facts refer to processing on
behalf of a controller. Profiling and special-category data require personal
data. The fixture rejects contradictory facts.

## Affiliate browser exercise

From the repository root run `npm ci`, then
`npx playwright-core install chromium` and `npm run test:affiliate`.
Set `PLAYWRIGHT_CORE_PATH` and `CHROME_EXECUTABLE` to use an existing
installation. The fixture uses a loopback server and synthetic evidence.
It checks desktop and mobile
disclosure visibility, prices, claims, commission reversal and redirect mismatch.
The exercise does not visit real offers or establish legal compliance.

This directory is a research draft. Corresponding records are bundled in Ads Audit
for review. It is not a complete legal or network-policy database.
The current records are intentionally `UNVERIFIED`: reading an official source is
not enough to prove its current scope, version, exceptions or applicability to a
particular product. Do not turn a draft record into a compliance finding or an
automatic code change.

Each rule has a stable ID, status, subject, region, condition, exceptions, official
URL, effective date, last-check date, detection method, remediation and limitations.
Use `null` for an unknown source or date. An absent source or unknown effective date
must remain `UNVERIFIED`; never invent a date. The GDPR date in the sample is the
regulation's application date under Article 99, not proof that every provision or
national requirement has remained unchanged. Platform policy pages may not publish
an effective date. Capture their version or change record where available and keep
unknowns explicit.

## Update process

1. Identify the product, countries, audience, data flows, ad network and current
   configuration. Separate statutes from platform and contractual policies.
2. Reopen the primary source; record the exact provision, official URL, current
   effective/version date if known, review date, subject, condition and exceptions.
   Follow links to amendments or national implementation where relevant. Do not
   rely on a search snippet or one network's rules for a different network.
3. Define how to collect static and runtime evidence using synthetic/test ads, and
   identify uncertain facts. Keep data private. Propose remediation only within
   the user's authorization; assess side effects before implementation.
4. Keep a missing, inaccessible, stale, conflicting or insufficient source as
   `UNVERIFIED`. A qualified reviewer must assess applicability and material changes
   before a rule may be treated as verified. Record the reviewer, evidence and any
   unresolved issue in the project issue or private review record.
5. Run `python tools/validate_policy_rules.py` and the tests. This checks record
   structure only: it cannot verify a URL's authority, source contents, dates,
   review, legal correctness or actual compliance. Retest when sources or behavior
   change and review privacy impacts. Owner approval of
   the LAW-01–08 scope is recorded in [owner decisions](../../../docs/owner-decisions.md).

The example records are a starting point for EU GDPR, Apple ATT, Google AdSense
and selected Vietnam advertising topics. They do not provide complete coverage of
Vietnam, the US, UK, Switzerland, other networks, children or policy requirements. The Apple source has [EU-specific ATT changes](https://developer.apple.com/support/user-privacy-and-data-use/)
that require separate applicability review. Do not report coverage or PASS for
any jurisdiction, host, user or application on the basis of these drafts.

See [store-review.md](store-review.md) for a source-linked Apple/Google Play
review checklist. Operational device evidence still requires authorized tests.

See [network-review.md](network-review.md) for network-specific review. Run
`python tools/evaluate_network_review_cases.py` to exercise the synthetic
network, category and branch matrix. Real account settings and delivery remain
unverified.

See [affiliate-review.md](affiliate-review.md) for separate regulatory and
program-source review. The browser exercise above uses synthetic offers.

See [vietnam-review.md](vietnam-review.md) for Vietnam scope and role questions.
Run `python tools/evaluate_vietnam_review_cases.py` for stipulated cases.
After `npm ci` and `npx playwright-core install chromium`, run
`npm run test:vietnam` for the local desktop and mobile browser exercise.
Operational responses and legal applicability require separate review.

See [eu-review.md](eu-review.md) for EU scope questions and the evaluator above.
National implementation needs separate review. See [us-review.md](us-review.md)
for US federal, California and Colorado scope questions, and
[uk-ch-review.md](uk-ch-review.md) for separate UK and Swiss review and network
CMP questions. Remaining jurisdictions are unverified.
