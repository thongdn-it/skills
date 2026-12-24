# Frontend Skills

English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [SKILL.md](SKILL.md)

A setup guide that helps your AI assistant pick the right web or mobile frontend skills (React, Next.js, Vue, Angular, Svelte, React Native, Expo) and download them cleanly from their original repositories after you approve.

## Quickstart (2 steps)

### 1. Install the setup guide

Run this in your project folder (requires [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Pick `frontend` from the list and select your AI tool.

### 2. Ask your AI assistant to install the bundle

Open your AI tool and send:

```text
Install the frontend bundle for this project.
```

Your assistant will ask which framework and optional groups you want (React + Next.js are the defaults), show you the exact list and source repos first, and download them only after you say yes.

More ready-to-use prompts: [EXAMPLES.md](EXAMPLES.md).

## Good to know

- **Two-step flow:** Step 1 installs the `frontend` guide; Step 2 lets your assistant download the actual framework skills from their upstream repos.
- **Optional audit, ASO & animation groups:** Add web quality (`--web-audit`), AI SEO + Schema (`--ai-seo`), mobile ASO (`--aso`), Motion (`--motion` for React/Next.js), or GSAP (`--gsap`, `--gsap-timeline`, `--gsap-scroll`, `--gsap-perf`) only when needed.
- **Registry & audit routing:** Install [`td-skills`](https://github.com/thongdn-it/skills/blob/master/skills/td-skills/README.md) to list catalog entries, check local/global install status, and route audit requests.
- **No surprises:** Existing skills in your project are never overwritten, and nothing is downloaded until you approve the preview.
- **Requirements:** Python 3.11+, Node.js with `npx`, and network access for the bundle download.

<details>
<summary>Advanced installation, global links & full installer guide</summary>

### Direct & global install

Install the `frontend` guide directly, or add `--global` to make it available across projects:

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
npx skills add thongdn-it/skills --skill frontend -a codex --global
```

Pin version 0.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.2.0 --skill frontend -a codex
```

### Share downloaded skills across projects

By default, bundle skills are installed inside the current project. You can ask your assistant for **global installation with project links** — it stores skills in `~/.agents/skills` and links them into your project's `.agents/skills`.

See the [full frontend installer guide](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md) and the [React + Next.js Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B).

</details>
