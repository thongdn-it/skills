# Social copy

Drafts for owner review. Check each community's posting rules and obtain approval
before publishing. The installation examples refer to the released tags.

## Facebook — English

I maintain Thong Dang Skills, a collection of skills for AI agents.

TaskRudder helps structure plans, handoffs and reports around evidence. Ads
Audit helps review advertising integrations and identify checks that need
runtime evidence. The README includes installation steps and example prompts.

https://github.com/thongdn-it/skills#installation

If you'd like to support maintenance, you can visit
https://buymeacoffee.com/thongdn.it

### Vietnamese alternative

Mình chia sẻ Thong Dang Skills, bộ kỹ năng có thể cài riêng cho AI agent.
TaskRudder hỗ trợ lập kế hoạch, bàn giao và báo cáo theo bằng chứng. Ads Audit
giúp rà mã tích hợp quảng cáo và ghi rõ những điểm cần xác minh.

https://github.com/thongdn-it/skills#installation

Nếu muốn ủng hộ việc duy trì dự án, bạn có thể ghé
https://buymeacoffee.com/thongdn.it

## LinkedIn — English

I maintain Thong Dang Skills, a collection of independently installable agent
skills. TaskRudder supports planning and evidence-based handoffs. Ads Audit
helps review advertising integrations and identify checks that need runtime
evidence.

The repository includes installation steps and synthetic examples. I'd welcome
feedback on the setup and review workflow.

https://github.com/thongdn-it/skills#installation

## X — English

TaskRudder helps structure plans and handoffs. Ads Audit reviews ad integration
evidence. Explore both agent skills and their setup examples:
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

Thong Dang Skills includes TaskRudder for planning and reporting and Ads Audit
for reviewing advertising integrations. Here is a read-only example using
synthetic data in a Codex project.

Install the released skills from the project directory.

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex -p --no-config --no-telemetry
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0 --skill ads-audit -a codex -p --no-config --no-telemetry
```

In Codex, ask `$taskrudder Draft a sprint report for 5 planned items, 3 accepted,
1 blocked and 1 in progress. List the next actions.` Review the draft for the
supplied counts and blocker.

For Ads Audit, ask `$ads-audit Run a read-only quick audit on a synthetic
project and list evidence gaps.` A static scan cannot establish live ad
delivery or legal compliance.

https://github.com/thongdn-it/skills#installation

## Review notes

Include the optional support link only where community rules and owner approval
allow. Review each destination's current rules before posting.
