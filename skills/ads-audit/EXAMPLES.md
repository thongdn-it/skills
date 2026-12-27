# Ads Audit — Prompt Examples

English · [Tiếng Việt](EXAMPLES.vi.md) · [Back to README](README.md)

Copy any prompt below into Codex (`$ads-audit`), Claude Code / Antigravity (`/ads-audit`), or Gemini CLI. Adjust the bracketed parts `[...]` to match your app.

---

## 1. Starting out (`quick-audit`)

**When to use:** You want a fast, read-only overview of where ad SDKs, placements, and consent logic live in your repo.

```text
$ads-audit Run quick-audit on this project. Read only — cite file paths and line numbers, and list anything that still needs runtime verification. Do not edit code.
```

**Expected result:** A structured list of detected SDKs, ad slots, consent hooks, and clear gaps that static code reading cannot prove.

---

## 2. Full review before a major release (`full-audit`)

**When to use:** You want a thorough check covering code, store/network policies, UX, and revenue setup.

```text
$ads-audit Run full-audit on this [Android / iOS / Web] project.
- Markets: [e.g. Vietnam, US, EU]
- Audience: [general / kids / mixed]
- Tiers: [Free with ads + Pro ad-free]
- Ad networks: [e.g. AdMob, AdSense, AppLovin]
Read only. Group findings by severity with stable IDs and tell me what test evidence is still missing.
```

**Expected result:** Findings with IDs (e.g. `AA-01`), severity, policy references, and a checklist of missing runtime checks.

---

## 3. Final release gate (`pre-release`)

**When to use:** Right before submitting to App Store, Google Play, or deploying to production.

```text
$ads-audit Run pre-release check for [platform]. Verify test ad IDs vs production IDs, no-fill fallback behavior, Pro tier ad-free gating, and how quickly we can disable ads if something breaks.
```

**Expected result:** A go/no-go readiness summary highlighting release blockers and rollback gaps.

---

## 4. UX & accidental-click check (`ux-review`)

**When to use:** Users complain about intrusive ads, or you want to avoid accidental-click policy strikes.

```text
$ads-audit Run ux-review on [screen/page names or whole project]. Check if banners overlap buttons, if interstitials interrupt active tasks, and if loading states cause layout shift.
```

**Expected result:** Specific UI/UX risk spots with file/line citations and practical layout suggestions.

---

## 5. Planning new ad placements (`placement-plan`)

**When to use:** You are adding ads to a new app or screen and want a safe plan first.

```text
$ads-audit Run placement-plan for my [type of app, e.g. utility app / content site].
- User tiers: [Free / Pro]
- Goal: [steady revenue without hurting retention]
Suggest safe ad placements, frequency caps, no-fill fallbacks, and a rollback switch.
```

**Expected result:** A concrete placement proposal with guardrails instead of aggressive guesswork.

---

## 6. Reviewing revenue metrics (`revenue-review`)

**When to use:** You have historical eCPM, fill rate, or impression numbers and want to spot anomalies.

```text
$ads-audit Run revenue-review using the metrics below. Tell me what looks healthy, what looks off, and what code or placement changes are worth testing next:
[paste CSV or summary metrics]
```

**Expected result:** An analysis grounded strictly in the numbers you supplied, plus testable hypotheses.

---

## 7. Approving fixes & verifying (`re-audit`)

**When to use:** After reviewing read-only findings, you want the AI to fix specific items and re-check them.

```text
$ads-audit Fix only findings [AA-01, AA-03] in [allowed file paths] on branch [branch-name]. Do not touch [excluded files]. Show me the diff first, run relevant tests, and then run re-audit on those findings.
```

**Expected result:** Scoped edits only on approved files, test results, and a `re-audit` status for each finding.

---

## 8. Checking policy updates (`policy-update`)

**When to use:** An ad network or app store announced new rules and you want to know if your app is affected.

```text
$ads-audit Run policy-update for [AdMob / AdSense / Google Play / App Store] focusing on [consent / kids / interstitials]. Check what applies to this project.
```

**Expected result:** Applicable policy rules mapped to your current codebase, noting anything that needs legal/human review.

---

## Tips for better results

- Always mention your **target markets** (e.g. EU/EEA triggers stricter consent rules) and **audience** (kids/family apps have strict SDK rules).
- Keep the first pass **read-only**, review the finding IDs, and only then approve specific files for editing.

## Plan monetization and review results

For an exam app, protect timed questions and propose a results placement.
Confirm the strategy before integration. Use references/approval-readiness.md
before submitting the app. For a calendar reminder, suppress app-open ads
on notification launches.

Run forecast_revenue.py with three scenarios containing daily_opportunities,
fill_rate, display_rate, ecpm, currency, source and confidence. With 10,000
displayed impressions and eCPM of 2 USD, set both rates to 1 for 20 USD.
For segmented options supply option, market, platform, network, format and
scenarios. Compare audits with owner-approved thresholds and investigate
breaches before proposing live changes.
