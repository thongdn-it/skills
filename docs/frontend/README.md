# Frontend Engineering skills

Install one skill from the repository after release:

~~~sh
npx skills add thongdn-it/skills --skill react-engineering -a codex
npx skills add thongdn-it/skills --skill nextjs-engineering -a codex
~~~

Install the group by repeating the skill selector:

~~~sh
npx skills add thongdn-it/skills --skill react-engineering --skill nextjs-engineering --skill frontend-ui --skill frontend-testing --skill frontend-review --skill frontend-ci --skill frontend-preview --skill frontend-container -a codex
~~~

Replace codex with the supported host name, such as antigravity. Use --global
for a user installation. For an unreleased candidate, use the local repository
path as the source. The old react-agent-skills repository and its commands
remain available. See [source review](source-review.md) for the mapping.

| Skill | Use |
| --- | --- |
| react-engineering | React state and typed API features |
| nextjs-engineering | Next.js routing and server boundaries |
| frontend-ui | Responsive and accessible UI |
| frontend-testing | Vitest, MSW and browser tests |
| frontend-review | Correctness, security, performance and SEO review |
| frontend-ci | Application checks and preview gates |
| frontend-preview | Authorized Vercel and Cloudflare previews |
| frontend-container | Local Docker packaging and health checks |

## Verify locally

From the repository root, install Python development dependencies as described
in [How to verify](../how-to-verify.md). For the fixture use Node 22.12 or newer:

~~~sh
cd tests/fixtures/frontend
npm ci
npx playwright install chromium
npm run lint
npm run typecheck
npm run test
npm run build
npm run test:e2e
~~~

From the repository root:

~~~sh
python tools/validate_skills.py
python skills/taskrudder/scripts/check_skill.py skills/taskrudder
python tools/check_frontend_install.py
python tools/check_frontend_mutation.py
python tools/check_frontend_review.py
python tools/check_frontend_package.py
python tools/check_frontend_providers.py --provider cloudflare
~~~

The install check requires skills CLI 1.11.0 in the npm cache. Populate it with
npx --yes skills@1.11.0 --version. The mutation check requires fixture
dependencies. The fixture's Vite API middleware is development only; the static
build needs a real API host to serve /api/items. See the fixture README for
local commands and limitations.

Preview deployment requires explicit authorization and provider configuration.
Production deployment, merge, rollback and public release require separate
approval. Record the exact candidate SHA, CI runs and independent reviewer
results before requesting human acceptance.

See the [local verification report](verification.md) and [review exercise](review-fixture.md).
The provider checks require the fixture build and browser installation.
The Vercel check also requires its CLI. For Docker verification, commit
the fixture and run `python tools/check_frontend_docker.py` with a running
Docker engine. Each skill has an independent release tag and dry run.
