# TaskRudder

English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [SKILL.md](SKILL.md)

An Agent Skill that helps your AI assistant plan sprints, track delivery, coordinate handoffs between people and AI agents, and draft Jira or Confluence updates — without making risky changes on its own.

## Quickstart (2 steps)

### 1. Install

Run this in your project folder (requires [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Pick `taskrudder` from the list and select your AI tool.

### 2. Ask your AI assistant

Open your AI tool and paste a prompt:

```text
$taskrudder Turn these notes into a sprint update with blockers and next actions. Keep it as a draft.
```

More ready-to-use prompts: [EXAMPLES.md](EXAMPLES.md).

## Good to know

- **Drafts first:** Without an authorized Jira or Confluence connector, TaskRudder creates clean drafts you can review and paste.
- **No silent Done:** It will never mark a task `Done`, merge, deploy, or change sprints without human approval.
- **Works offline too:** You can use it on plain text, JSON snapshots, or local project notes.

<details>
<summary>Advanced installation, host options & offline Python tools</summary>

### Direct & global install

Install `taskrudder` directly, or add `--global` to use it across all projects:

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill taskrudder -a codex --global
```

Pin version 0.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex
```

Replace `codex` with `claude-code`, `gemini-cli`, or `antigravity`. Reload the host if needed.

### Optional offline Python tools

For validating JSON bundles or rendering Markdown/CSV/HTML reports locally (requires Python 3.11+):

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_skill.py .
python scripts/taskrudder.py validate assets/example.json
```

See [quickstart](references/quickstart.md), [installation details](references/installation.md), and the [full install & troubleshooting guide](https://github.com/thongdn-it/skills/blob/master/docs/install-and-troubleshoot.md).

</details>
