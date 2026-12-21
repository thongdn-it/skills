# Ads Audit

An Agent Skill for reviewing advertising integrations, consent, placements,
user experience and revenue evidence. It starts read-only and requires explicit
scope before changing code. Static hints cannot establish legal compliance or
actual ad delivery.

## Install

After the release is published, install the pinned version in your project:

```sh
npx skills add thongdn-it/skills@ads-audit-v1.0.0 --skill ads-audit -a codex
```

For Claude Code, Gemini CLI or Antigravity, replace `codex` with
`claude-code`, `gemini-cli` or `antigravity`. Reload the host if needed.
Use `--skill taskrudder --skill ads-audit` to install both skills.

## Ask the agent

```text
$ads-audit Kiểm tra quảng cáo trong project này ở chế độ quick-audit.
Chỉ đọc mã, báo file và dòng, ghi các điểm chưa xác minh. Không sửa code.
```

For a full review, specify the product, markets, audience, Free/Pro tiers,
ad networks and available test evidence. For changes, approve finding IDs,
allowed paths, branch and exclusions. Ask for a re-audit after the patch.

| Mode | Use |
| --- | --- |
| `quick-audit` | Find static SDK, placement and consent hints. |
| `full-audit` | Review code, policy, UX and revenue evidence. |
| `pre-release` | Review test evidence, fallback and rollback. |
| `ux-review` | Review rendered placements and task interruption. |
| `placement-plan` | Propose placements with guardrails and rollback. |
| `revenue-review` | Analyze supplied historical metrics. |
| `re-audit` | Compare findings against a previous scan. |
| `policy-update` | Review official sources and applicability. |

## Run the local scanner

From the installed skill directory, with Python 3.11 or newer:

```sh
python3 scripts/audit.py quick-audit --project /path/to/project > scan.json
python3 scripts/audit.py re-audit --project /path/to/project --previous scan.json
```

The scanner reads local files and emits JSON. It never runs project code or
contacts ad networks. For a structured report, fill in
`assets/report-example.json` and use the optional renderer:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/render_report.py assets/report-example.json --format markdown
```

Review output for private paths and identifiers before sharing. A missing hint
does not prove a fix. Verify consent, no-fill and rendering in an authorized
test environment. See [workflow](references/workflow.md),
[modes](references/modes.md) and [policy review](references/policy.md).

## Tiếng Việt

Cài bằng lệnh trên rồi yêu cầu agent kiểm tra theo chế độ phù hợp. Cung cấp
thị trường, đối tượng, mạng quảng cáo và gói Free/Pro. Mặc định chỉ đọc.
Khi cần sửa, duyệt ID phát hiện, đường dẫn, nhánh và ngoại lệ trước.
Sau khi sửa, yêu cầu kiểm tra lại và ghi bằng chứng. Kết quả quét tĩnh chưa
xác nhận tuân thủ pháp luật hay hành vi quảng cáo thực tế.
