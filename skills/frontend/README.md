# Frontend Skills

## English

Install the coordinator from your project directory

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
```

Or run `npx skills add thongdn-it/skills` and select `frontend` in the menu.
Then ask your agent to install the frontend bundle. The agent helps choose
frameworks and optional groups, previews the plan, and downloads selected
skills from their original repositories after approval.

React and Next.js are the defaults. Python 3.11+, Node.js with npx and network
access are required for the bundle installer. Add `--global` to the first
command to install the coordinator for your user. Bundle skills are installed
in the selected project by default. Ask the agent for global installation
with project links to share skills across projects. The installer stores
skills in `~/.agents/skills` and links them under the project’s `.agents/skills`.

## Tiếng Việt

Chạy lệnh trên trong dự án hoặc dùng menu để chọn `frontend`. Sau đó yêu cầu
agent cài bộ frontend. Agent hỗ trợ chọn framework và nhóm tùy chọn, xem trước
kế hoạch rồi tải skill từ repo gốc khi bạn duyệt.

Mặc định là React và Next.js. Bộ cài cần Python 3.11+, Node.js có npx và
kết nối mạng. Thêm `--global` vào lệnh đầu để cài hướng dẫn cho mọi dự án.
Mặc định bộ skill được cài vào dự án. Bạn có thể yêu cầu agent cài global
rồi liên kết vào dự án để dùng chung giữa các dự án.

Xem [hướng dẫn đầy đủ](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md).
