# Skills.sh Pack Guide: React + Next.js (No Ads, No Cloud)

Status: **Preparation guide only** — **no pack has been created, uploaded, or published.**  
Target scope: Default `react` + `nextjs` web bundle, explicitly **excluding**
`ads-audit` (`--ads`) and all cloud skills (`--cloud vercel|cloudflare|aws|azure`).

## Pack contents (16 skills)

Resolved directly by:

```sh
npm exec -- frontend-skills install --dry-run --json --project /path/to/clean-project
```

| # | Skill | Group | Repository | Pinned Commit | License |
| --- | --- | --- | --- | --- | --- |
| 1 | `design-taste-frontend` | Common (all) | `Leonxlnx/taste-skill` | `bada7b70eb0c0f0d59ebfeac5c3022d54646b0eb` | MIT |
| 2 | `ui-ux-pro-max` | Common (all) | `nextlevelbuilder/ui-ux-pro-max-skill` | `08bf7cb659675b8a5a7957904bc36315f0f798fe` | MIT |
| 3 | `frontend-design` | Common (all) | `anthropics/skills` | `c82f95bc9d46711013adb11f692bcd915f559ce0` | Apache-2.0 |
| 4 | `anti-ui-slop` | Common (all) | `uizze/uizze` | `f313e5720d0f1c439f1733d66d48a5f71c6100c8` | Apache-2.0 (`SKILL.md`) / MIT (root) * |
| 5 | `vercel-react-best-practices` | React | `vercel-labs/agent-skills` | `18e8440f8e9eebe072fe1617bf19af957e942a97` | MIT (frontmatter; no root `LICENSE`) * |
| 6 | `vercel-composition-patterns` | React | `vercel-labs/agent-skills` | `18e8440f8e9eebe072fe1617bf19af957e942a97` | MIT (frontmatter; no root `LICENSE`) * |
| 7 | `web-design-guidelines` | Common (all) | `vercel-labs/agent-skills` | `18e8440f8e9eebe072fe1617bf19af957e942a97` | **No root `LICENSE`** * |
| 8 | `frontend-design-review` | Common (all) | `microsoft/skills` | `a50fc3f32c922763fef923d8ce4623fd5badbf73` | MIT |
| 9 | `playwright-cli` | Common (web) | `microsoft/playwright-cli` | `e21cc1fbaaff0f57dedc4e1a07f174978f729403` | Apache-2.0 |
| 10 | `web-perf` | Common (web) | `cloudflare/skills` | `632f781b4a1f889050af7dbf70e83375135ba1ad` | Apache-2.0 |
| 11 | `security-review` | Common (all) | `github/awesome-copilot` | `162f673bfd07588d9b5ae48517b5327cbe93dc54` | MIT |
| 12 | `review-and-refactor` | Common (all) | `github/awesome-copilot` | `162f673bfd07588d9b5ae48517b5327cbe93dc54` | MIT |
| 13 | `next-performance` | Next.js | `vercel/next.js` | `40c3657a2d2dd64ab172f9f18701205d61f07220` | MIT |
| 14 | `next-bundle-optimizer` | Next.js | `vercel/next.js` | `40c3657a2d2dd64ab172f9f18701205d61f07220` | MIT |
| 15 | `next-dev-loop` | Next.js | `vercel/next.js` | `40c3657a2d2dd64ab172f9f18701205d61f07220` | MIT |
| 16 | `seo-audit` | Auto (web) | `coreyhaines31/marketingskills` | `52e78c716af775e50b80f72025413872aa0b09b5` | MIT |

\* Items requiring license/attribution review before **republishing** files in a pack. See [release-prep.md](release-prep.md).

## Explicitly excluded

- **Ads**: `ads-audit` (`--ads` not set)
- **Cloud**: `deploy-to-vercel`, `workers-best-practices`, `wrangler`, `nextjs-on-cloudflare`, `aws-amplify`, `aws-sdk-js-v3-usage`, `azure-prepare`, `azure-validate`, `azure-deploy`
- **Optional non-OSS / high-risk**: `figma-implement-design` (`--figma`), `sentry` (`--monitoring`), `analytics` (`--analytics`), `gh-fix-ci` (`--ci`)
- **Other frameworks**: Vue, Angular, Svelte, React Native, Expo
- **Conditional**: `i18next-localization` (included automatically by the CLI **only** when the target project uses `i18next`)

## Steps to create a pack later (after separate owner approval)

1. Confirm license resolution for `uizze/uizze` (`anti-ui-slop`) and
   `vercel-labs/agent-skills` (`web-design-guidelines` and frontmatter-only MIT
   skills). If unresolved, link to upstream sources instead of redistributing
   those files.
2. Verify Apache-2.0 attribution/NOTICE preservation for `anthropics/skills`,
   `microsoft/playwright-cli`, and `cloudflare/skills`.
3. Preview the exact resolved command list without modifying the project:

   ```sh
   npm exec -- frontend-skills install \
     --dry-run --json \
     --agent codex \
     --project /path/to/react-nextjs-app
   ```

4. Rehearse installation into a temporary clean project directory and verify
   skill discovery with `skills@1.11.0` and the target agent host.
5. Only after explicit owner approval for public release, follow the Skills.sh
   pack creation workflow using the verified, license-cleared skill list and
   matching pinned commits.
