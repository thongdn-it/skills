## Chọn bộ skill frontend cho dự án

**Frontend** trong [TD Skills](/post/gioi-thieu-thong-dang-skills-bo-agent-skill-ai) giúp agent chọn và cài skill cho dự án web hoặc mobile. React và Next.js là mặc định. Bạn có thể chọn Vue, Angular, Svelte, React Native hoặc Expo.

## Cài hướng dẫn và yêu cầu agent

Cần Node.js có npx, Python 3.11+ và kết nối mạng để tải bộ skill. Chạy trong thư mục dự án.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.2.0 --skill frontend -a codex
```

Sau đó nhắn agent *Cài bộ skill frontend cho dự án này*. Agent sẽ hỏi framework và nhóm bổ sung, xem trước nguồn, đích cài và cảnh báo để bạn duyệt. Với Antigravity, thay `codex` bằng `antigravity`.

## Chọn nhóm phù hợp

Expo bao gồm React Native. Dự án web có công cụ trình duyệt và SEO; dự án thuần native bỏ qua các công cụ chỉ dành cho web. Skill i18next được chọn khi phát hiện gói hoặc cấu hình tương ứng.

Cloud, Ads Audit, analytics, monitoring, Figma và CI là các nhóm tùy chọn. Bộ cài ghim nguồn theo commit, tải vào thư mục tạm và giữ nguyên thư mục skill đã có. Hãy kiểm tra giấy phép và cảnh báo từ nguồn trước khi đồng ý.

## Xem trước từ bản checkout

Trong bản checkout của repo, có thể xem kế hoạch cài mà chưa tải skill.

```sh
npm run frontend-skills -- install --dry-run --json --framework expo --ci --agent antigravity --project /path/to/app
```

Thay đường dẫn bằng thư mục dự án. Bỏ `--dry-run --json` khi đã duyệt kế hoạch. Với `--global-link`, bộ cài có thể dùng skill global phù hợp và liên kết vào dự án. Tránh commit liên kết chứa đường dẫn riêng của máy.

## Tài liệu liên quan

Xem [hướng dẫn Frontend](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md), [pack React + Next.js trên Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B), [TaskRudder](/post/taskrudder-ai-agent-jira-confluence) và [Ads Audit](/post/gioi-thieu-ads-audit-skill-ra-soat-quang-cao-web-mobile).
