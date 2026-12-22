# Ads Audit

An Agent Skill for reviewing advertising integrations, consent, placements,
user experience and revenue evidence. It starts read-only and requires explicit
scope before changing code. Static hints cannot establish legal compliance or
actual ad delivery.

## Install

From your project directory, install the latest default-branch version:

```sh
npx skills add thongdn-it/skills --skill ads-audit -a codex
```

To make the skill available across projects, install it globally instead:

```sh
npx skills add thongdn-it/skills --skill ads-audit -a codex --global
```

To pin version 1.1.0, use this source instead

```sh
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0 --skill ads-audit -a codex
```

For Claude Code, Gemini CLI or Antigravity, replace `codex` with
`claude-code`, `gemini-cli` or `antigravity`. Reload the host if needed.
Use `--skill taskrudder ads-audit` to install both skills.

## Ask the agent

```text
$ads-audit Run quick-audit on this project. Read only, cite files and lines,
and identify unverified findings. Do not change code.
```

In Codex CLI or the IDE extension, type `$` to select the skill or run
`/skills` to browse available skills. `/ads-audit` is not the skill invocation
syntax. If the skill is missing, check its `SKILL.md` installation location
and reload Codex. In Antigravity, type `/ads-audit` and select the skill from
the menu. Start a new conversation if it was installed during the session.
In ChatGPT, use `@` to select an available skill.

In Claude Code, type `/ads-audit` to invoke the installed skill. If it is
missing, check the project’s `.claude/skills/ads-audit/SKILL.md` or the
personal `~/.claude/skills/ads-audit/SKILL.md` and start a new session.
Claude Code authentication is separate from the Claude browser session.

In Gemini CLI, use `/skills list` to check discovery and `/skills reload`
after installation. Ask Gemini to use the `ads-audit` skill for the review
and approve activation when prompted. Check `.gemini/skills/ads-audit/SKILL.md`
or `~/.gemini/skills/ads-audit/SKILL.md` if it is missing. Gemini CLI also
discovers skills in `.agents/skills/` and `~/.agents/skills/`.

### Claude and Gemini in the browser

Web accounts have their own skill libraries. Installing a local CLI skill
does not add it to the web library. In Claude, open **Plugins**, choose
**Add → Upload plugin**, and upload a ZIP of the skill folder. Code execution
must be enabled in Settings → Capabilities for skills to work.
[Claude help](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

In Gemini, open **Customize → Skills → Create → Upload**, select a folder or
ZIP with `SKILL.md` in its main folder, review it and choose **Create**.
Type `/` in a new chat to browse available skills. The web skill cannot
automatically scan a local repository. Provide approved files or findings as
context. Scripts that require internet access are unsupported.
[Gemini help](https://support.google.com/gemini/answer/17094296)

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

## Hướng dẫn tiếng Việt

### Cài đặt

Trong thư mục dự án, chạy

```sh
npx skills add thongdn-it/skills --skill ads-audit -a codex
```

Để dùng trong mọi dự án, thêm `--global`. Để cố định bản 1.1.0, thay nguồn bằng
`https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0`.

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` nếu dùng
host tương ứng. Tải lại ứng dụng nếu kỹ năng chưa xuất hiện.
Dùng `--skill taskrudder ads-audit` để cài cả hai skill.

### Bắt đầu kiểm tra

Gửi cho tác nhân yêu cầu sau

```text
$ads-audit Kiểm tra quảng cáo ở chế độ quick-audit. Chỉ đọc mã,
nêu tệp và dòng, ghi rõ điểm chưa xác minh. Không sửa mã.
```

Trong Codex CLI hoặc tiện ích IDE, gõ `$` để chọn skill hoặc dùng `/skills`
để xem danh sách. Nếu chưa thấy, kiểm tra vị trí `SKILL.md` và tải lại Codex.
Trong Antigravity, gõ `/ads-audit` và chọn skill trong menu. Nếu vừa cài,
hãy mở cuộc trò chuyện mới. Trong ChatGPT, dùng `@` để chọn skill có sẵn.

Trong Claude Code, gõ `/ads-audit`. Nếu chưa thấy, kiểm tra
`.claude/skills/ads-audit/SKILL.md` trong dự án hoặc
`~/.claude/skills/ads-audit/SKILL.md` rồi mở phiên mới. Phiên đăng nhập
Claude Code độc lập với phiên Claude trên trình duyệt.

Trong Gemini CLI, dùng `/skills list` để kiểm tra và `/skills reload`
sau khi cài. Yêu cầu Gemini dùng skill `ads-audit` và xác nhận kích hoạt
khi được hỏi. Nếu chưa thấy, kiểm tra `.gemini/skills/ads-audit/SKILL.md`
hoặc `~/.gemini/skills/ads-audit/SKILL.md`. Gemini CLI cũng tìm trong
`.agents/skills/` và `~/.agents/skills/`.

### Claude và Gemini trên trình duyệt

Tài khoản web có thư viện skill riêng. Cài skill cho CLI không tự thêm vào
thư viện web. Trong Claude, mở **Plugins → Add → Upload plugin** và tải ZIP
thư mục skill. Bật thực thi mã trong Settings → Capabilities để dùng skill.
[Hướng dẫn Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

Trong Gemini, mở **Customize → Skills → Create → Upload**, chọn thư mục hoặc
ZIP có `SKILL.md` ở thư mục chính, kiểm tra rồi chọn **Create**. Gõ `/`
trong chat mới để xem skill. Skill trên web không tự quét repo local. Cung cấp
tệp hoặc kết quả được phép chia sẻ làm ngữ cảnh. Gemini không hỗ trợ script
cần truy cập Internet.
[Hướng dẫn Gemini](https://support.google.com/gemini/answer/17094296)


Với bản kiểm tra đầy đủ, cung cấp thị trường, đối tượng, mạng quảng cáo,
gói miễn phí hoặc trả phí và bằng chứng thử nghiệm hiện có.

| Chế độ | Công dụng |
| --- | --- |
| `quick-audit` | Tìm dấu hiệu SDK, vị trí quảng cáo và sự đồng ý của người dùng trong mã. |
| `full-audit` | Xem bằng chứng về mã, chính sách, trải nghiệm và doanh thu. |
| `pre-release` | Kiểm tra bằng chứng trước phát hành và phương án hoàn tác. |
| `ux-review` | Đánh giá vị trí hiển thị và gián đoạn thao tác. |
| `placement-plan` | Lập phương án vị trí và biện pháp kiểm soát. |
| `revenue-review` | Phân tích số liệu doanh thu đã cung cấp. |
| `re-audit` | So sánh với báo cáo trước. |
| `policy-update` | Rà soát nguồn chính thức và phạm vi áp dụng. |

### Khi cần sửa mã

Yêu cầu tác nhân liệt kê mã định danh và đề xuất. Duyệt các mã này, đường dẫn được sửa,
nhánh và các ngoại lệ trước khi cho phép sửa. Sau khi sửa, yêu cầu chạy
`re-audit`, ghi bằng chứng và các điểm còn cần kiểm tra thực tế.

### Quét bằng dòng lệnh

Từ thư mục kỹ năng đã cài, dùng Python 3.11 trở lên

```sh
python3 scripts/audit.py quick-audit --project /path/to/project > scan.json
python3 scripts/audit.py re-audit --project /path/to/project --previous scan.json
```

Công cụ chỉ đọc tệp cục bộ và xuất JSON. Để xuất báo cáo Markdown, tạo môi
trường Python, cài `scripts/requirements.txt`, điền mẫu
`assets/report-example.json` rồi chạy

```sh
python3 scripts/render_report.py assets/report-example.json --format markdown
```

Kiểm tra đường dẫn và định danh riêng tư trước khi chia sẻ báo cáo. Kết quả
quét tĩnh chưa xác nhận tuân thủ pháp luật hoặc quảng cáo thực sự hiển thị.
Hãy kiểm tra sự đồng ý, trường hợp không có quảng cáo để hiển thị và giao diện trong môi trường thử nghiệm được phép.
Xem thêm [quy trình](references/workflow.md), [các chế độ](references/modes.md)
và [rà soát chính sách](references/policy.md).
