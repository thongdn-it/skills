## TD Skills dành cho ai?

[TD Skills](https://github.com/thongdn-it/skills) là bộ Agent Skills mã nguồn mở dành cho trợ lý lập trình. Bạn có thể cài từng skill theo nhu cầu quản lý công việc, rà soát quảng cáo hoặc phát triển giao diện.

## Chọn skill phù hợp

| Skill | Công việc |
| --- | --- |
| [TaskRudder](/post/taskrudder-ai-agent-jira-confluence) | Lập kế hoạch sprint, bàn giao và soạn báo cáo dựa trên bằng chứng. |
| [Ads Audit](/post/gioi-thieu-ads-audit-skill-ra-soat-quang-cao-web-mobile) | Rà soát SDK quảng cáo, consent, vị trí hiển thị và dữ liệu doanh thu. |
| [Frontend](/post/gioi-thieu-frontend-skills-cai-bo-skill-frontend-cho-ai-agent) | Chọn và cài bộ skill cho framework web hoặc mobile từ nguồn gốc. |

## Bắt đầu trong ba bước

1. Cài [Node.js](https://nodejs.org/) để dùng npx và mở terminal trong thư mục dự án.
2. Chạy lệnh sau rồi chọn skill và ứng dụng AI đang dùng.

```sh
npx skills add thongdn-it/skills
```

3. Mở lại ứng dụng AI hoặc tạo cuộc trò chuyện mới nếu skill chưa xuất hiện. Trong Codex, thử gửi yêu cầu sau.

```text
Dùng taskrudder tóm tắt tiến độ sprint từ dữ liệu mình gửi và liệt kê các việc đang bị chặn.
```

## Cài riêng theo phiên bản

Bạn có thể chọn Codex, Claude Code, Gemini CLI hoặc Antigravity bằng cờ `-a`. Thêm `--global` nếu muốn cài hướng dẫn cho nhiều dự án. Các lệnh dưới đây cố định phiên bản cho Codex.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0 --skill ads-audit -a codex
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.2.0 --skill frontend -a codex
```

## Những điểm cần lưu ý

TaskRudder cần connector và quyền phù hợp khi làm việc với Jira hoặc Confluence. Ads Audit mặc định chỉ đọc và ghi rõ những điểm cần kiểm thử thực tế. Frontend cài phần hướng dẫn trước; hãy yêu cầu agent lập kế hoạch tải bộ skill và duyệt nguồn cùng cảnh báo trước khi cài.

Xem [README tiếng Việt](https://github.com/thongdn-it/skills/blob/master/README.vi.md) và [ví dụ mẫu](https://github.com/thongdn-it/skills/blob/master/EXAMPLES.vi.md) để bắt đầu.
