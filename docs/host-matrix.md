# Host compatibility / Tương thích host

## TaskRudder · 2026-12-19

Codex CLI 0.166.0 discovered TaskRudder in the test project and correctly returned
no project skill in the empty control. No host errors were reported. Run
`python tools/eval_codex_discovery.py` to reproduce this check without a model turn.

Codex CLI 0.166.0 nhận TaskRudder trong project thử, không phát hiện skill trong
project đối chứng và không báo lỗi. Lượt này chưa thử model tự chọn skill mới.

| Host | Installation | Discovery | Automatic activation |
| --- | --- | --- | --- |
| Codex CLI 0.166.0 | Project `.agents/skills/taskrudder` | Pass, positive and negative | Untested after rename |
| Claude Code | Project `.claude/skills/taskrudder` | Untested | Untested |
| Gemini CLI | Use its skills installer or project skill directory | Untested | Untested |
| Antigravity | Project `.agents/skills/taskrudder` | Untested | Untested |
| GitHub Copilot CLI | Project `.github/skills/taskrudder` or `.agents/skills/taskrudder` | Untested | Untested |

The host must supply its own connector and permissions for Jira and Confluence.
For each new host, record the version, date, discovery result, a relevant prompt,
an unrelated prompt and the tool capabilities actually observed.

References include the [Claude skills guide](https://code.claude.com/docs/en/skills),
[Gemini CLI guide](https://geminicli.com/docs/cli/using-agent-skills/),
[Antigravity guide](https://antigravity.google/docs/skills/) and
[Copilot CLI guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Tiếng Việt

Host cần connector và quyền riêng khi dùng Jira và Confluence. Ghi phiên bản,
ngày, prompt và công cụ đã thử cho từng host. Xem bảng trên để biết phạm vi.

## Conditional UI fallback / Phương án UI có điều kiện

For ChatGPT, Claude and Gemini web or desktop UI, skill installation and automatic
selection depend on the product and account. Where a skill interface is unavailable,
provide the relevant reference text and request a draft. Record the product, date,
prompt and available tools. These UI paths remain untested.

Với UI web hoặc desktop của ChatGPT, Claude và Gemini, khả năng cài và tự chọn skill
phụ thuộc sản phẩm và tài khoản. Nếu không có giao diện skill, cung cấp nội dung
reference phù hợp và yêu cầu bản nháp. Ghi sản phẩm, ngày, prompt và tool hiện có.
Các hướng UI này chưa được thử.
