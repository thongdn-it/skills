# Candidate verification

Local execution on the current workspace, 2026-12-21 UTC. This report records
local evidence only. GitHub CI remains pending.

| Check | Result |
| --- | --- |
| Source inventory | 18 skills, 766 tracked files at the pinned source SHA |
| Catalog validator | PASS |
| TaskRudder discovery | PASS |
| Python pytest | 564 passed, 13 subtests passed |
| Ruff | PASS |
| Selective install | PASS: single, group and global; repeated install and existing sentinel |
| React and Next lint, typecheck, build | PASS |
| Vitest and MSW | 4 passed |
| Playwright | 10 passed across React and Next |
| Accessibility | Axe no violations at narrow width with enlarged text; keyboard filter checked |
| Mutation | Filter fault detected, restored tests passed twice |
| Review exercise | Stale response defect detected in isolated copy; clean control passed |
| Preview preflight | Missing permission and production target rejected |
| Docker | PASS on commit a1adedc3f46f7d7c30a162462b32dee1ae75e49c using isolated Colima. Health, restart, non root user, route reload and missing configuration verified |
| Vercel / Cloudflare | Local Vercel, Pages and Workers runtime checks passed for route reload, filtering and missing configuration. Hosted deployments await authorized targets |
| GitHub Actions | Workflow prepared; no remote run yet |
| Release archives | PASS for eight deterministic archives and version plans |
| Dependency audit | npm audit reported zero vulnerabilities after updating Wrangler |
| Release and legacy navigation | Await separate approval, remote checks and human acceptance |

Screenshots of the new synthetic UI: [React narrow](screenshots/react-narrow.png),
[React wide](screenshots/react-wide.png), [Next narrow](screenshots/next-narrow.png),
[Next wide](screenshots/next-wide.png). The synthetic starting screen is shown
at [narrow](screenshots/react-before-narrow.png) and
[wide](screenshots/react-before-wide.png) widths.
The browser tests use development servers; the production builds were checked
separately. Vite's static output requires an API host for the filter endpoint.
The browser checks do not establish full accessibility conformance.

Reproduce with the commands in the [frontend guide](README.md) and:

~~~sh
python tools/check_frontend_review.py
~~~

The review script uses an isolated temporary copy and requires Chromium.
No hosted environment, public release, merge or production operation was run.

For a clean rehearsal from a committed candidate, run
`python tools/check_frontend_pipeline.py --vercel --report pipeline-results.json`.
It installs the skills for Antigravity in a temporary project, installs frozen
dependencies, runs the frontend checks and starts local provider runtimes.
It requires the skills CLI in the npm cache and Chromium for Playwright.
The report records the commit and each step. Automatic model activation still
requires a host session. The GitHub workflow files and app example also passed
actionlint locally.

The Docker image was tagged with the tested commit. Its local image ID was
sha256:4183d9041afb16a4253fbe397287e781c259ce4af6bd02557ef504971140fb83.
The isolated runtime was stopped after testing. An initial restart test used
the old dynamically allocated port. The script now reads the port after each
restart and passed on the listed commit.

Vercel CLI 59.3.0 and Wrangler 4.176.2 served the local React fixture.
Each runtime passed browser navigation, filtering and the missing configuration
retry case. The Next app also builds and passes the local container check.
Automatic skill activation during feature implementation remains unverified.

After building the fixture, run `python tools/check_frontend_providers.py` for
local provider checks. Vercel CLI must be installed for the Vercel check.
Use `--provider cloudflare` for Pages and Workers alone. The Docker check
requires a running Docker engine and a committed fixture. Run
`python tools/check_frontend_docker.py` to build a SHA tagged image, check
health and restart, and verify the missing configuration response. The script
removes its test containers and retains the image locally.

Run `python tools/check_frontend_package.py` to verify deterministic archives
for all eight skills. The manual release workflow packages a selected skill
and plans its tag without publishing.

## Independent review and rework

Antigravity reviewed commit 14abe627fbebe0ebf440cdb83fc25b70c71b7b17.
Its focused install, mutation, review, frontend lint, types, build and 10
browser checks passed. Its system Python lacked PyYAML, so it did not run the
catalog validator or Python suite. The author ran those checks in an isolated
Python environment as recorded above.

The reviewer found a truncated baseline SHA and a Vite config import warning.
The follow-up corrects the SHA and uses an explicit TypeScript extension.
Frontend lint, typecheck, unit tests, builds and all 10 browser tests passed
after the fix. The isolated review exercise also passed. Antigravity noted a
redundant loading assignment; it is retained to show loading immediately on
input before the effect runs.
