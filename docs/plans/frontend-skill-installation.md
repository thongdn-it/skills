# Frontend skill installation plan

## Goal

Keep this repository small. Publish one `frontend` coordinator skill with a catalog of upstream skills. Install selected skills directly from their original repositories, preserving their original files and licenses.

## Current state

- The original repository contains `frontend`, `taskrudder` and `ads-audit`.
- The current feature branch has 43 upstream skill copies staged across roughly 1,100 files. These copies are outside the desired design. Review the staged diff and remove only the vendored copies and their snapshot tooling in the implementation phase, preserving unrelated work.
- `catalog/frontend-sources.json` already records upstream repositories, paths, pinned revisions and licensing information.
- `tools/install_frontend_skills.py` and `bin/frontend-skills.mjs` already provide an upstream installer with framework and optional group flags.

## CLI limitation

The stock `npx skills add thongdn-it/skills` discovers skills in that repository. Selecting `frontend` installs its files. The CLI does not document dependency installation or execution of an install hook from SKILL.md. A separate installer invocation is needed to download skills from other repositories. See the [Skills CLI commands](https://github.com/vercel-labs/skills/blob/main/docs/commands.md).

## Agreed flow

1. User runs `npx skills add thongdn-it/skills` and selects `frontend`.
2. When asked to install the frontend bundle, the agent reads the catalog and offers framework selection. React and Next.js are the defaults. React Native and Expo are selectable together. Cloud, ads and other optional groups remain selectable.
3. The agent invokes the installer after the user asks to install the bundle. Preview selected skills and upstream sources before downloading from pinned upstream revisions. Group requests by repository and report failures clearly.
4. Keep the catalog accessible to the installed coordinator or fetch it from the matching repository revision. Do not rely on files available only in a repository checkout.

## Implementation tasks

1. Audit the staged diff and remove only the upstream copies and snapshot-only changes. Retain original skills, installer and catalog.
2. Package the catalog and installer access needed by the installed frontend skill. Document how to run from an installed skill and from a checkout.
3. Verify the installer handles selection, pinned sources, licensing, existing skills, dry runs, errors and project destinations. Global installation remains outside the initial scope.
4. Update English and Vietnamese READMEs and the frontend guide with the two-step flow and the CLI limitation.
5. Test discovery in a clean temporary directory, confirm only repository-owned skills are offered, then test a selected upstream installation and verify actual skill files. Run catalog validation, TaskRudder discovery, tests and lint as applicable.
6. Follow the repository Git Flow, record candidate commit and checks, and request independent Antigravity testing. Publication and Jira completion require the applicable approvals.

## Acceptance criteria

- No vendored upstream skill trees are committed.
- Selecting `frontend` installs a coordinator that can access the catalog outside the repository checkout.
- The documented workflow downloads selected upstream skills from their original pinned sources.
- Defaults and optional groups match the user's choices, and failures do not silently report success.
- Documentation clearly distinguishes selecting the coordinator from downloading its dependencies.

## Decision

Use the agent to initiate installation when the user asks to install the frontend bundle. Selecting `frontend` in the Skills CLI installs the coordinator. The agent then helps select and download the upstream skills through the installer. No installation runs merely because the skill was selected or loaded.

## Approval

The plan is ready for review. Implementation starts only after the user explicitly requests it.
