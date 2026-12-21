# Viewport geometry prototype

`viewport_geometry.py` calculates geometry from **user-supplied synthetic or
observed rectangles**. It does not capture screens, connect to an ad SDK, make
requests, inspect a live app, decide whether a rectangle is really an ad, or make
an accessibility, UX or legal determination. Example:

```sh
python resources/prototypes/ads-audit/viewport_geometry.py tests/fixtures/viewport/synthetic-mobile.json
```

Input is a JSON object with `device` (`desktop_web`, `mobile_web` or `app`), a
`viewport` width/height, and explicit `ads` and `controls` lists. Rectangles have
unique non-sensitive `id`, integer `x`, `y`, `width`, `height`. Use one consistent
coordinate system in screenshot pixels, with viewport origin at top-left. Negative
coordinates are permitted and clipped; dimensions must be positive. Empty lists
mean the observer actually supplied none; missing lists or invalid/zero viewport
are errors, not evidence of zero advertising. Duplicate JSON keys are rejected.

For one snapshot, the tool reports visible ad count, union area clipped to the
viewport, percentage of viewport covered by the union, and overlaps between supplied
ad and control rectangles. Overlapping ads are not double-counted in the union.
Overlap pairs and the union of their intersections are distinct: a pairwise sum can
be larger than the overlap union. The output reports `NOT_ASSESSED` and makes no
recommendation. Rectangle IDs and results can still be sensitive; redact before
sharing.

A rectangle is a coarse bounding box. Transparency, z-index, irregular shapes,
overlays, dynamic motion, scroll, visibility, accessibility targets and actual tap
behavior are not measured. Ads or controls omitted from input are invisible to this
tool. A close button may legitimately be inside an ad; an overlap alone does not
prove an accidental click or violation, and no overlap does not prove safety. This
is viewport area coverage for a single instant, not page-height ad density,
viewability, CLS or a universal policy threshold. Use real test ads and measured
screens at relevant sizes and states, including loading/no-fill, before review.
Google's [AdSense placement guidance](https://support.google.com/adsense/answer/1346295?hl=en)
discusses proximity to controls; its [GPT layout-shift guidance](https://developers.google.com/publisher-tag/guides/minimize-layout-shift)
discusses asynchronous movement. Applicability depends on the actual product and
current policy; no provider rule is encoded here.

For each reviewed placement, record: synthetic/redacted placement ID; platform,
viewport and app/build/ref; evidence and source/date; observed task and state;
measured metrics and gaps; proposed **KEEP**, **MOVE**, **REMOVE** or **EXPERIMENT**;
rationale and owner; test plan and UX guardrails; result and rollback. These choices
are human review inputs, not outputs of this geometry tool. Record `UNKNOWN` or
`NOT_RUN` when evidence is unavailable. Do not modify production or launch a live
experiment without the applicable authorization.

The included tests use synthetic coordinates labelled as desktop, mobile web and
app; they do not constitute device tests. Integration with the original Ads Audit
skill and actual desktop/mobile/app observations remains pending.
