# EU GDPR, ePrivacy and DSA review draft

Source check: 2026-12-21. This research checklist is not legal advice, a verified
rule database, or a finding about an actual product. Establish current consolidated
law, national implementation, regulator guidance and product facts with a qualified
reviewer. The UK and Switzerland require separate analysis. This guidance does
not label a project compliant or change consent settings.

The 2026-12-21 source review also consulted the
[EDPB territorial-scope guidance](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-32018-territorial-scope-gdpr-article-3-version_en),
[EDPB technical-scope guidance](https://www.edpb.europa.eu/our-work-tools/our-documents/guidelines/guidelines-22023-technical-scope-art-53-eprivacy-directive_en),
[European Commission guidance on children](https://commission.europa.eu/law/law-topic/data-protection/information-business-and-organisations/legal-grounds-processing-data/are-there-any-specific-safeguards-data-about-children_en)
and [DSA questions and answers](https://digital-strategy.ec.europa.eu/en/faqs/digital-services-act-questions-and-answers).
The ePrivacy technical guidance addresses scope and leaves exemptions for
separate assessment. Check the relevant national implementation.
Assess DSA Article 2 recipient scope separately from GDPR Article 3. Determine
controller, joint-controller and processor roles for each processing activity.

## Questions and sources

| Instrument | Scope and questions | Evidence and unresolved points |
| --- | --- | --- |
| GDPR | [Regulation (EU) 2016/679](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng/), especially Articles 3–9, 12–14 and 26–28. Article 3 covers establishment and certain targeting/monitoring situations, not a simple IP-location test. Identify personal data, purposes, territorial grounds, controller/processor or joint-controller roles, lawful basis and any special-category issues. | Document entities, contracts, audience, processing, data flow and lawful-basis assessment per purpose. Consent is one possible Article 6 basis, not a universal basis; a consent choice elsewhere does not itself establish compliance. Assess transparency, withdrawal and other obligations separately. |
| GDPR and children | Article 8 applies in its specified context: consent under Article 6(1)(a) for information society services offered directly to a child. Its default age and permitted national variations are not a blanket age rule for all processing or jurisdictions. | Record audience, service, relevant national law, lawful basis and parental mechanism where applicable; assess proportionate verification and data minimization. Unknown age or country is not proof that no obligation applies. |
| ePrivacy | [Directive 2002/58/EC](https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX%3A32002L0058) as amended; see [Directive 2009/136/EC, Article 2(5)](https://eur-lex.europa.eu/eli/dir/2009/136/oj/eng), which replaces Article 5(3). Storage/access on terminal equipment, information, consent and the communication/strict-necessity exceptions need case-specific review, including national implementation. | Inventory cookies, SDK storage, identifiers and relevant access, purpose, timing and recipients. An item called “essential” or “analytics” is not automatically within or outside an exception. Compare necessary-function evidence with the service explicitly requested. |
| DSA | [Regulation (EU) 2022/2065](https://eur-lex.europa.eu/eli/reg/2022/2065), especially Articles 2–3, 19, 26 and 28. Article 26 addresses qualifying online platforms' ad transparency and special-category profiling; Article 28 addresses minors and profiling under its conditions. Role, service type, business size and the text's exceptions matter. | Classify intermediary/hosting/online platform role and service facts, determine whether Article 19 or another exception applies, then review ad labeling, advertiser and targeting information and actual targeting. Do not apply platform-specific duties to all publishers by default. |

For minors, the DSA Article 28(2) condition involves reasonable certainty that the
recipient is a minor; Article 28(3) does not require additional personal-data
processing solely to assess age. This does not eliminate other privacy or child
protection requirements. Article 26(3) addresses advertisements based on profiling
using GDPR Article 9(1) special categories under its scope. These provisions have
separate tests; do not conflate profiling, contextual ads, consent and platform role.

## Synthetic applicability cases

These cases identify the next review question, not a legal conclusion or a universal
exception. A reviewer must record exact applicable version, provision, jurisdiction,
role, facts, expected analysis and evidence before marking any actual case.

| Case | Known facts | Expected next step |
| --- | --- | --- |
| EU establishment and third-party ad SDK | A fictional EU-established publisher uses an SDK with identifiers and ad measurement. | Assess GDPR establishment and roles/data purposes; separately examine terminal access and national ePrivacy implementation. A dependency string is not evidence of actual flow. |
| Outside EU with unknown targeting | A fictional operator is outside the EU; no audience or monitoring facts are available. | Article 3 targeting/monitoring applicability UNKNOWN; request evidence instead of concluding that GDPR never applies. |
| Requested cart storage | A fictional cart stores only what is needed for a user-requested purchase feature. | Assess whether the specific access meets the ePrivacy exception and national law; do not assume an exemption from all GDPR duties. |
| Marketing tracker before choice | A fictional website loads an advertising identifier before a user can choose; terminal access and purposes are observed. | Review consent/exception and lawful basis in the relevant jurisdiction; do not assume that “ad-supported” alone establishes strict necessity. |
| Child and direct service | A fictional service is directly offered to a child and relies on consent, but age and Member State are unknown. | Article 8 age and parental conditions UNKNOWN until the relevant state and facts are established. |
| Platform and minors | A fictional online platform presents profile-based ads to users reasonably known to be minors. | Assess DSA scope, Article 19 exceptions and Article 28(2); verify actual profiling and ad presentation with authorized test evidence. |
| Ordinary publisher, platform role unproven | A fictional publisher displays a third-party ad; platform characteristics and size are not documented. | DSA role and relevant provisions UNKNOWN; ad display alone does not establish online-platform status. |

Use test data and authorized devices. Capture consent states, storage/access timing,
ad request and vendor behavior, role and contractual information, and age or location
assumptions without sharing personal identifiers. For each case record NOT RUN,
UNKNOWN, PASS or FAIL only at the level supported by evidence and independent expert
review. No actual app, network, legal opinion or user consent flow was tested here.
The repository's `tools/evaluate_eu_review_cases.py` exercises a separate
synthetic routing fixture for these questions. Its outputs request human review,
record unknown facts or indicate no trigger in the stipulated scenario.
They do not establish actual applicability or compliance. The fixture is
available in `resources/policy/ads/eu-review-cases.json` in the source repository.
Runtime product tests and owner acceptance remain outstanding.
