# Changelog

## 0.1.0

- Add `skills/frontend/SKILL.md` wrapper skill guiding safe `frontend-skills`
  CLI installation from GitHub or a local checkout without auto-installing on
  load.
- Ship matching MIT `LICENSE` notice and independent `version.json` for release
  readiness checks.
- Build on the multi-source `catalog/frontend-sources.json` (22 pinned upstream
  repositories, `skills@1.11.0`), `bin/frontend-skills.mjs` Node CLI, and
  `tools/install_frontend_skills.py` installer (default `react` + `nextjs`,
  platform-aware SEO and browser tools, conditional `i18next` detection, opt-in
  clouds/CI/monitoring/Figma/analytics/Ads, legacy `--profile` compatibility).
- Add pre-release license/warning audit and React + Next.js Skills.sh pack
  preparation guide (excluding Ads and cloud skills).
- Use an npm script for local checkout execution across npm versions.
- Release under the skill-specific tag `frontend-v0.1.0`. Historical `v0.1.0` remains unchanged.
