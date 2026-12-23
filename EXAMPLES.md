# Starter Prompts

English · [Tiếng Việt](EXAMPLES.vi.md) · [Back to README](README.md)

Haven't installed yet? Run this in your project folder first:

```sh
npx skills add thongdn-it/skills
```

Depending on your AI tool, type `$skill-name` (Codex), `/skill-name` (Claude Code, Antigravity), or simply mention the skill name in your message.

---

## TaskRudder — Project planning & reporting

**Draft a quick sprint update**
```text
Use taskrudder to turn these raw notes into a short sprint update with blockers and next steps:
[paste your notes or ticket list]
```

**Plan tasks from a rough idea**
```text
Use taskrudder to break down this feature into clear tasks with acceptance criteria. Keep it as a draft first:
[describe your feature]
```

[See all TaskRudder examples](skills/taskrudder/EXAMPLES.md)

---

## Ads Audit — Check ads & policy before shipping

**Quick read-only scan**
```text
Use ads-audit to run quick-audit on this project. Read only — cite file paths and line numbers, list unverified items, and do not edit any code.
```

**Pre-release check**
```text
Use ads-audit in pre-release mode for [Android / iOS / Web]. Target markets: [e.g. VN, US, EU]. Check consent, fallback when no ad fills, and rollback readiness.
```

[See all Ads Audit examples](skills/ads-audit/EXAMPLES.md)

---

## Frontend — Install framework skills

**Default setup (React + Next.js)**
```text
Use frontend to install the default React and Next.js skills into this project. Show me the list before downloading.
```

**Custom framework or mobile app**
```text
Use frontend to install skills for [Vue / Angular / Svelte / Expo]. Include [Cloudflare / Figma / CI] if available, and preview the plan first.
```

[See all Frontend examples](skills/frontend/EXAMPLES.md)
