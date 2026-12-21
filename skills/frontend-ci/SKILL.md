---
name: frontend-ci
description: Create GitHub Actions checks for frontend applications and gated previews. Use for app CI, lockfile builds and preview gates; skip publishing skill packages.
---

# Frontend Ci

1. Inspect Node version, package manager, lockfile and scripts. Use the matching frozen install command.
2. Run lint, typecheck, unit, integration, build and browser tests. Upload sanitized reports on failure with limited retention.
3. Start with contents read permissions. Keep untrusted PR code away from secrets and privileged runners; avoid pull_request_target for code execution.
4. Gate preview jobs on successful checks and an explicitly authorized environment. Require separate approval for production.
5. Validate a passing and failing PR; verify skipped deployment when checks or authorization fail. Record run links and SHA.

## References

Related repository workflows: .github/workflows/ci.yml. App workflow examples live in [references/workflow.md](references/workflow.md).
