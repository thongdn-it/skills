# Vietnam advertising research and test scenarios (draft)

Reference date: 2026-12-21. These are research and test-design notes, not findings
about any real application. All related rule records are `UNVERIFIED`. Identify the
actual operator's role, audience, format, target geography and evidence before
assessing applicability. The scenarios below are **NOT RUN**; synthetic examples do
not prove legal compliance, and static code alone cannot verify runtime ad behavior.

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
moving images or video, and reporting or declining unsuitable ads. Article
23(7) of the consolidated Advertising Law addresses removal or blocking within
24 hours of a competent authority's request. Establish the applicable role
and trigger before using either test. Article 8 of Law 51 specifies
2027-01-01 for Article 6(2) and 6(3)(đ, e, g, h, i), and 2027-07-01 for
Article 4(2–3). Verify the applicable date and any subsequent changes.

## Proposed synthetic cases

| ID | Scenario and role to establish | Observation to collect | Draft outcome |
| --- | --- | --- | --- |
| VN-01 | Fixed placement vs a non-fixed overlay; publisher | Test whether position/timing, obscured content and interruption meet the full Article 17 definition. A fixed placement is not automatically subject to that article's non-fixed timing rule. | NOT RUN; applicability needs review |
| VN-02 | Non-fixed static image; publisher | With test ads, measure whether a recognizable close control works with one interaction and without a waiting period. | NOT RUN |
| VN-03 | Non-fixed moving image/video; publisher | Measure time until effective close; compare with the five-second maximum and test one interaction, false controls and accessibility. | NOT RUN |
| VN-04 | Viewer reports or declines an unsuitable non-fixed ad; platform/provider | Check the visible route, instructions, intake, handling and response; a close button alone does not prove the reporting journey. | NOT RUN |
| VN-05 | Competent authority issues a synthetic takedown request; participants in online advertising | Check verified request, receipt timestamp, applicable role, block/removal timestamp and 24-hour requirement. An ordinary viewer report is not the same trigger. | NOT RUN |
| VN-06 | Child-facing content; advertiser/publisher | Review synthetic creative, age context and potential impact; assess child-protection and data rules separately. | NOT RUN; specialist review |
| VN-07 | Potentially prohibited vs specially regulated product; advertiser/provider/publisher | Identify the exact product, check the prohibited list and sector-specific conditions and supporting documents; do not equate all regulated products with prohibited products. | NOT RUN; specialist review |
| VN-08 | Ad with a synthetic landing page and redirect; advertising service provider/publisher | Inspect destination and redirection, document monitoring/control by each role, and avoid visiting unsafe or real ad URLs during a test. | NOT RUN |
| VN-09 | Personal-data processing in ad delivery; controller/processor roles | Map purpose, fields, recipients, basis, notices and user rights; do not infer the legal basis or compliance solely from consent UI. | NOT RUN; specialist review |

No current ad scanner, automatic enforcement, test-ads device run, real authority
request, production modification or independent reviewer result is represented here.
