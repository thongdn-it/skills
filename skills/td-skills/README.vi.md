# TD Skills

[English](README.md) · Tiếng Việt · [Ví dụ](EXAMPLES.vi.md) · [SKILL.md](SKILL.md)

Registry và bộ định tuyến audit cho TD Skills. Liệt kê toàn bộ skill frontend, audit, ASO và animation kèm nguồn ghim và trạng thái cài đặt thực tế, đồng thời định tuyến yêu cầu audit hoặc animation tới đúng skill.

## Cài đặt

```sh
npx skills add thongdn-it/skills --skill td-skills -a codex
```

Thay `codex` bằng `antigravity` nếu dùng Antigravity.

## Chức năng chính

- **Liệt kê & kiểm tra trạng thái (`list`):** Đọc `frontend-sources.json` và quét thư mục skill cấp dự án (`.agents/skills`, `.codex/skills`, `.gemini/antigravity/skills`) và cấp người dùng + manifest nguồn (`~/.agents/frontend-skills-sources.json`) để báo `installed`, `not installed`, `source/version mismatch`, hoặc `unknown/unverified`.
- **Định tuyến audit & animation (`route`):** Nhận diện framework/platform từ dự án, hỏi làm rõ khi yêu cầu mơ hồ (performance, SEO/AI, security, accessibility, ads, ASO), tách ASO listing khỏi hiệu năng runtime mobile, và nêu rõ phần chạy offline so với phần cần API/MCP.
- **Không tự ý cài đặt:** Không tải hay ghi đè skill upstream khi người dùng chỉ yêu cầu liệt kê hoặc audit.
