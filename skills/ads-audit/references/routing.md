# Workflow routing

Select a mode from [modes](modes.md) using the requested outcome.

| Request | Route |
|---|---|
| Inspect a project quickly | quick-audit |
| Review SDK, consent and policy together | full-audit |
| Check a release candidate | pre-release |
| Analyze supplied revenue | revenue-review |
| Evaluate rendered placements | ux-review |
| Recommend placements | placement-plan |
| Compare previous findings | re-audit |
| Verify current policy | policy-update |

For a new monetization project, start with placement-plan and collect platform,
audience, markets and existing evidence. Recommend a strategy for confirmation.
For requested implementation, first record approved paths, branch and actions
and follow [scoped patches](scoped-patches.md). Dashboard writes require the
separate permissions described in the workflow. Read-only requests never
authorize source edits or dashboard writes. Load policy references for policy
questions and revenue tools for supplied metrics. For multiple platforms, assess
each platform separately and record shared assumptions.

For dashboard actions, read [dashboard permissions](dashboard-permissions.md)
and verify the account, environment and action-specific approval first.
