# Vietnam advertising research and test scenarios (draft)

Reference date: 2026-12-21. These are research and test-design notes, not findings
about any real application. All related rule records are `UNVERIFIED`. Identify the
actual operator's role, audience, format, target geography and evidence before
assessing applicability. The real-device and operational observations below remain unverified. The
synthetic review conditions have separate tests and do not prove legal
compliance. Static code alone cannot verify runtime ad behavior.

## Sources and change watch

- [Law 75/2025/QH15](https://vanban.chinhphu.vn/?docid=214561&pageid=27160),
  effective 2026-01-01, amends the Advertising Law; see Article 23 in the
  [2025 consolidated text](https://datafiles.chinhphu.vn/cpp/files/vbpq/2025/8/88-vbhn-vpqh.pdf).
- [Decree 342/2025/ND-CP](https://vanban.chinhphu.vn/?docid=216403&pageid=27160),
  effective 2026-02-15, details the law. Article 17 addresses the defined class of
  non-fixed ads; the [Government's explanatory article](https://baochinhphu.vn/quy-dinh-moi-ve-hoat-dong-quang-cao-tren-mang-102260102181832697.htm)
  summarizes the close-control conditions. Classification requires all elements
  of the legal definition; do not apply the timing threshold to every ad format.
- [Law 91/2025/QH15](https://vanban.chinhphu.vn/?docid=214590&pageid=27160) and
  [Decree 356/2025/ND-CP](https://vanban.chinhphu.vn/?docid=216387&pageid=27160)
  take effect 2026-01-01 and require separate personal-data assessment. Do not
  rely solely on the earlier Decree 13/2023/ND-CP without checking current status.
- [Law 51/2026/QH16](https://vanban.chinhphu.vn/?docid=220664&pageid=27160)
  is listed as effective 2027-03-01 and amends several laws including advertising.
  Article 6 changes broadcasting, licensing and outdoor-advertising provisions.
  Article 8 provides staged commencement, including specified Article 6 changes
  on 2027-01-01 and the general date of 2027-03-01. The text reviewed does not
  amend Article 23 directly. Check implementing instruments and applicability
  with a qualified reviewer before relying on this reading. See the
  [published text, Articles 6 and 8](https://baocaotaichinh.vn/tintuc/loadfile?file=22438068luat-so-51_2026-qh16.pdf).

The official texts were visually checked on 2026-12-21. Article 17 of
Decree 342 defines qualifying non-fixed ads and addresses one-interaction
closing, immediate closing for static images, a maximum five-second wait for
moving images or video, and reporting or declining unsuitable ads. Article 18(2) of Decree 342 also addresses urgent removal for national-security
infringements. Review timeliness as well as the outer 24-hour limit. Article
23(7) of the consolidated Advertising Law addresses removal or blocking within
24 hours of a competent authority's request. Establish the applicable role
and trigger before using either test. Article 18(2) specifies a written or
electronic request from the Ministry of Culture, Sports and Tourism or a
competent authority under specialized law. Check this channel for the decree
test. Article 23(7) states the competent-authority trigger without that
channel wording. A failed or unknown decree-channel check does not resolve
the separate statutory test. For national-security content, assess timely
action as well as the 24-hour outer limit. Participants may act or coordinate
effective removal under Article 18(2). In the evaluator, `takedown` and
`urgent_takedown` use the decree channel check; `takedown_law` reviews the
separate statutory trigger. Article 8 of Law 51 specifies
2027-01-01 for Article 6(2) and 6(3)(đ, e, g, h, i), and 2027-07-01 for
Article 4(2–3). Verify the applicable date and any subsequent changes.

## Review scenarios

| ID | Scenario and role to establish | Observation to collect | Operational evidence |
| --- | --- | --- | --- |
| VN-01 | Fixed placement vs a non-fixed overlay; publisher | Test whether position/timing, obscured content and interruption meet the full Article 17 definition. A fixed placement is not automatically subject to that article's non-fixed timing rule. | Applicability needs review |
| VN-02 | Non-fixed static image; publisher | With test ads, measure whether a recognizable close control works with one interaction and without a waiting period. | Unverified |
| VN-03 | Non-fixed moving image/video; publisher | Measure time until effective close; compare with the five-second maximum and test one interaction, false controls and accessibility. | Unverified |
| VN-04 | Viewer reports or declines an unsuitable non-fixed ad; platform/provider | Check the visible route, instructions, intake, handling and response; a close button alone does not prove the reporting journey. | Unverified |
| VN-05 | Competent authority issues a synthetic takedown request; participants in online advertising | Check the competent authority and receipt timestamp under Article 23(7). For Article 18(2), separately verify the written/electronic request channel and authority, role, action or coordination, and removal timestamp. Review the urgent national-security provision separately. An ordinary viewer report is not the same trigger. | Unverified |
| VN-06 | Child-facing content; advertiser/publisher | Review synthetic creative, age context and potential impact; assess child-protection and data rules separately. | Specialist review needed |
| VN-07 | Potentially prohibited vs specially regulated product; advertiser/provider/publisher | Identify the exact product, check the prohibited list and sector-specific conditions and supporting documents; do not equate all regulated products with prohibited products. | Specialist review needed |
| VN-08 | Ad with a synthetic landing page and redirect; advertising service provider/publisher | Inspect destination and redirection, document monitoring/control by each role, and avoid visiting unsafe or real ad URLs during a test. | Unverified |
| VN-09 | Personal-data processing in ad delivery; controller/processor roles | Map purpose, fields, recipients, basis, notices and user rights; do not infer the legal basis or compliance solely from consent UI. | Specialist review needed |
| VN-10 | Online ad identification; applicable participant | Check whether the rendered ad is clearly distinguishable from surrounding content. | Unverified |

## Synthetic test conditions

In the repository, run `python tools/evaluate_vietnam_review_cases.py` and
`python -m pytest tests/test_vietnam_review_cases.py`. The 41 stipulated cases
exercise classification, close timing and interactions, report handling,
authority-request timing, urgent national-security handling, ad identification,
and specialist routing for children, products,
landing pages and personal data. Unknown facts remain unknown. The evaluator
uses reviewer-supplied scope and role facts for each duty and cannot establish legal
applicability or compliance. It does not simulate an actual authority request,
run a device, or verify an operational response. Collect the evidence above
and obtain specialist review where needed.

The repository also provides `npm ci`, `npx playwright-core install chromium`
and `npm run test:vietnam` for a local browser exercise at desktop and mobile
widths. It checks a fictional fixed slot and overlay, static and video close
controls, a fake close control, report feedback and destination mismatch using
a controlled clock. No live ad or authority service is contacted.
