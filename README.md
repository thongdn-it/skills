# Thong Dang Skills

[Tiếng Việt](#tiếng-việt) · [English](#english) · [GitHub Sponsors](https://github.com/sponsors/thongdn-it) · [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it)

## Tiếng Việt

Bộ Agent Skills cho công việc quản lý dự án và đánh giá quảng cáo. Mỗi skill có
hướng dẫn, tài liệu tham chiếu và công cụ Python tùy chọn để agent sử dụng trong dự án.

### Skill hiện có

| Skill | Công dụng | Hướng dẫn |
| --- | --- | --- |
| **TaskRudder** | Lập kế hoạch, theo dõi delivery, bàn giao Human/AI, kiểm tra chất lượng và soạn báo cáo Jira/Confluence. | [Quickstart](skills/taskrudder/references/quickstart.md) · [Skill](skills/taskrudder/SKILL.md) |
| **Ads Audit** | Rà SDK, consent, vị trí quảng cáo, UX, doanh thu và bằng chứng chính sách. Hỗ trợ lập phương án, kiểm tra lại sau sửa. | [Hướng dẫn sử dụng](skills/ads-audit/README.md) · [Skill](skills/ads-audit/SKILL.md) |

### Cài đặt

Cần Node.js có `npx`. Chạy trong thư mục dự án:

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
```

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` theo host.
Tải lại host nếu cần. Xem [hướng dẫn cài đặt](docs/install-and-troubleshoot.md)
và [bảng tương thích](docs/host-matrix.md) để biết phạm vi đã kiểm thử.

Để cố định bản phát hành, dùng `thongdn-it/skills@taskrudder-v0.2.0` hoặc
`thongdn-it/skills@ads-audit-v1.0.0` làm nguồn.

### Sử dụng

Ví dụ trong Codex:

```text
$taskrudder Soạn báo cáo sprint từ dữ liệu tôi cung cấp, nêu việc bị chặn và bước tiếp theo.
$ads-audit Chạy quick-audit cho dự án này. Chỉ đọc mã và báo file, dòng, điểm chưa xác minh.
```

TaskRudder hỗ trợ lập kế hoạch, bàn giao, theo dõi và báo cáo. Thao tác Jira hoặc
Confluence cần connector và quyền do host cung cấp. Ads Audit có tám chế độ
`quick-audit`, `full-audit`, `pre-release`, `ux-review`, `placement-plan`,
`revenue-review`, `re-audit` và `policy-update`. Khi sửa mã, hãy duyệt phạm vi
phát hiện, đường dẫn và nhánh trước. Quét tĩnh cần được bổ sung bằng kiểm thử
thực tế và đánh giá pháp lý phù hợp.

## English

Thong Dang Skills is a collection of portable Agent Skills for project delivery
and advertising review.

- [TaskRudder](skills/taskrudder/SKILL.md) supports planning, handoffs, quality
  checks and reporting with authorized Jira and Confluence connectors.
- [Ads Audit](skills/ads-audit/README.md) reviews advertising SDKs, consent,
  placements, UX, policy evidence and revenue. It supports eight review modes
  and scoped re-audits.

Install with the skills CLI from a project directory:

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
```

Choose `codex`, `claude-code`, `gemini-cli` or `antigravity` for the target host.
See the [host matrix](docs/host-matrix.md) for tested capabilities. For examples
and optional Python tools, see the skill guides linked above.

## Repository structure

```text
skills/       Installable skills and their scripts, references and assets
docs/         Installation, development and release documentation
resources/    Research prototypes, policy drafts, brand assets and marketing drafts
release/      Release notes and templates
templates/    Starter files for new skills
tools/        Repository validation and packaging tools
tests/        Automated tests and synthetic fixtures
```

## Development

Python 3.11 or newer is required for the repository checks.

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

## Support / Ủng hộ

If these skills help you, support their development via
[GitHub Sponsors](https://github.com/sponsors/thongdn-it) or
[Buy Me a Coffee](https://buymeacoffee.com/thongdn.it).
Bạn cũng có thể ủng hộ các dự án mã nguồn mở khác của tôi qua
[GitHub](https://github.com/thongdn-it), gồm
[skills](https://github.com/thongdn-it/skills) và
[isolate_flutter](https://github.com/thongdn-it/isolate_flutter).
