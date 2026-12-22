# Thong Dang Skills identity

## Project icon

[Project icon](project-icon.png) and [dark-background variant](project-icon-dark.png)
show stacked skill documents with a code symbol and blue folded corner. These
AI-generated PNGs are used in the root README. The wordmarks and earlier marks
remain available for existing materials.

Owner direction: minimal, geometric, monochrome. The primary mark and
composition 01 are the recommended starting point. Compositions 02 and 03
remain alternate layouts for review. Publication and trademark clearance
remain pending.

Three alternate social-preview compositions share a flat, single-colour mark made
from two open interlocking paths. The TaskRudder icon suggests a rudder; the Ads
Audit icon represents the local candidate skill. `preview.html` contains editable text and vector artwork;
`mark.svg`, `favicon.svg` and `icon-*.svg` are standalone vectors. Draft banner
and previews use system Arial/Helvetica and simple vector shapes. No external
images or logos were incorporated. This is not a trademark, similarity or font
licensing clearance; the owner must review rights and distinctiveness before use.

- `social-one.png`, `social-two.png`, `social-three.png`: 1280×640.
- `banner-1500x500.png`: 1500×500 based on the first composition.
- `mark.svg`: currentColor mark; set a contrasting color in its host. The favicon
  includes light/dark media styling. The adjacent visible text should label a logo
  link; use an accessible name for a mark-only link.

GitHub recommends a social preview at 1280×640 and under 1 MB; verify current
[GitHub guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
before uploading. On 2026-12-21 the artwork was inspected in Chrome headless at
full size; the mark was inspected at 16 px and the skill icons at 32 px on light
and dark backgrounds. This is a visual check by Codex, not independent review,
physical-device testing or acceptance. Small icon shapes, full type and wording
remain subject to owner review. Assets are drafts, not published or applied to GitHub.

Re-export using a reviewed `playwright-core@1.66.1` in a disposable directory:

```sh
PLAYWRIGHT_MODULE=/tmp/dev-539-browser/node_modules/playwright-core \
CHROME_EXECUTABLE='/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' \
node resources/brand/export.cjs
```

To regenerate only the light-coloured icons for dark backgrounds, add
`--dark-icons-only` to the export command.

Actual fonts and rendering can vary across machines. Reinspect outputs after export.

## Usage

Use #141414 on #f6f6f1 or reverse the two colours for dark surfaces. Keep the
mark proportions intact and leave at least one path thickness of space around
it. Use the standalone favicon at small sizes. Avoid gradients, shadows and
additional colours. Skill icons share the same single-colour treatment.

## Exported marks

- [Wordmark](wordmark.svg) and [dark-background wordmark](wordmark-dark.svg)
  are 500 × 96 SVGs with matching PNG exports.
- [Collection mark](mark.png), [TaskRudder icon](icon-taskrudder.png) and
  [Ads Audit icon](icon-ads-audit.png) are transparent 512 × 512 PNGs.
  Their editable vectors are `mark.svg`, `icon-taskrudder.svg` and
  `icon-ads-audit.svg`. Use the matching `*-dark.png` exports on dark
  backgrounds. The SVG paths use `currentColor` when embedded inline.
- The wordmarks use system sans-serif fonts. Verify text rendering after
  re-exporting on another machine.

To export only the marks, run `node resources/brand/export.cjs --icons-only`
with the same environment variables shown above. All artwork remains subject
to owner review and trademark clearance before external use.

## Public-file checks

The repository checker inspects PNG structure and bounded text metadata.
It reports other ancillary chunks for manual review. This check does not
establish copyright or trademark clearance. Review asset provenance and
permissions before publication.
