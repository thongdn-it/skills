# Frontend — Prompt Examples

English · [Tiếng Việt](EXAMPLES.vi.md) · [Back to README](README.md)

After installing `frontend` via `npx skills add thongdn-it/skills`, copy any prompt below into your AI assistant.

---

## 1. Default setup (React + Next.js)

**When to use:** You are building a React or Next.js web app and want the standard recommended bundle.

```text
Install the frontend bundle for this project using the default React and Next.js setup. Show me the preview first before downloading.
```

---

## 2. Other web frameworks (Vue, Angular, Svelte)

**When to use:** Your project uses Vue, Angular, or Svelte instead of React.

```text
Use frontend to install the skill bundle for [Vue / Angular / Svelte] in this project. Preview the selected skills and upstream sources before installing.
```

---

## 3. Mobile apps (React Native / Expo)

**When to use:** You are building a mobile app with Expo or bare React Native.

```text
Use frontend to install the mobile skill bundle for [Expo / React Native] in this project. Show me the plan first.
```

---

## 4. Adding optional groups (Cloud, Ads, Analytics, Figma, CI)

**When to use:** Your project also deploys to Cloudflare/Vercel, uses Figma designs, or needs analytics/monitoring/CI guidance.

```text
Use frontend to install the bundle for [React / Next.js] and include optional groups: [Cloudflare / Figma / Analytics / Monitoring / CI / Ads]. Let me review the list before downloading.
```

---

## 5. Sharing skills globally across projects

**When to use:** You work on several frontend repos and want one shared copy linked into each project.

```text
Use frontend to install the [React + Next.js] bundle globally and link it into this project's .agents/skills folder. Show me the preview first.
```

---

## 6. Adding Web Audit, AI SEO, ASO, or Motion/GSAP groups

**When to use:** You want Lighthouse/Web Quality, AI Search + Schema, App Store/Google Play ASO, or Motion/GSAP animation skills.

```text
Use frontend to preview installing [React + Next.js] with --web-audit --ai-seo --motion --gsap --gsap-scroll (or [Expo] with --aso). Show me sources, API prerequisites, and warnings before downloading.
```

---

## 7. Listing skills and routing audits with `td-skills`

```text
$td-skills list frontend skills
$td-skills check performance of this website
$td-skills audit this app
```

---

## Tips for better results

- Mention your **AI tool** (`Codex`, `Claude Code`, `Gemini CLI`, or `Antigravity`) if it isn't obvious from context.
- Always review the dry-run preview list before approving the download.
