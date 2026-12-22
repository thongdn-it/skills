# Frontend Skills 0.1.0-rc.1 (Draft — Unreleased)

Status: **Local release preparation only.** Not pushed, PR'd, merged, tagged,
packed, or published. Historical tag `v0.1.0` remains unchanged.

## Highlights

- Added `skills/frontend/SKILL.md`, a safe wrapper skill guiding users to
  preview and install the `frontend-skills` CLI from GitHub or a local checkout
  without auto-installing when loaded.
- Multi-source upstream catalog (`catalog/frontend-sources.json`, `skills@1.11.0`)
  pinning 22 repositories at full 40-character commits.
- Default `react` + `nextjs` bundle with automatic web SEO/browser tools and
  conditional `i18next` detection, keeping Ads and cloud skills opt-in.
- Pre-release license/warning audit and React + Next.js Skills.sh pack guide
  (excluding Ads and cloud skills).

## Pre-release gates still open

- Resolve license/attribution review items (`uizze/uizze`,
  `vercel-labs/agent-skills`, and `angular/skills` if redistributed).
- Obtain owner confirmation on DEV-569 scope alignment, push/PR approval, and
  separate release/publication approval.
- Run GitHub CI and independent Antigravity testing on the final pushed commit.
- Obtain human acceptance before marking DEV-569 Done.

## Install preview (after release/ref is approved)

```sh
npm exec -- frontend-skills install --dry-run --json --project /path/to/app
```

See [frontend release prep](../docs/frontend/release-prep.md) and
[Skills.sh pack guide](../docs/frontend/skills-sh-pack.md).
