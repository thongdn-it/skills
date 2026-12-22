# TaskRudder

## Install

With Node.js, npm and network access, run from your project directory

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

Add `--global` for a user-wide installation. To pin version 0.2.0, use
`https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0` as the source.
Replace `codex` with `claude-code`, `gemini-cli` or `antigravity` for the
corresponding host. Reload the host if needed.

Ask the agent to use `taskrudder` to draft a sprint report from supplied data.
Jira and Confluence actions require authorized host connectors. Optional offline
Python tools require Python 3.11+ and the skill's `scripts/requirements.txt`.
See the [quickstart](references/quickstart.md) and [installation details](references/installation.md).

## Tiếng Việt

Với Node.js, npm và kết nối mạng, chạy trong thư mục dự án

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

Thêm `--global` để cài cho người dùng. Để cố định bản 0.2.0, dùng
`https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0` làm nguồn.
Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` theo ứng dụng.
Tải lại ứng dụng nếu cần.

Yêu cầu tác nhân dùng `taskrudder` để soạn báo cáo từ dữ liệu đã cung cấp.
Thao tác Jira và Confluence cần kết nối và quyền phù hợp. Công cụ Python offline
tùy chọn cần Python 3.11+ và `scripts/requirements.txt` của skill.
Xem [bắt đầu nhanh](references/quickstart.md) và [hướng dẫn cài đặt](references/installation.md).
