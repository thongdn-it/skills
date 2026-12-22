# Frontend Skills Release Preparation — License & Warning Audit

Status: **Local release preparation (unreleased)** — DEV-569  
Base commit: `d6e182cc00fd89956c1581d974c0896c75b9032e`  
Historical tag preserved: `v0.1.0`

## Scope

This document audits all 22 upstream sources pinned in
[catalog/frontend-sources.json](../../catalog/frontend-sources.json)
(`installer`: `skills@1.11.0`) and proposes actions to complete before any
public release, tag, or redistributed Skills.sh pack.

## License & Security Matrix

| Repository | Pinned Commit | License in Catalog | Risk / Finding | Default React+Next.js? |
| --- | --- | --- | --- | --- |
| `Leonxlnx/taste-skill` | `bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb` | MIT | Standard permissive | Yes (`design-taste-frontend`) |
| `nextlevelbuilder/ui-ux-pro-max-skill` | `08bf7cb659675b8a5a7957904bc36315f0f798fe` | MIT | Standard permissive | Yes (`ui-ux-pro-max`) |
| `anthropics/skills` | `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 | Preserve Apache-2.0 notice if redistributed | Yes (`frontend-design`) |
| `uizze/uizze` | `f313e5720d0f1c439f1733d66d48a5f71c6100c8` | Apache-2.0 (`SKILL.md`) / MIT (root `LICENSE`) | **MEDIUM (License mismatch)** — verify Apache-2.0 attribution/NOTICE vs MIT before redistribution | Yes (`anti-ui-slop`) |
| `vercel-labs/agent-skills` | `18e8440f8e9eebe072fe1617bf19af957e942a97` | MIT in frontmatter for 3 skills; no root `LICENSE` | **HIGH (Redistribution gap)** — no root `LICENSE`; `web-design-guidelines` and `deploy-to-vercel` lack root license | Yes (`vercel-react-best-practices`, `vercel-composition-patterns`, `web-design-guidelines`); `deploy-to-vercel` opt-in cloud |
| `microsoft/skills` | `a50fc3f32c922763fef923d8ce4623fd5badbf73` | MIT | Standard permissive | Yes (`frontend-design-review`) |
| `microsoft/playwright-cli` | `e21cc1fbaaff0f57dedc4e1a07f174978f729403` | Apache-2.0 | Preserve Apache-2.0 notice if redistributed | Yes (`playwright-cli`) |
| `cloudflare/skills` | `632f781b4a1f889050af7dbf70e83375135ba1ad` | Apache-2.0 | Preserve Apache-2.0 notice; deploy skills (`wrangler`, `nextjs-on-cloudflare`) carry higher runtime risk | Yes (`web-perf` only); cloud skills opt-in |
| `github/awesome-copilot` | `162f673bfd07588d9b5ae48517b5327cbe93dc54` | MIT | Standard permissive | Yes (`security-review`, `review-and-refactor`) |
| `vercel/next.js` | `40c3657a2d2dd64ab172f9f18701205d61f07220` | MIT | Standard permissive | Yes (`next-performance`, `next-bundle-optimizer`, `next-dev-loop`) |
| `vuejs-ai/skills` | `198f0cd8f7f9c0a3d9b566ccc16de6677519ee78` | MIT | Standard permissive | No (`--framework vue`) |
| `angular/skills` | `222582e10e0e7cee2ed521e57c6fd5ea951aa7f4` | MIT (`SKILL.md` frontmatter); no root `LICENSE` | **MEDIUM (Redistribution gap)** — verify upstream root license terms before redistribution | No (`--framework angular`) |
| `sveltejs/ai-tools` | `32e081d9b0e5f444bbdfda1cdad6a67a57275692` | MIT | Standard permissive | No (`--framework svelte`) |
| `callstackincubator/agent-skills` | `59e9d17446a248b21d86f078fcd0bd2d36db1ca4` | MIT | Standard permissive | No (`--framework react-native`) |
| `callstack/react-native-testing-library` | `e2d987e3a7bdd16ce906efb9173b415ab06fcaa1` | MIT | Standard permissive | No (`--framework react-native`) |
| `expo/skills` | `759923e0f388dbdab41d014a47fbf87a74bf6621` | MIT | Standard permissive | No (`--framework expo`) |
| `coreyhaines31/marketingskills` | `52e78c716af775e50b80f72025413872aa0b09b5` | MIT | Standard permissive | Yes (`seo-audit` auto for web); `analytics` opt-in |
| `i18next/i18next-cli` | `283912929a61ccbb3a123c6680c5a28623f92ce0` | MIT | Standard permissive | Conditional (auto only if `i18next` detected) |
| `openai/skills` | `49f948faa9258a0c61caceaf225e179651397431` | Apache-2.0 (`sentry`, `gh-fix-ci`); **Figma Developer Terms** (`figma-implement-design`) | **HIGH (Security + License)** — `sentry/SKILL.md` contains `curl https://cli.sentry.dev/install -fsS \| bash`; `figma-implement-design` is non-OSS | No (all opt-in flags) |
| `aws/agent-toolkit-for-aws` | `926b7356d4d79374f583fa3415092c36ae60da11` | Apache-2.0 | Preserve Apache-2.0 notice; cloud deploy/SDK risk | No (`--cloud aws`) |
| `microsoft/azure-skills` | `c1ec25e7d32522928a97abf20247435bb4773378` | MIT | Cloud deploy/validation risk | No (`--cloud azure`) |
| `thongdn-it/skills` | `eb48a1195f650d9285d6d846ddf457db22e245ec` | MIT | First-party skill; update pin only when `ads-audit` release tag is intentional | No (`--ads`) |

## Key Findings & Pre-release Remediation Proposals

1. **Non-OSS license in optional catalog (`openai/skills` `figma-implement-design`) — HIGH for redistribution**
   - *Proposal*: Never bundle `figma-implement-design` into any redistributed pack or default install. Keep it strictly opt-in via `--figma` with the CLI warning displayed, and consider requiring an explicit acknowledgment or upstream link-only documentation in future releases.

2. **Piped remote shell installer in optional skill (`openai/skills` `sentry`) — HIGH security warning**
   - *Proposal*: Keep `sentry` strictly opt-in via `--monitoring`. Surface the `curl ... | bash` warning prominently in both `--dry-run` output (already done) and docs (done). Recommend users verify Sentry CLI checksums / official package manager installs instead of running piped shell commands.

3. **Missing root `LICENSE` file in `vercel-labs/agent-skills` (and `angular/skills`) — HIGH/MEDIUM for redistribution**
   - *Proposal*:
     - Before creating a **redistributed** Skills.sh pack containing `web-design-guidelines`, confirm upstream licensing from Vercel or obtain maintainer clarification on `vercel-labs/agent-skills`.
     - If clarity is not available before release, keep the catalog as a **direct-from-upstream installer** (users fetch from `vercel-labs/agent-skills` at the pinned SHA themselves) rather than republishing the skill files in a third-party pack, or exclude `web-design-guidelines` from the pack.
     - Same review applies to `angular/skills` before any redistributed pack includes `angular-developer`.

4. **Dual/conflicting license metadata in `uizze/uizze` (`anti-ui-slop`) — MEDIUM**
   - *Proposal*: Treat `anti-ui-slop` under the stricter notice requirement (include both MIT root license reference and Apache-2.0 attribution/NOTICE check) until upstream reconciles `SKILL.md` vs root `LICENSE`. Verify before republishing in a pack.

5. **High-risk cloud deployment skills (`deploy-to-vercel`, `wrangler`, `nextjs-on-cloudflare`, `aws-amplify`, `azure-deploy`) — Operational risk**
   - *Proposal*: Keep all cloud skills strictly opt-in via `--cloud <name>`. Exclude all cloud skills from the default React + Next.js bundle and Skills.sh pack.

6. **Independent release hygiene before cutting a tag**
   - Obtain owner sign-off on the updated DEV-569 scope (multi-source catalog + CLI wrapper instead of the earlier 8 authored skills).
   - Run full GitHub CI (`pytest`, `ruff`, catalog validator, TaskRudder check, `npm run test:frontend`) on the exact candidate commit after push/PR approval.
   - Complete independent Antigravity review/testing and human acceptance before merging or tagging `frontend-v0.1.0`.
   - Keep historical tag `v0.1.0` untouched.
   - Note: This audit only inspected local catalog metadata and pinned notes; it did **not** re-fetch or legally audit every upstream repository's full source tree or transitive dependencies.
