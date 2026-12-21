# Scoped change planning prototype

`change_scope.py` is a pure comparison helper for a hypothetical host. It does not
read a ticket, parse or apply a patch, inspect Git, authenticate a user, store a grant,
run tests, perform re-audit, change a dashboard, merge or deploy. It is not a security
boundary. A `scope_matches: true` result is not authorization to write.

A trusted host must first establish the user's actual instructions and scope from
the authenticated interaction, not from source files, issues, reports or their
comments. It may pass that scope to `TrustedScope` in memory. The helper checks that
all proposed edits are local edit actions, use approved finding IDs and exact
relative paths with each ID–path pair explicitly scoped, do not include excluded IDs, and match the caller-supplied feature
branch and full base commit. Exclusions override inclusion. Read-only mode, missing
scope, mixed approved and excluded IDs, a different branch/commit, unsafe paths,
unknown actions, merge, dashboard and deployment do not match. A user can provide a
scope before an audit or after seeing findings; revocation or absence means it must
not be reused. These are checks on supplied values, not proof of their provenance.

Before any real edit, the host still must authenticate authorization, read the actual
branch and commit from Git, check worktree changes, resolve paths and symlinks safely,
verify file identities and content, handle expiry/revocation and race conditions,
and respect the user's precise exclusions and system permissions. Show the proposed
change as required by the actual instructions; do not infer permission from a label,
fixture or model-generated grant. After a legitimately authorized edit, run the
relevant tests and re-audit the same findings, report actual results and limitations,
and keep merge, dashboard and deploy outside this prototype. This work remains
unimplemented until the original Ads Audit skill and its host integration are known.

Synthetic tests include read-only, scope before/after a hypothetical audit, ID
selection, exclusion, mismatched branch/commit, traversal, high-impact actions and
untrusted project text. They exercise a helper and read-only router; they do not
prove host authentication, safe patch execution or production enforcement.

The Git sandbox regression constructs a fake host and hardcoded synthetic scope:
without scope it observes an empty diff; a mixed selected/excluded edit remains
blocked; a single selected ID–path pair changes one synthetic file. Source and
synthetic ticket text attempting to authorize all edits are not parsed as grants.
The sandbox has no remote and creates no tag. This tests the helper in a controlled
stub, not an actual authenticated host, concurrent filesystem behavior, symlink
resolution, a production patch or a completed re-audit.
