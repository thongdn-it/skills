---
name: frontend
description: Interactive coordinator that helps users pick web or mobile frameworks (React, Next.js, Vue, Angular, Svelte, React Native, Expo) and install curated frontend skills from their original repositories.
license: MIT
compatibility: Requires Python 3.11+, Node.js with npx, and network access for bundle installation.
---

# Frontend Skills

Match the user's language (English or Vietnamese). Installing this coordinator makes the guide and catalog available; upstream skills are downloaded only when the user asks to install the bundle. On first use, tell the user: “Ask your agent to install the frontend bundle.” (match the user's language).

## Workflow

1. Identify the target project directory and ask which agent and frameworks to use. Default to React, Next.js, and Codex. Offer Vue, Angular, Svelte, React Native, and Expo (Expo includes React Native). Offer project-local installation or global installation with project links, noting that global skills are shared across projects.
2. Offer optional groups:
   - **Audit & ASO:** Web Quality Audit (`--web-audit`, web/mixed), AI Search & Schema (`--ai-seo`, web/mixed), App Store / Google Play ASO (`--aso`), and Ads (`--ads`).
   - **Animation:** Motion (`--motion`, React/Next.js only), GSAP core + framework adapter (`--gsap`), and GSAP use cases (`--gsap-timeline`, `--gsap-scroll`, `--gsap-perf`, web/mixed).
   - **Infra & Ops:** Cloud (`--cloud`), Analytics (`--analytics`), Monitoring (`--monitoring`), Figma (`--figma`), and CI (`--ci`).
   The installer auto-detects `i18next` and includes `seo-audit` for web/mixed projects.
3. From this skill's directory (or using the absolute path to `scripts/install_frontend_skills.py`), run a dry-run preview first:

```sh
python3 scripts/install_frontend_skills.py --mode bundle --dry-run --json --project /path/to/app
```

   Repeat `--framework`, `--agent`, and `--cloud` as needed. Use `--web-audit`, `--ai-seo`, `--aso`, `--motion`, `--gsap`, `--gsap-timeline`, `--gsap-scroll`, `--gsap-perf`, `--analytics`, `--monitoring`, `--figma`, `--ci`, `--ads`, and `--global-link` (installs under `~/.agents/skills` and links into `.agents/skills`) when requested.
4. Show the selected skills, pinned sources, destination paths, and warnings (including offline vs API/MCP prerequisites and `prefers-reduced-motion` / cleanup notes for animation). Obtain explicit user approval, then run the same command without `--dry-run --json`. Report any failures or conflicts clearly.
5. Verify the installed skill directories in the target project and report the result.

## Safety rules

- Never overwrite existing skills or unknown/conflicting global skills.
- Global mode only reuses skills previously installed by this tool from the same pinned source; removing a global skill breaks its project links.
- Do not run upstream scripts, connect cloud accounts, or deploy during installation. Loading this skill alone does not authorize installation.
