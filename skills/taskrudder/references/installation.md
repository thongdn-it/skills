# Installation / Cài đặt

## English

After the public release, install the skill into a Codex project with the skills CLI.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

To pin version 0.2.0, use
`https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0` as the source.
Review the source before installing. Restart or reload the host if needed.
For optional offline Python tools, install dependencies from
`.agents/skills/taskrudder/scripts/requirements.txt` with Python 3.11 or newer.

Other hosts can use the same skill directory with their supported installation
method. See the host documentation for the installed version. Jira and Confluence
require host connectors and permissions. The skills CLI has its own telemetry
settings and documents `DISABLE_TELEMETRY=1` as an opt out.

## Tiếng Việt

Sau khi phát hành public, cài skill vào project Codex bằng skills CLI.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

Để cố định bản 0.2.0, dùng
`https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0` làm nguồn.
Xem nguồn trước khi cài. Khởi động lại hoặc reload host khi cần.
Với công cụ Python offline tùy chọn, cài dependency từ
`.agents/skills/taskrudder/scripts/requirements.txt` bằng Python 3.11 trở lên.

Host khác có thể dùng cùng thư mục skill theo cách cài được host hỗ trợ. Xem tài liệu
theo phiên bản đang dùng. Jira và Confluence cần connector và quyền của host.
Skills CLI có thiết lập telemetry riêng và hướng dẫn tắt bằng
`DISABLE_TELEMETRY=1`.
