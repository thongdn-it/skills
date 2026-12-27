# Ads Audit

English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [SKILL.md](SKILL.md)

An Agent Skill that reviews your app or website's ad setup before you ship. It scans for ad SDKs, consent flows, ad placements, UX friction, revenue clues, and policy risks — without changing any code unless you explicitly tell it what to fix.

## Invoke a mode

In Codex, type `$ads-audit` to select the skill, then add a mode and request.

```text
$ads-audit full-audit Review ads in this project.
$ads-audit placement-plan Suggest placements for onboarding.
$ads-audit revenue-review Analyze the revenue data I provided.
```

Modes share one skill and do not appear as separate picker entries. To offer
entries like Taste Skill, package each workflow as a separate skill with its
own `SKILL.md` and name. This release provides one skill with eight modes.

## Quickstart (2 steps)

### 1. Install

Run this in your project folder (requires [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Pick `ads-audit` from the list and select your AI tool.

### 2. Ask your AI assistant

Open your AI tool in the project folder and paste a prompt:

```text
$ads-audit Run quick-audit on this project. Read only — list files and line numbers, and point out anything that still needs a live test. Do not edit code.
```

More ready-to-use prompts for all 8 audit modes: [EXAMPLES.md](EXAMPLES.md).

## What it can check

| Mode | When to use it |
| --- | --- |
| `quick-audit` | Fast scan for ad SDKs, placements, and consent code. |
| `full-audit` | Deep review of code, policy, UX, and revenue evidence. |
| `pre-release` | Final check before shipping (test ads, no-fill fallback, rollback). |
| `ux-review` | Check if ads block buttons, pop up unexpectedly, or hurt UX. |
| `placement-plan` | Suggest where to place ads with safety guardrails. |
| `revenue-review` | Review historical ad metrics you paste in. |
| `re-audit` | Compare the current code against a previous scan. |
| `policy-update` | Check official ad network/store policy updates and what applies to you. |

**Good to know:** Static code scanning cannot prove legal compliance or guarantee ads will serve in production. Always verify consent, no-fill behavior, and rendering in an authorized test environment.

<details>
<summary>Advanced installation, host tips (Codex, Claude, Gemini, Antigravity) & Python scanner</summary>

### Direct & global install

Install `ads-audit` directly, or add `--global` to use it across all projects:

```sh
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex --global
```

Pin version 1.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.2.0 --skill ads-audit -a codex
```

Replace `codex` with `claude-code`, `gemini-cli`, or `antigravity`. Use `--skill taskrudder ads-audit` to install both.

### Calling the skill in each AI tool

- **Codex CLI / IDE:** Type `$ads-audit` or run `/skills` to browse (`/ads-audit` does not trigger skills in Codex). If missing, check where `SKILL.md` was installed and reload Codex.
- **Antigravity:** Type `/ads-audit` and pick it from the menu. Start a new chat if you just installed it.
- **ChatGPT:** Type `@` to pick an available skill.
- **Claude Code:** Type `/ads-audit`. If missing, check `.claude/skills/ads-audit/SKILL.md` or `~/.claude/skills/ads-audit/SKILL.md` and start a new session. (Claude Code is separate from Claude on the web.)
- **Gemini CLI:** Run `/skills list` and `/skills reload` after installing. Ask Gemini to use `ads-audit` and approve activation. Check `.gemini/skills/ads-audit/SKILL.md`, `~/.gemini/skills/ads-audit/SKILL.md`, `.agents/skills/`, or `~/.agents/skills/`.

### Using Claude or Gemini in the browser

Web accounts have separate skill libraries from your local CLI:

- **Claude Web:** Open **Plugins → Add → Upload plugin** and upload a ZIP of the skill folder. Enable code execution under **Settings → Capabilities**. See [Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
- **Gemini Web:** Open **Customize → Skills → Create → Upload**, select the folder or ZIP containing `SKILL.md` at the top level, review, and click **Create**. Type `/` in a new chat to use it. Web skills cannot scan your local repo automatically — paste approved files or scan results as context. Scripts that need internet access are not supported. See [Gemini help](https://support.google.com/gemini/answer/17094296).

### Local Python scanner (optional)

From the installed skill folder (requires Python 3.11+):

```sh
python3 scripts/audit.py quick-audit --project /path/to/project > scan.json
python3 scripts/audit.py re-audit --project /path/to/project --previous scan.json
```

To render a Markdown report from `assets/report-example.json`:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/render_report.py assets/report-example.json --format markdown
```

Redact private paths and IDs before sharing scan output. See [workflow](references/workflow.md), [modes](references/modes.md), and [policy review](references/policy.md).

</details>

## Monetization planning and implementation

Read `references/routing.md` to select a workflow. Confirm strategy and scope
before requested code or dashboard changes. See `references/network-selection.md`,
`references/approval-readiness.md` and `references/templates.md` for setup.
Forecasts require explicit assumptions. Compare revenue with UX thresholds
and propose rollback on a breach. Test templates with the project's SDK
and devices before enabling live ads.
