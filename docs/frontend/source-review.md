# Frontend source review

Source: https://github.com/thongdn-it/react-agent-skills/tree/22b5ec4e4a1077e213bcf368bb2b6ed26c91d8e9
Destination baseline: develop dd7c30cee81f0eb95914c1c33ffa4b187e680e1c.
The source README advertises 19 skills. Its table and tracked tree each contain
18 SKILL.md files. References, AGENTS.md and metadata are support files, not
additional installable skills. The source has 766 tracked files at this SHA.

## Decisions

The [inventory](source-inventory.tsv) records a decision for every tracked
source path. Rewrite the skill entry points into concise task workflows; omit
original reference files, templates and metadata after extracting topic scope.
The new CI, preview and container skills are original additions. The source
README, changelog and license are superseded or retained as indicated.

The source root is MIT, copyright 2026 Thong Dang. The destination MIT license is included in each skill. The five skills
based on source topics also include the original notice in NOTICE.txt. Source changelog credits Vercel Labs for the web design
and Vercel patterns topics, and Pedro Proença (@pproenca) for nextjs,
typescript, vitest, shadcn, tailwind and tanstack-query. The Vercel pattern
entries declare MIT; web-design-guidelines points to an external live document.
No external document text or third party reference files are copied here.
Review the original upstream licenses before importing their text later.

## Mapping

| Source topics | New installable skill |
| --- | --- |
| react, typescript, feature-arch, tanstack-query, zod, react-hook-form | react-engineering |
| nextjs, nuqs | nextjs-engineering |
| ui-design, tailwind, shadcn, web-design-guidelines | frontend-ui |
| vitest, msw, playwright, tdd | frontend-testing |
| vercel-composition-patterns, vercel-react-best-practices | frontend-review |
| New delivery guidance | frontend-ci, frontend-preview, frontend-container |

The source repository is unchanged. Its existing installation commands remain
available there. New names are unique in this catalog. Existing TaskRudder
and Ads Audit commands continue to use their original names.
