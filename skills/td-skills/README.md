# TD Skills

English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [SKILL.md](SKILL.md)

Registry and audit router for TD Skills. Lists all curated frontend, audit, ASO, and animation skills with their pinned upstream sources and verified installation status, and routes audit or motion requests to the right workflow.

## Install

```sh
npx skills add thongdn-it/skills --skill td-skills -a codex
```

Replace `codex` with `antigravity` if using Antigravity.

## What it does

- **Catalog & status (`list`):** Reads `frontend-sources.json` and scans project-local (`.agents/skills`, `.codex/skills`, `.gemini/antigravity/skills`) and global user skill directories + provenance manifest (`~/.agents/frontend-skills-sources.json`) to report `installed`, `not installed`, `source/version mismatch`, or `unknown/unverified`.
- **Audit & motion routing (`route`):** Detects project framework/platform context, clarifies ambiguous requests (e.g. performance vs SEO/AI vs security vs accessibility vs ads vs ASO), separates mobile ASO from runtime performance, and notes offline vs API/MCP prerequisites.
- **No silent installs:** Never downloads or overwrites upstream skills during listing or auditing.
