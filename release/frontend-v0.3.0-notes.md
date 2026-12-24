# Frontend 0.3.0

## English

This release expands the frontend skill catalog with opt-in audit and animation
workflows and adds the `td-skills` registry/router skill.

- `--web-audit` selects web quality checks for web and mixed projects.
- `--ai-seo` selects AI search discoverability and structured data guidance.
- `--aso` selects App Store and Google Play listing audits.
- `--motion` selects Motion guidance for React and Next.js.
- `--gsap` selects GSAP core and the matching framework adapter; timeline,
  scroll-trigger, and performance skills are available through separate flags.
- `td-skills list` shows curated skills, source links, and verified install state.
  `td-skills route` maps audit or animation requests to relevant skills.

Optional upstream skills are fetched from their pinned source repositories at
installation time. This repository does not bundle upstream skill trees.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.3.0 --skill frontend -a codex
npx skills add https://github.com/thongdn-it/skills/tree/td-skills-v0.1.0 --skill td-skills -a codex
```

## Tiếng Việt

Bản phát hành này mở rộng catalog frontend với các quy trình audit và animation
tùy chọn, đồng thời bổ sung skill registry/router `td-skills`.

- `--web-audit`: audit chất lượng web cho dự án web và mixed.
- `--ai-seo`: kiểm tra khả năng xuất hiện trong AI search và structured data.
- `--aso`: audit listing trên App Store và Google Play.
- `--motion`: hướng dẫn Motion cho React và Next.js.
- `--gsap`: chọn GSAP core và adapter phù hợp; timeline, scroll-trigger và
  performance có cờ riêng.
- `td-skills list`: liệt kê skill, nguồn và trạng thái cài đã xác minh.
  `td-skills route`: định tuyến yêu cầu audit hoặc animation.

Skill upstream tùy chọn được tải trực tiếp từ repository nguồn đã ghim khi cài.
Repo này không đóng gói bản sao cây skill upstream.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.3.0 --skill frontend -a codex
npx skills add https://github.com/thongdn-it/skills/tree/td-skills-v0.1.0 --skill td-skills -a codex
```
