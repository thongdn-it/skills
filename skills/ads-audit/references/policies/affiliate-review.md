# Affiliate, sponsorship and cross-promotion review draft

Source review date: 2026-12-21. This is a research and test plan, not legal advice,
a verified rule catalog, or an assessment of any actual campaign. Determine the
publication country, audience, language, publisher, product, relationship and
program before applying any rule. Reopen sources and amendments for the relevant
period; local law, platform policies and program agreements may impose additional
requirements. No publication, destination visit, tracker write or production change
is performed here.

## Keep authority separate

- **US regulator guidance:** the [FTC Endorsement Guides FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)
  explains disclosure of material connections and gives affiliate examples. Its
  [advertising FAQ](https://www.ftc.gov/business-guidance/resources/advertising-faqs-guide-small-business)
  addresses truthful pricing and claims. Determine applicable law, state rules and
  whether the particular facts require a disclosure; a general footer alone does
  not establish that the relationship is adequately communicated in context.
- **UK advertising code guidance:** [ASA/CAP guidance](https://www.asa.org.uk/advice-online/recognising-ads-social-media.html)
  addresses affiliate links, paid promotion and own-brand marketing, including
  recognizability. This is guidance on the relevant advertising code, not a
  statement of US or Vietnamese law. Check the current code and actual format.
- **Program contract:** inspect the exact program, territory, agreement version,
  disclosure wording, link rules, price display, attribution, commission terms and
  effective dates. For example, [Amazon Associates' change log](https://affiliate-program.amazon.com/help/operating/compare?cid=oa-novemberupdate)
  illustrates that program terms change; it does not establish another program's
  requirements or a campaign's current contract. Capture the actual applicable
  agreement and product terms rather than assuming the example applies.
- **Other jurisdictions and contracts:** Vietnam, EU and other territories require
  separate review; do not extrapolate FTC or ASA guidance. Brand sponsorship,
  distribution, creator and network agreements may be more restrictive.

## Evidence to collect

For each placement, use a non-sensitive ID and record build/commit, route, viewport,
locale/country, audience, publication date, format and owner. Identify the business
relationship (commission, payment, free product, ownership or another benefit),
partner/program and contract version. Capture the visible disclosure and its
position relative to relevant content and link in desktop, mobile, assistive and
expanded/collapsed states. Record the exact claim, source, price/currency, fees,
validity period, last refresh, source permission and comparison baseline. Do not
store user IDs, affiliate secrets, private rates or destination query parameters in
shared evidence. If a required fact, source or authorization is absent, mark UNKNOWN.

Inspect only owner-approved destinations in a safe environment; record the intended
and observed destination and any redirects with sensitive parameters redacted.
Do not follow a suspicious link to investigate it, submit personal or payment data,
or interact with live ads. A locally simulated redirect tests the UI but does not
validate a real landing page or every affiliate hop.

## Synthetic review cases

| Case | Setup and expected review observation | Evidence gap / decision |
| --- | --- | --- |
| Affiliate label | A synthetic product card contains a commission link and visible relationship disclosure adjacent to the card; compare a second card with only a distant generic footer. | Capture visual and screen-reader order at two viewport sizes. Whether a particular wording/placement satisfies a rule requires contextual human review. |
| Sponsored content | A mock article has a paid sponsor and a clear label before relevant content; compare a label hidden behind “more”. | Record relationship, content and disclosure; validate actual contract and applicable jurisdiction. |
| Cross-promotion | A mock editorial card links to a product owned by the same publisher. | Record ownership and whether promotional character is obvious; own-brand rules vary by jurisdiction and format. |
| Commission and attribution | A mock link has a synthetic commission record, period, attribution window, currency and reversal state. | Compare contract and source; never assume a click or unconfirmed conversion earned a commission. Preserve sensitive rates privately. |
| Price and claims | A mock card has a dated price, fees and a claim with a cited source; compare stale or missing-price evidence. | Check actual offer, currency, conditions, availability and relevant contractual restrictions. Missing or stale data is UNKNOWN; no invented savings or performance claim. |
| Destination and fallback | A mock link navigates only to an approved synthetic destination; compare a mismatched or unobserved fallback. | Check destination and redirect rules for each program. No real destination, fallback, analytics or network request is verified by this mock case. |

For actual tests, record case ID, exact version, preconditions, expected behavior,
observed behavior, redacted evidence, applicable source and reviewer. Mark PASS only
for an observed and appropriately reviewed case, FAIL for a supported mismatch,
UNKNOWN for insufficient evidence and NOT RUN when not executed. A test result is
not a whole-campaign legal conclusion. The source repository includes
`tools/check_affiliate_fixture.cjs` for a browser exercise using fictional
desktop and mobile cards, commission events and intercepted destinations.
It checks visibility, a hidden disclosure, price and claim evidence, a reversed
commission and a mismatched redirect. It does not assess actual campaigns,
contract terms or legal sufficiency. Real campaign evidence and owner acceptance
remain outstanding.
