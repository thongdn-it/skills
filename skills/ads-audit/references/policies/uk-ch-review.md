# UK and Switzerland advertising review

Source review: 2026-12-21. Research draft; obtain qualified review for current
law, applicability and facts. No product, consent flow or network account was
tested. UK, Swiss and EU requirements require separate scope assessments.

## United Kingdom

- [ICO UK GDPR guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/):
  establish territorial scope, controller/processor roles, purposes, lawful
  basis, transparency, retention and rights. Consent is one possible basis;
  document the basis for each purpose. For direct offers of information society
  services to children relying on consent, review the age 13 threshold and
  parental authorization below it. [ICO children's guidance](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/childrens-information/children-and-the-uk-gdpr/).
  [DPA 2018 section 9](https://www.legislation.gov.uk/ukpga/2018/12/section/9)
  sets the age for this Article 8 context and excludes preventive or
  counselling services from the information society services reference.
  Check direct provision, reliance on consent and parental responsibility
  where relevant. The age rule does not apply to every use of children's data.
- [ICO PECR storage and access guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/cookies-and-similar-technologies/):
  identify device storage/access, including relevant SDKs and identifiers,
  its purpose and the applicable exception or consent. [Section 112 and
  Schedule 12 of the Data (Use and Access) Act](https://www.legislation.gov.uk/ukpga/2025/18/schedule/12/2025-06-19?view=plain+extent)
  amended PECR regulation 6 and inserted Schedule A1. [Commencement
  regulation 2(w)](https://www.legislation.gov.uk/uksi/2026/82/regulation/2/made?view=plain)
  brought section 112 into force on 5 February 2026.
- Schedule A1 paragraphs 3–7 cover transmission, strict necessity,
  statistics for service improvement, website appearance or functionality,
  and requested emergency assistance. The statistics exception requires a
  service provider, a sole statistical improvement purpose, limited sharing
  for that improvement, clear information and a free simple objection
  mechanism with no objection. The appearance exception also requires a
  sole qualifying purpose, information and a free simple objection mechanism
  with no objection. [ICO guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/)
  explains why advertising use does not qualify as statistical improvement.
  Review consent for non-exempt advertising storage or access.

## Switzerland

- [Swiss Federal Act on Data Protection (FADP)](https://www.fedlex.admin.ch/eli/cc/2022/491/en):
  the revised act commenced on 1 September 2023. Articles 6 and 19 address
  processing principles and information duties. Articles 30 and 31 address
  personality-rights infringements and justification. Article 20 provides
  exceptions to the information duty. For private controllers, Article 31
  identifies consent, overriding private or public interest, and law as
  possible justifications for a personality-rights infringement. Assess
  the facts and applicable exceptions with a reviewer.
  use the authoritative language versions for legal review. The English
  translation is provided for information only.
- [FDPIC tracking guidance](https://www.edoeb.admin.ch/en/tracking-personality-profiles-can-emerge-from-seemingly-irrelevant-data)
  and [FDPIC cookie guidance](https://www.edoeb.admin.ch/dam/en/sd-web/brLL9rM3ny9d/Leitfaden%20des%20ED%C3%96B%20betreffend%20Datenbearbeitungen%20mittels%20Cookies%20und%20%C3%A4hnlichen%20Technologien%20V.%201.1%20vom%2022.01.2025%20EN.pdf):
  determine personal-data processing, purpose, proportionality, transparency,
  security and justification for any infringement of personality rights under
  FADP. Assess cookie and telecommunications rules separately. High risk
  profiling or sensitive data can require express consent where consent is
  required. Evaluate actual tracking and interests; do not assume a blanket
  EU style consent rule or that a cookie banner alone suffices.
- [Telecommunications Act article 45c](https://www.fedlex.admin.ch/eli/cc/1997/2187_2187_2187/en?version=20230901)
  separately addresses processing on external equipment for telecom services
  or charging, or where users are informed of processing and its purpose and
  told they can refuse. FDPIC guidance calls for a prominent, usable opt-out
  for nonessential cookies. Unexpected or high-risk processing may require
  prior express consent. Assess the facts and justification with a reviewer.
- Identify controller, recipients, cross-border disclosures, retention and
  user choices. Confirm the current official text and guidance and whether
  other laws apply to the service.

## Network requirements

Google or another network may require an approved consent management platform
for particular products and regions. Check the current contract and policy
for that network and region separately. A CMP certificate does not establish
legal compliance; legal applicability does not itself prove a network requires
a particular CMP.

## Synthetic review cases

1. UK marketing SDK: inspect storage/access before choice, after refusal and
   after withdrawal. Record purpose, exception or consent and actual requests.
2. UK service analytics: check the current exception's full conditions and
   objection mechanism before deciding whether consent is needed.
3. Swiss cross-site profiling: identify data, purpose, notice, risk and
   justification; check whether consent is required and effective. Review
   withdrawal and third-party behavior where applicable.
4. Network requiring a CMP: verify the product, territory and current policy,
   then independently review legal obligations. Record UNKNOWN for missing facts.

Repository tests in `tests/test_uk_ch_review.py` exercise stipulated purposes,
objections, scope and missing facts. They route questions for review and do
not establish compliance. Use test ads and redacted evidence for product
checks. No runtime or legal PASS is established.
