# TaskRudder

[English](#english) · [Tiếng Việt](#tiếng-việt) · [☕ Buy me a coffee](https://buymeacoffee.com/thongdn.it)

## English

TaskRudder is a portable Agent Skill for planning, delivery, handoffs, quality and
operations. It helps an agent use evidence and scoped authorization when working
with Jira and Confluence.

### Available skills

| Skill | Purpose | Install selection |
| --- | --- | --- |
| [TaskRudder](skills/taskrudder/SKILL.md) | Planning, delivery, handoffs and reporting | `--skill taskrudder` |
| [Ads Audit](skills/ads-audit/SKILL.md) | Advertising evidence review | `--skill ads-audit` |

Ads Audit is a clean implementation candidate. The private original has not been
located or compared. The owner approved this implementation for release.
The repository has been renamed to `skills`.
Read the [Ads Audit usage guide](skills/ads-audit/README.md) for installation,
example prompts, modes and report generation.
The owner approved the new implementation and LAW-01–08 review scope. See
[owner decisions](docs/owner-decisions.md) for the remaining gates.

### Install

To install the default branch in a Codex project, run the skills CLI.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

To pin the first release, use `thongdn-it/skills@v0.1.0` as the source.
The CLI can also target other supported hosts. Check the
[host matrix](docs/host-matrix.md) for results and limitations and the
[installation guide](docs/install-and-troubleshoot.md) for troubleshooting.

The skill includes optional Python 3.11+ tools. For a project installation, install
their dependencies from the skill directory when using those tools.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r .agents/skills/taskrudder/scripts/requirements.txt
```

Try this prompt in Codex.

> $taskrudder Draft a sprint report for 5 planned items, 3 accepted, 1 blocked
> and 1 in progress. Use only these figures and suggest the next action.

Store your private workspace policy in `.taskrudder/workspace.toml` and keep it out of Git.
Jira and Confluence actions require a host
connector and the appropriate permissions.

### Permissions and limits

Review the skill and host permissions before use. A tracker connector and access are
needed for Jira or Confluence; installing a skill grants neither. Offline scripts do
not access a tracker or run in the background. Review proposed writes and provide
any required authorization; human acceptance is required before marking work Done.
The skill uses the data available to its host, so keep credentials and private
workspace data out of examples and commits. Outputs are drafts until reviewed;
missing access or evidence must not be treated as a successful operation.

### Develop locally

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python skills/taskrudder/scripts/check_skill.py skills/taskrudder
python -m pytest
ruff check .
```

The [verification guide](docs/how-to-verify.md) explains the checks.
See the [workflow](skills/taskrudder/references/workflow.md),
[contributing guide](CONTRIBUTING.md) and [security policy](SECURITY.md).
License is [MIT](LICENSE). Release preparation is described in the
[publishing guide](docs/publishing.md).

## Tiếng Việt

TaskRudder là Agent Skill portable hỗ trợ lập kế hoạch, delivery, bàn giao,
chất lượng và vận hành. Skill giúp agent dùng bằng chứng và quyền có phạm vi khi
làm việc với Jira và Confluence.

### Skill hiện có

| Skill | Mục đích | Lựa chọn khi cài |
| --- | --- | --- |
| [TaskRudder](skills/taskrudder/SKILL.md) | Lập kế hoạch, delivery, bàn giao và báo cáo | `--skill taskrudder` |
| [Ads Audit](skills/ads-audit/SKILL.md) | Bản nháp rà bằng chứng quảng cáo | `--skill ads-audit` |

Ads Audit là bản triển khai mới, chưa đối chiếu với bản cá nhân gốc và chưa phát hành.
Repository đã đổi tên thành `skills`. Chủ dự án đã duyệt phát hành Ads Audit.
Xem [hướng dẫn Ads Audit](skills/ads-audit/README.md) để cài đặt, dùng prompt
và tạo báo cáo.
Chủ dự án đã duyệt bản mới và phạm vi LAW-01–08. Xem
[quyết định](docs/owner-decisions.md) để biết các bước còn chờ.

### Cài đặt

Cài từ nhánh mặc định vào project Codex bằng skills CLI.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
```

Để cố định bản đầu tiên, dùng `thongdn-it/skills@v0.1.0` làm nguồn.
CLI cũng hỗ trợ các host khác. Xem [bảng host](docs/host-matrix.md) để biết kết quả
và giới hạn đã ghi nhận; xem thêm [hướng dẫn cài đặt](docs/install-and-troubleshoot.md)
để xử lý lỗi.

Skill có công cụ Python 3.11+ tùy chọn. Khi dùng công cụ trong project, cài dependency
từ thư mục skill.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r .agents/skills/taskrudder/scripts/requirements.txt
```

Thử prompt sau trong Codex.

> $taskrudder Soạn báo cáo sprint với 5 việc đã lên kế hoạch, 3 đã nghiệm thu,
> 1 bị chặn và 1 đang làm. Chỉ dùng số liệu này và đề xuất bước tiếp theo.

Lưu chính sách workspace riêng trong `.taskrudder/workspace.toml` và giữ ngoài Git.
Thao tác Jira và Confluence cần connector và quyền phù hợp.

### Quyền và giới hạn

Xem nội dung skill và quyền của host trước khi dùng. Thao tác Jira hoặc Confluence
cần connector và quyền truy cập; cài skill không tự cấp các quyền đó. Script offline
không truy cập tracker hay chạy ngầm. Xem lại thay đổi được đề xuất và cấp quyền
khi cần; con người phải nghiệm thu trước khi đánh dấu công việc Done. Skill dùng dữ
liệu host cung cấp, vì vậy không đưa credential hay dữ liệu workspace riêng vào ví
dụ và commit. Kết quả là bản nháp cho đến khi được xem xét; không coi thiếu quyền
hoặc thiếu bằng chứng là thao tác thành công.

### Phát triển local

Chạy các lệnh ở phần English từ thư mục gốc. [Hướng dẫn kiểm tra](docs/how-to-verify.md)
giải thích từng bước. Xem [quy trình](skills/taskrudder/references/workflow.md),
[hướng dẫn đóng góp](CONTRIBUTING.md) và [chính sách bảo mật](SECURITY.md).
Giấy phép [MIT](LICENSE). Xem [hướng dẫn phát hành](docs/publishing.md).

## Support TaskRudder / Ủng hộ TaskRudder

[⭐ GitHub Sponsors](https://github.com/sponsors/thongdn-it)

If TaskRudder saves you time, you can [buy me a coffee](https://buymeacoffee.com/thongdn.it).

Nếu TaskRudder giúp bạn tiết kiệm thời gian, bạn có thể [mời tôi một ly cà phê](https://buymeacoffee.com/thongdn.it).
