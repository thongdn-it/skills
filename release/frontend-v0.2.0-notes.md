# Frontend 0.2.0

## English

Install the `frontend` coordinator and ask your agent to install the bundle.
The agent previews selected upstream skills and warnings before installation.

- Fetch selected skills from pinned upstream repositories without storing copies
  of third-party skill trees in this repository.
- Choose project installation or global installation with links into the project.
  Matching global skills installed by the tool can be reused.
- React and Next.js remain the defaults. Frameworks, cloud, Ads and other groups
  can be selected as needed.
- The Skills CLI does not support custom post-install messages. The guide includes
  an optional shell command to print a reminder.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.2.0 --skill frontend -a codex
```

Ask your agent: “Install the frontend bundle for this project.”

Global links contain machine-specific paths and should be kept out of commits.
Windows may require Developer Mode or elevated privileges. Review upstream
licenses and security warnings before use. The separate Skills.sh pack remains
unchanged.

## Tiếng Việt

Cài hướng dẫn `frontend`, sau đó yêu cầu agent cài bộ skill. Agent xem trước
các skill và cảnh báo từ nguồn gốc trước khi cài.

- Tải skill từ repo gốc theo commit đã ghim.
- Chọn cài trong dự án hoặc cài global rồi liên kết vào dự án.
- Tái sử dụng skill global có cùng nguồn do bộ cài quản lý.
- Mặc định React và Next.js. Có thể chọn framework, cloud, Ads và nhóm khác.
- Skills CLI chưa hỗ trợ thông báo tùy chỉnh sau khi cài. Hướng dẫn có lệnh
  tùy chọn để in lời nhắc.

Dùng lệnh trên và thay `codex` bằng `antigravity` nếu cần. Liên kết global
chứa đường dẫn máy cá nhân, nên tránh commit. Xem cảnh báo bảo mật và giấy phép
của nguồn trước khi dùng.
