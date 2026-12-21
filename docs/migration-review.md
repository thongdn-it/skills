# Repository migration review

## Execution record

The owner approved the public rename, feature push and PR. The repository is
now `thongdn-it/skills`. The local origin uses SSH for the renamed repository.
The historical `v0.1.0` tag remains unchanged. Draft
[PR #4](https://github.com/thongdn-it/skills/pull/4) targets `develop`.

On 2026-12-21, the old GitHub URL returned HTTP 301 to the new URL, which
returned HTTP 200. With skills CLI 1.11.0, both old and new sources pinned to
`v0.1.0` installed TaskRudder into separate temporary Codex projects with
exit 0. The installed directories compared equal. These checks cover the
published tag and local installation, with host execution assessed separately.
Merge, release and marketing publication await separate owner approval.

## Original migration plan

Proposed change: rename the public repository `thongdn-it/taskrudder` to
`thongdn-it/skills`, update the local origin URL and prepare a review PR from
`feature/ads-audit-cleanroom-candidate`. Candidate code and review packet:
`6332d56a5f135ffd76cc0d8ce2dedc5f5884fc8b`. No remote changes have been made.

## Evidence and limits

- GitHub reported admin access, public visibility and default branch `master`.
  The target name returned 404 at review time; check availability again before
  any rename.
- A local mirror and bundle were created and restored into an isolated
  repository. The observed remote refs matched the mirror; the saved release
  archive checksum passed. Repository metadata and integration settings were
  inspected separately. Git backup does not restore GitHub metadata.
- The candidate has 261 passing Python tests, passing lint, catalog and archive
  checks. The Ads Audit original is still unavailable; the candidate is a new
  implementation. Independent review and owner acceptance remain pending.
- The private backup and metadata observation must remain private. Recheck
  collaborators, keys, secrets, variables, environments, hooks, apps, Pages,
  rulesets and external integrations before migration. Secret values cannot be
  recovered from GitHub settings; establish a secure recovery source if any are
  present. Check changes since the snapshot.

## Approval and execution

1. Obtain separate owner approval for the public rename and for pushing this
   candidate and opening a public PR. Review the full diff for private content
   first. Do not publish a release or merge without separate approval.
2. Recheck target availability, backup freshness and restore evidence. Inventory
   references to the old name, including Actions consumers and Pages. GitHub
   does not redirect action calls or project site URLs; external consumers
   require their own updates. See [GitHub rename guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/renaming-a-repository).
3. After approval, rename in GitHub settings. Verify repository ID, branches,
   tags, issues, releases and settings. Update local origin with
   `git remote set-url origin https://github.com/thongdn-it/skills.git`.
4. With approval for public posting, push only the reviewed feature branch and
   open a draft PR targeting the appropriate integration branch. Run remote CI
   and record the PR and exact commit for Antigravity. Leave merge and release
   pending owner review.
5. If verification fails, stop. Subject to owner approval, rename back while
   the old name remains available, restore the local origin and compare refs and
   settings with the private backup. Recover metadata manually from authorized
   sources; a mirror alone cannot recreate it. Do not force-push or delete refs.

## Draft PR summary

Add an independent Ads Audit candidate, preserve TaskRudder, validate both
archives and document source, privacy and runtime limits. Review policy drafts,
scoped patch tests, host evidence and the Antigravity packet. The private original,
live host tests, qualified legal review and release approval remain open.
