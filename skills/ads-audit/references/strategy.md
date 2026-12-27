# Placement strategy

Collect platform, content category, audience age and accessibility needs,
markets, session length and frequency, core tasks, current revenue and UX
baselines. Mark unknowns and request missing evidence when it changes the
recommendation. Use observed geography when available.

For each journey, propose a row with screen, format, exclusion conditions,
frequency, KPI, rationale and rollback. Select UX first, balanced or revenue
first based on the task and evidence. All strategies must respect applicable
policy and avoid accidental clicks. Ask the owner to confirm the strategy
before implementation.

| Illustrative journey | Proposal | Measure and rollback |
|---|---|---|
| Calendar opened from a reminder | Suppress full-screen ads during the task; consider a banner below content on normal browsing | Track task completion and accessibility; disable the placement if the agreed threshold is exceeded |
| Exam practice | Exclude ads during timed questions; consider a clearly labeled placement on the results screen | Track exam completion and latency; remove the results placement if guardrails fail |

Set frequency using the product's baseline and applicable network rules.
A five-minute cooldown may fit one product and must be evaluated for each
journey. Record assumptions, the approved thresholds and the previous
configuration. On a guardrail breach, alert the owner, investigate and
recommend adjustment or rollback. Confirm live changes separately.
