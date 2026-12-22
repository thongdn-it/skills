# Thong Dang Skills

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="resources/brand/project-icon-dark.png">
  <img src="resources/brand/project-icon.png" alt="Skills project icon" width="96" height="96">
</picture>

[English](#english) · [Tiếng Việt](#tiếng-việt) · [GitHub Sponsors](https://github.com/sponsors/thongdn-it) · [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it)

## English

A collection of portable Agent Skills for project delivery, advertising review and
frontend engineering. Each skill includes instructions and supporting resources.

### Available skills

| Skill | Purpose | Guide |
| --- | --- | --- |
| **TaskRudder** | Plan work, track delivery, coordinate human and AI handoffs, check quality and draft Jira or Confluence reports. | [Installation](skills/taskrudder/README.md) · [Quickstart](skills/taskrudder/references/quickstart.md) · [Skill instructions](skills/taskrudder/SKILL.md) |
| **Ads Audit** | Review advertising SDKs, consent, placements, user experience, revenue and policy evidence. Plan changes and re-audit them. | [Usage guide](skills/ads-audit/README.md) · [Skill instructions](skills/ads-audit/SKILL.md) |
| **Frontend** | Preview and install curated frontend skills for web and mobile projects. | [Installation](skills/frontend/README.md) · [Installer guide](docs/frontend/README.md) · [Skill instructions](skills/frontend/SKILL.md) |

[Brand assets](resources/brand/README.md) include the logo, skill icons and social previews.

### Frontend skill bundle

Install the `frontend` guide from GitHub with
`npx skills add thongdn-it/skills --skill frontend -a codex`.
The guide helps you preview and install upstream skills. The CLI requires
Node.js, Python 3.11+ and network access for installation.
For a ready-to-install selection, see the [React + Next.js Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B).

Install curated upstream skills for web and mobile engineering with the
[frontend catalog and installer](docs/frontend/README.md). Use `frontend-skills`
via `npm run` (defaults to `react` + `nextjs` with auto-included SEO for web
projects and i18next detection) or keep the legacy `--profile` mode.

```sh
npm run frontend-skills -- install --dry-run --project /path/to/app
npm run frontend-skills -- install --framework vue --cloud cloudflare --agent codex --project /path/to/app
python3 tools/install_frontend_skills.py --profile core --agent codex --project /path/to/app
```

### Installation

Install Node.js with `npx`, then run these commands from your project directory.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill frontend -a codex
```

To install all three in one command

```sh
npx skills add thongdn-it/skills --skill taskrudder ads-audit frontend -a codex
```

Add `--global` to install for your user across projects. The `frontend` skill
is the installer guide. Installing it alone does not download the upstream
frontend skills. Use the [frontend installer](docs/frontend/README.md) or
[Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B) for those skills.

Replace `codex` with `claude-code`, `gemini-cli` or `antigravity` for the
corresponding host. Reload the host if needed. See the
[installation guide](docs/install-and-troubleshoot.md) and
[host compatibility matrix](docs/host-matrix.md) for tested capabilities.

To pin a release, use `https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0`,
`https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0` or
`https://github.com/thongdn-it/skills/tree/frontend-v0.1.0` as the source.

### Usage

Example prompts in Codex:

```text
$taskrudder Draft a sprint report from the data I provide. Identify blockers and next actions.
$ads-audit Run quick-audit on this project. Read only and cite files, lines and unverified findings.
```

TaskRudder requires an authorized host connector for Jira or Confluence actions.
Ads Audit offers eight modes: `quick-audit`, `full-audit`, `pre-release`,
`ux-review`, `placement-plan`, `revenue-review`, `re-audit` and
`policy-update`. Approve finding IDs, paths and the branch before code changes.
Static findings need appropriate runtime and legal review.

### Repository structure

```text
skills/       Installable skills, scripts, references and assets
docs/         Installation, development and release documentation
resources/    Research prototypes, policy drafts, brand assets and marketing drafts
release/      Release notes and templates
templates/    Starters for new skills
tools/        Repository validation and packaging tools
tests/        Automated tests and synthetic fixtures
```

### Development

Repository checks require Python 3.11 or newer.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python tools/validate_skills.py
python tools/validate_policy_rules.py
python -m pytest
ruff check .
```

See [verification](docs/how-to-verify.md), [contributing](CONTRIBUTING.md) and
[security](SECURITY.md). Licensed under [MIT](LICENSE).

### Support

Support development via [GitHub Sponsors](https://github.com/sponsors/thongdn-it)
or [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it). Explore more open-source
projects on [GitHub](https://github.com/thongdn-it), including
[Isolate Flutter](https://github.com/thongdn-it/isolate_flutter).

## Tiếng Việt

Bộ kỹ năng cho tác nhân AI hỗ trợ quản lý công việc, đánh giá quảng cáo và
phát triển frontend. Mỗi kỹ năng gồm hướng dẫn và tài nguyên đi kèm.

### Kỹ năng hiện có

| Kỹ năng | Công dụng | Hướng dẫn |
| --- | --- | --- |
| **TaskRudder** | Lập kế hoạch, theo dõi tiến độ, phối hợp bàn giao giữa con người và AI, kiểm tra chất lượng và soạn báo cáo Jira hoặc Confluence. | [Bắt đầu nhanh](skills/taskrudder/references/quickstart.md) · [Hướng dẫn kỹ năng](skills/taskrudder/SKILL.md) |
| **Ads Audit** | Rà soát bộ công cụ quảng cáo, sự đồng ý của người dùng, vị trí hiển thị, trải nghiệm, doanh thu và bằng chứng chính sách. Hỗ trợ lập phương án và kiểm tra lại. | [Hướng dẫn sử dụng](skills/ads-audit/README.md) · [Hướng dẫn kỹ năng](skills/ads-audit/SKILL.md) |
| **Frontend** | Xem trước và cài bộ skill frontend cho dự án web và mobile. | [Hướng dẫn cài](docs/frontend/README.md) · [Hướng dẫn kỹ năng](skills/frontend/SKILL.md) |

### Bộ skill frontend

Cài hướng dẫn `frontend` từ GitHub bằng
`npx skills add thongdn-it/skills --skill frontend -a codex`.
Hướng dẫn hỗ trợ xem trước và cài skill từ nguồn gốc. CLI cần Node.js,
Python 3.11+ và kết nối mạng khi cài.
Xem [pack React + Next.js trên Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B) để cài bộ chọn sẵn.

Cài bộ skill có sẵn từ nhiều nguồn uy tín cho web và mobile qua
[Danh mục và hướng dẫn cài](docs/frontend/README.md). Dùng lệnh
`npm run frontend-skills -- install` (mặc định `react` + `nextjs`, tự kèm SEO
cho web và tự phát hiện `i18next`) hoặc giữ chế độ cũ `--profile`.

### Cài đặt

Cài Node.js có `npx`, rồi chạy các lệnh sau trong thư mục dự án.

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill frontend -a codex
```

Cài cả ba bằng một lệnh

```sh
npx skills add thongdn-it/skills --skill taskrudder ads-audit frontend -a codex
```

Thêm `--global` để cài cho người dùng và dùng trong mọi dự án. Skill
`frontend` là hướng dẫn dùng installer. Cài riêng skill này chưa tải các
skill frontend từ nguồn bên thứ ba. Dùng [frontend installer](docs/frontend/README.md)
hoặc [pack Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B) để tải chúng.

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` theo ứng dụng
đang dùng. Tải lại ứng dụng nếu cần. Xem [hướng dẫn cài đặt](docs/install-and-troubleshoot.md)
và [bảng tương thích](docs/host-matrix.md) để biết phạm vi đã kiểm thử.

Để cố định phiên bản, dùng `https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0`,
`https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0` hoặc
`https://github.com/thongdn-it/skills/tree/frontend-v0.1.0` làm nguồn cài đặt.

### Sử dụng

Ví dụ yêu cầu trong Codex:

```text
$taskrudder Soạn báo cáo chu kỳ làm việc từ dữ liệu tôi cung cấp. Nêu việc bị chặn và bước tiếp theo.
$ads-audit Rà soát nhanh dự án này. Chỉ đọc và nêu tệp, dòng cùng các điểm chưa xác minh.
```

TaskRudder cần ứng dụng cung cấp kết nối được cấp quyền để thao tác với Jira
hoặc Confluence. Ads Audit có tám chế độ mang mã `quick-audit`, `full-audit`,
`pre-release`, `ux-review`, `placement-plan`, `revenue-review`, `re-audit` và
`policy-update`. Duyệt mã phát hiện, đường dẫn và nhánh trước khi sửa. Kết quả
quét tĩnh cần được bổ sung bằng kiểm thử thực tế và đánh giá pháp lý phù hợp.

### Cấu trúc thư mục

```text
skills/       Kỹ năng có thể cài đặt, mã lệnh, tài liệu và tài nguyên
docs/         Tài liệu cài đặt, phát triển và phát hành
resources/    Nguyên mẫu nghiên cứu, bản nháp chính sách, thiết kế và bài giới thiệu
release/      Ghi chú và mẫu phát hành
templates/    Mẫu tạo kỹ năng mới
tools/        Công cụ xác thực và đóng gói
tests/        Kiểm thử tự động và dữ liệu giả lập
```

### Phát triển

Các kiểm tra của kho mã cần Python 3.11 trở lên. Chạy các lệnh ở phần Development
bằng tiếng Anh từ thư mục gốc.

Xem [hướng dẫn kiểm tra](docs/how-to-verify.md), [hướng dẫn đóng góp](CONTRIBUTING.md)
và [chính sách bảo mật](SECURITY.md). Giấy phép [MIT](LICENSE).

### Ủng hộ

Ủng hộ qua [GitHub Sponsors](https://github.com/sponsors/thongdn-it) hoặc
[Buy Me a Coffee](https://buymeacoffee.com/thongdn.it). Xem thêm các dự án mã nguồn
mở trên [GitHub](https://github.com/thongdn-it), gồm
[Isolate Flutter](https://github.com/thongdn-it/isolate_flutter).
