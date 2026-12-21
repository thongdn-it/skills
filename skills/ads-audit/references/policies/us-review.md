# US advertising and privacy review

Source review: 2026-12-21. Research draft, not legal advice or a compliance
decision. Confirm current law, jurisdiction, business role and facts with counsel.
No product or live ad system was tested. Keep unknown facts UNKNOWN.

| Topic | Source and applicability | Evidence to collect |
| --- | --- | --- |
| Deception | [FTC endorsements guidance](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) and FTC Act section 5. Review material connections and whether disclosures are clear in the actual context. Guides explain the FTC approach; they are not a universal safe harbor. | Capture the actual creative and landing page, claim substantiation, disclosure placement and connection. Evaluate each party's role. |
| Children | [FTC COPPA final changes](https://www.ftc.gov/news-events/news/press-releases/2025/01/ftc-finalizes-changes-childrens-privacy-rule-limiting-companies-ability-monetize-kids-data) and [FTC compliance plan](https://www.ftc.gov/business-guidance/resources/childrens-online-privacy-protection-rule-six-step-compliance-plan-your-business). Assess child-directed services and actual knowledge of collection from children under 13. Separate verifiable parental consent can be required for third-party disclosures for targeted advertising; examine the rule's exceptions. | Record audience, collection and recipients, notices, parental verification, retention and deletion. Do not infer absence of COPPA from a declared general audience alone. |
| California | [CCPA statute](https://cppa.ca.gov/regulations/pdf/ccpa_statute.pdf), section 1798.140(d), and [CPPA thresholds](https://www.cppa.ca.gov/regulations/cpi_adjustment.html). Assess covered for-profit business and California nexus; 2025–26 revenue threshold is over $26,625,000; alternative tests include buying, selling or sharing data of 100,000 or more consumers or households annually, or deriving at least 50% of annual revenue from selling or sharing personal information. The revenue threshold changes to $28,488,750 on 2027-01-01. Review other covered entities and exemptions separately. | Record prior-year revenue, data counts and sale/sharing definitions. Review notice at collection, rights requests, sale/sharing opt-out and minors' opt-in rules where applicable. Verify recognized signals and downstream behavior. |
| California signals | [CPPA 2026 regulatory changes](https://cppa.ca.gov/pdf/things_to_know_before_2026_updates.pdf). Assess opt-out preference signals such as GPC and the status confirmation requirement under applicable regulations. | Test with signal absent and present, logged out and logged in where relevant; confirm sale/sharing behavior and status indication with test data. |
| Colorado | [Colorado AG CPA guidance](https://coag.gov/resources/colorado-privacy-act/). Assess Colorado business or targeting and at least 100,000 consumers' data per year, or sale revenue/discount and at least 25,000 consumers. Review exclusions, controller obligations and rules for targeted advertising, sale and universal opt-out. | Record counts, roles, sale and targeting facts; test recognized opt-out signals and downstream processing. Review current rules and children's provisions separately. |

States reviewed here: California and Colorado only. Other states and federal
sector rules remain UNVERIFIED; identify actual audience and consult current
state statutes and regulators before claiming US coverage. Review effective
dates and amendments again before use. None of these sources establishes
applicability to a specific product by itself.

The [COPPA final rule](https://www.federalregister.gov/documents/2025/04/22/2025-05904/childrens-online-privacy-protection-rule)
was effective June 23, 2025, with an April 22, 2026 compliance date except for
the provisions identified in its dates section. Check the actual audience,
collection and disclosure facts and the rule's exceptions.

California's [regulations effective October 29, 2026](https://cppa.ca.gov/regulations/pdf/ccpa_regs_coic.pdf)
include opt-out signal and request handling in sections 7025–7026. The
[December 2026 OOPS proposal](https://cppa.ca.gov/regulations/oops.html)
remains proposed as of the review date. Track the rulemaking before treating
its changes as effective. The [Colorado minors amendment](https://www.leg.colorado.gov/bills/SB24-041)
has an October 1, 2025 effective date. Review its separate scope, heightened
risk, consent and assessment provisions, including where general volume
thresholds do not resolve applicability.

States not reviewed in this checklist are Alabama, Alaska, Arizona, Arkansas,
Connecticut, Delaware, Florida, Georgia, Hawaii, Idaho, Illinois, Indiana, Iowa,
Kansas, Kentucky, Louisiana, Maine, Maryland, Massachusetts, Michigan,
Minnesota, Mississippi, Missouri, Montana, Nebraska, Nevada, New Hampshire,
New Jersey, New Mexico, New York, North Carolina, North Dakota, Ohio,
Oklahoma, Oregon, Pennsylvania, Rhode Island, South Carolina, South Dakota,
Tennessee, Texas, Utah, Vermont, Virginia, Washington, West Virginia,
Wisconsin and Wyoming. DC and US territories also require separate review.

## Synthetic checks (not executed)

For a fictional publisher above a California threshold, inspect collection
notice and simulate a GPC signal; verify applicable opt-out and status behavior.
For a child-directed service with an advertising SDK, review collection and
separate parental permission before third-party disclosure; determine whether
an exception actually applies. For unknown state counts, record UNKNOWN and
request facts. Use test data and retain redacted evidence and reviewer decisions.

## Synthetic threshold and signal checks

The repository's `tools/us_review.py` and `tests/test_us_review.py` exercise
stipulated facts locally. The California threshold helper uses the preceding
calendar year's gross revenue, annual qualifying consumer or household counts,
and percentage of annual revenue from selling or sharing. Its dated amounts
cover 2025–2028 only. It returns UNKNOWN for other years or unresolved inputs
when no threshold is established. A threshold result alone does not establish
business status under § 1798.140(d), exemptions, or a compliance decision.

The signal and child checks route a review using separately established scope
and facts. For California minors, authorization depends on age and the proper
person granting it. For COPPA, assess the applicable exceptions and the
separate parental consent requirement for third-party disclosures. A review
trigger is not evidence that a live system honored a request.

## Colorado scope distinctions

[Colorado Revised Statutes § 6-1-1304](https://olls.info/crs/crs2026-title-06.htm)
separates the general volume and sale-benefit thresholds from biometric
processing and specified provisions for minors. The general threshold uses
at least 100,000 Colorado consumers per calendar year, or at least 25,000 with
revenue or a discount from selling personal data. The biometric provision can
apply regardless of volume, with scope limited to biometric data when the
general criteria are not met. The minors provisions listed in subsection
(1)(b) have a separate scope. Check controller nexus, intentional targeting,
exceptions, and the specific provisions before deciding applicability.

The local `colorado_scope` helper routes these questions using stipulated facts.
Its minors result requests review of the separate provisions and does not
establish that a service is covered. Its results do not evaluate exemptions
or prove consent, opt-out behavior, or compliance.

[HB24-1130](https://www.leg.colorado.gov/bills/HB24-1130) added biometric protections effective July 1, 2025. [SB24-041](https://www.leg.colorado.gov/bills/SB24-041) added the minors provisions effective October 1, 2025.
