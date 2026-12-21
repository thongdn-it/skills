# Candidate verification

Local execution on the current workspace, 2026-12-21 UTC. This report records
local evidence only. GitHub CI and independent Antigravity review remain pending.

| Check | Result |
| --- | --- |
| Source inventory | 18 skills, 766 tracked files at the pinned source SHA |
| Catalog validator | PASS |
| TaskRudder discovery | PASS |
| Python pytest | 562 passed, 13 subtests passed |
| Ruff | PASS |
| Selective install | PASS: single, group and global; repeated install and existing sentinel |
| React and Next lint, typecheck, build | PASS |
| Vitest and MSW | 4 passed |
| Playwright | 10 passed across React and Next |
| Accessibility | Axe no violations at narrow width with enlarged text; keyboard filter checked |
| Mutation | Filter fault detected, restored tests passed twice |
| Review exercise | Stale response defect detected in isolated copy; clean control passed |
| Preview preflight | Missing permission and production target rejected |
| Docker | Dockerfile and health route prepared; runtime unavailable locally |
| Vercel / Cloudflare | No authorized target or deployment evidence |
| GitHub Actions | Workflow prepared; no remote run yet |
| Release and legacy navigation | Await separate approval, remote checks and human acceptance |

Screenshots of the new synthetic UI: [React narrow](screenshots/react-narrow.png),
[React wide](screenshots/react-wide.png), [Next narrow](screenshots/next-narrow.png),
[Next wide](screenshots/next-wide.png). There was no prior UI for a before image.
The browser tests use development servers; the production builds were checked
separately. Vite's static output requires an API host for the filter endpoint.
The browser checks do not establish full accessibility conformance.

Reproduce with the commands in the [frontend guide](README.md) and:

~~~sh
python tools/check_frontend_review.py
~~~

The review script uses an isolated temporary copy and requires Chromium.
No hosted environment, public release, merge or production operation was run.
