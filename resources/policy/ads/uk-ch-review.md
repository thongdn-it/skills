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
- [ICO PECR storage and access guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/cookies-and-similar-technologies/):
  identify device storage/access, including relevant SDKs and identifiers,
  its purpose and the applicable exception or consent. Review amendments under
  the Data (Use and Access) Act and their commencement; [ICO summary](https://ico.org.uk/about-the-ico/what-we-do/legislation-we-cover/data-use-and-access-act-2025/the-data-use-and-access-act-2025-duaa-summary-of-the-changes/privacy-and-electronic-communications)
  describes changed exceptions. Some exceptions have conditions such as
  information and an opportunity to object. Do not classify ad tracking as
  essential merely because the service is ad funded.

## Switzerland

- [Swiss Federal Act on Data Protection (FADP)](https://www.fedlex.admin.ch/eli/cc/2022/491/en):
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
- Identify controller, recipients, cross-border disclosures, retention and
  user choices. Confirm the current official text and guidance and whether
  other laws apply to the service.

## Network requirements

Google or another network may require an approved consent management platform
for particular products and regions. Check the current contract and policy
for that network and region separately. A CMP certificate does not establish
legal compliance; legal applicability does not itself prove a network requires
a particular CMP.

## Synthetic checks (not executed)

1. UK marketing SDK: inspect storage/access before choice, after refusal and
   after withdrawal. Record purpose, exception or consent and actual requests.
2. UK service analytics: check the current exception's full conditions and
   objection mechanism before deciding whether consent is needed.
3. Swiss cross-site profiling: identify data, purpose, notice, risk and
   justification; check whether consent is required and effective. Review
   withdrawal and third-party behavior where applicable.
4. Network requiring a CMP: verify the product, territory and current policy,
   then independently review legal obligations. Record UNKNOWN for missing facts.

Use test ads and redacted evidence. No runtime or legal PASS is established.
