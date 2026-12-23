# Thong Dang Skills

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="resources/brand/project-icon-dark.png">
  <img src="resources/brand/project-icon.png" alt="Skills project icon" width="96" height="96">
</picture>

English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [GitHub Sponsors](https://github.com/sponsors/thongdn-it) · [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it)

A small set of ready-to-use skills for AI coding assistants (Codex, Claude Code, Gemini CLI, Antigravity). Install once, then ask your assistant to plan tasks, check ads before release, or set up frontend best practices.

## Quickstart (3 steps)

### 1. Install

Make sure you have [Node.js](https://nodejs.org/) installed, then run this in your project folder:

```sh
npx skills add thongdn-it/skills
```

A menu will pop up so you can pick the skills you want and the AI tool you use.

### 2. Open your AI tool

Open your AI assistant inside the project folder. If it was already open, start a new chat or reload so it picks up the new skills.

### 3. Paste a prompt

Try one of these right away:

```text
Use taskrudder to draft a sprint update from these notes and list what is blocked.
```

```text
Use ads-audit to run a quick-audit on this project. Read only — list files and line numbers, do not edit code.
```

```text
Install the frontend bundle for this project.
```

More ready-to-copy prompts: [EXAMPLES.md](EXAMPLES.md).

## What's included

| Skill | What it helps you do | Docs & Prompts |
| --- | --- | --- |
| **TaskRudder** | Plan sprints, track progress, coordinate handoffs between people and AI, and draft Jira/Confluence updates. | [README](skills/taskrudder/README.md) · [Examples](skills/taskrudder/EXAMPLES.md) · [SKILL.md](skills/taskrudder/SKILL.md) |
| **Ads Audit** | Check ad SDKs, user consent, ad placements, UX, and policy risks before you ship. Read-only by default. | [README](skills/ads-audit/README.md) · [Examples](skills/ads-audit/EXAMPLES.md) · [SKILL.md](skills/ads-audit/SKILL.md) |
| **Frontend** | Pick your web/mobile framework (React, Next.js, Vue, React Native, Expo...) and pull curated frontend skills from their original repos. | [README](skills/frontend/README.md) · [Examples](skills/frontend/EXAMPLES.md) · [SKILL.md](skills/frontend/SKILL.md) |

Note for **Frontend**: installing `frontend` adds the setup guide first. Once installed, just ask your assistant *"Install the frontend bundle for this project"* and it will preview and download the upstream skills after you approve. You can also check the [React + Next.js Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B).

<details>
<summary>Advanced installation (single skill, global install, pinned versions, troubleshooting)</summary>

Install a specific skill for a specific host (`codex`, `claude-code`, `gemini-cli`, or `antigravity`):

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill frontend -a codex
```

Install all three at once, or add `--global` to use them across all your projects:

```sh
npx skills add thongdn-it/skills --skill taskrudder ads-audit frontend -a codex --global
```

Pin a specific release tag:

- TaskRudder 0.2.0: `https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0`
- Ads Audit 1.0.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0`
- Ads Audit 1.1.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0`
- Frontend 0.2.0: `https://github.com/thongdn-it/skills/tree/frontend-v0.2.0`

For host-specific setup and troubleshooting, see [install-and-troubleshoot.md](docs/install-and-troubleshoot.md) and [host-matrix.md](docs/host-matrix.md). For Frontend installer details, see [docs/frontend/README.md](docs/frontend/README.md).

</details>

<details>
<summary>Repository structure & contributor checks</summary>

```text
skills/       Installable skills, scripts, references and examples
docs/         Installation, development and release docs
resources/    Brand assets, policy drafts and research prototypes
release/      Release notes and templates
templates/    Starter templates for new skills
tools/        Catalog validation and packaging scripts
tests/        Automated tests and synthetic fixtures
```

Repository checks require Python 3.11+:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python tools/validate_skills.py
python tools/validate_policy_rules.py
python tools/check_public_files.py
python -m pytest
ruff check .
```

See [how-to-verify.md](docs/how-to-verify.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SECURITY.md](SECURITY.md), and [Brand assets](resources/brand/README.md).

</details>

## Support & License

MIT License — see [LICENSE](LICENSE).

If these skills save you time, you can support the project via [GitHub Sponsors](https://github.com/sponsors/thongdn-it) or [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it). More open-source work on [GitHub](https://github.com/thongdn-it), including [Isolate Flutter](https://github.com/thongdn-it/isolate_flutter).
