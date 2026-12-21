# Social copy

Drafts for owner review. Verify each community's current posting rules before
publishing. No posts have been submitted.

## Facebook — Vietnamese

Mình chia sẻ Thong Dang Skills, bộ kỹ năng có thể cài riêng cho AI agent.
TaskRudder hỗ trợ lập kế hoạch, bàn giao và báo cáo theo bằng chứng. Ads Audit
giúp rà mã tích hợp quảng cáo và ghi rõ những điểm cần xác minh.

Xem hướng dẫn cài đặt và khả năng hỗ trợ của từng host, gồm Codex và Antigravity:
https://github.com/thongdn-it/skills#installation

Nếu muốn ủng hộ việc duy trì dự án, bạn có thể ghé
https://buymeacoffee.com/thongdn.it

## LinkedIn — English

I maintain Thong Dang Skills, a collection of independently installable agent
skills. TaskRudder supports planning and evidence-based handoffs. Ads Audit
helps review advertising integrations and identify checks that need runtime
evidence. Installation and example prompts are in the repository.
https://github.com/thongdn-it/skills#installation

## X — English

TaskRudder helps plan and report work. Ads Audit helps review ad integrations and
evidence gaps. Install either skill for your AI agent and explore the examples:
https://github.com/thongdn-it/skills#installation

## Reddit — English

**Title:** Sharing two reusable agent skills for delivery and ad reviews

I maintain TaskRudder and Ads Audit. The first structures planning and handoffs
around evidence. The second helps inspect ad-related source and record checks
that need runtime verification. The README includes installation commands and
sample prompts. I'd appreciate feedback on the review boundaries and setup.
https://github.com/thongdn-it/skills#installation

## Dev.to — English

**Title:** Reviewing agent work with reusable skills

Agent workflows benefit from clear evidence and permission boundaries.
Thong Dang Skills includes TaskRudder for planning and reporting and Ads Audit
for reviewing advertising integrations. This walkthrough shows how to install
a skill, run a synthetic prompt and distinguish static findings from runtime
checks.

Install the released skills in a Codex project with:

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex -p --no-config --no-telemetry
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0 --skill ads-audit -a codex -p --no-config --no-telemetry
```

Then ask `$taskrudder Draft a sprint report for 5 planned items, 3 accepted,
1 blocked and 1 in progress. List the next actions.` Review the draft for the
supplied counts and blocker. For Ads Audit, ask `$ads-audit Run a read-only
quick audit on a synthetic project and list evidence gaps.` A static scan
cannot establish live ad delivery or compliance.

https://github.com/thongdn-it/skills#installation

## Review notes

The optional support page is https://buymeacoffee.com/thongdn.it . Include it
only where community rules and owner approval allow. Check the target
community before posting. No ranking or revenue claims are made.
