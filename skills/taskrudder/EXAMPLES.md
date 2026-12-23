# TaskRudder — Prompt Examples

English · [Tiếng Việt](EXAMPLES.vi.md) · [Back to README](README.md)

Copy any prompt below into Codex (`$taskrudder`), Claude Code / Antigravity (`/taskrudder`), or Gemini CLI. Adjust the bracketed parts `[...]` for your project.

---

## 1. Sprint & backlog planning

**Break down a feature into tasks**
```text
$taskrudder Break down this feature into an Epic and actionable Tasks with clear acceptance criteria. Present the plan as a draft first before creating anything in Jira:
[describe your feature and constraints]
```

**Prioritize a messy backlog**
```text
$taskrudder Review these backlog items, group them by priority (P0/P1/P2), flag missing dependencies, and suggest what fits into the next sprint:
[paste ticket keys or notes]
```

---

## 2. Sprint & status reporting

**Weekly or sprint update**
```text
$taskrudder Draft a concise sprint report from the data below. Separate verified facts from assumptions, highlight blockers, and list clear next actions:
[paste Jira export, PR list, or raw notes]
```

---

## 3. Human & AI handoffs

**Hand off a ticket to an AI or human reviewer**
```text
$taskrudder Prepare a handoff summary for [DEV-123]. Include current branch/commit, what was tested, known limitations, and what the reviewer needs to verify before acceptance.
```

---

## 4. Quality & acceptance checks

**Pre-Done readiness check**
```text
$taskrudder Check whether [DEV-123] meets its acceptance criteria based on the linked PRs and test output below. List anything still unverified and do not mark it Done:
[paste PR/test evidence]
```

---

## 5. Confluence documentation

**Draft a release or project page**
```text
$taskrudder Draft a short Confluence page summarizing [release / architecture decision] for [audience]. Keep it scannable and wait for my approval before publishing.
```

---

## 6. Offline / no-Jira mode

**Summarize local notes without a tracker**
```text
$taskrudder I do not have Jira connected here. Read these local notes and give me a clean task list with owners, blockers, and a Markdown summary I can share with my team:
[paste notes]
```

---

## Tips for better results

- Mention whether you want **a draft only** or **live Jira/Confluence writes** (with explicit scope).
- Paste actual test outputs or ticket keys so the report stays grounded in real evidence.
