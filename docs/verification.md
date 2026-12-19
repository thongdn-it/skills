# Verification / Xác minh

## TaskRudder · 2026-12-19

All 133 tests passed on each of Python 3.11.18, 3.12.16 and 3.13.18.
Ruff and Codex discovery passed locally. See the [host matrix](host-matrix.md).
The earlier model prompts and live read checks below cover an earlier revision.

Cả 133 test đều đạt trên từng phiên bản Python nêu trên. Ruff và discovery
Codex đạt trên máy local. Các lượt model và đọc dữ liệu thật bên dưới thuộc
phiên bản trước đó.

## Archive / Lưu trữ

> Results for the earlier revision of TaskRudder.
> Kết quả của phiên bản TaskRudder trước đó.

## English

On 2026-12-17, local code commit `07a16ff` and skill tree
`fd579e6e38a2e6b6d441d1af6fd1993bb9cd379f` passed 133 pytest tests and Ruff on
Python 3.11.18, 3.12.16 and 3.13.18 on macOS. The unpacked archive smoke test,
synthetic pilot and opt-in automation demo passed. The deterministic ZIP SHA-256 is
`a36f7dcde427d9f4eab600df684776e4a30b1f0a44d99342f43cee07c680abdf`.
The archive smoke test covered discovery, validation and JSON, Markdown, CSV and HTML
reports. Codex CLI 0.166.0 also passed positive and negative discovery with zero host errors.

A live read-only Atlassian MCP check mapped two Jira issues across two pages through
the local reader and mapped a Confluence page through the local adapter. Jira create
metadata was inspected. No Jira or Confluence writes were made in this check.
The write and stale-version tests used synthetic hosts. See [sandbox pilot](sandbox-pilot.md).

Earlier on the same day, Codex CLI 0.166.0 passed positive and negative discovery.
Three read-only model turns in a temporary project tested explicit and implicit
sprint-report prompts and unrelated arithmetic. Both report cases read references
and returned 2/3 accepted. The arithmetic case did not read the skill. Skills CLI
1.10.0 installed the local archive into a temporary Codex project with telemetry
and remote audit disabled. These activation and installation checks preceded the
latest code changes. See [host matrix](host-matrix.md) for their scope.

At the time of this archived check, remote CI, a live authorized sandbox write pilot,
remote security audit, published-ref installation, other hosts and owner approval
remained outstanding. See the [acceptance matrix](acceptance-matrix.md)
for ticket-level evidence and [verification commands](how-to-verify.md).

## Tiếng Việt

Ngày 2026-12-17, commit mã local `07a16ff` và cây skill
`fd579e6e38a2e6b6d441d1af6fd1993bb9cd379f` đạt 133 test pytest và Ruff trên
Python 3.11.18, 3.12.16 và 3.13.18 trên macOS. Smoke test bản giải nén, pilot giả
lập và demo tự động hóa opt-in đều đạt. SHA-256 ZIP tái lập là
`a36f7dcde427d9f4eab600df684776e4a30b1f0a44d99342f43cee07c680abdf`.
Smoke test kiểm tra discovery, validation và báo cáo JSON, Markdown, CSV, HTML.

MCP Atlassian chỉ đọc đã ánh xạ hai issue Jira qua hai trang và một trang Confluence
qua adapter local. Đã xem metadata tạo issue Jira. Lượt kiểm tra không ghi vào Jira
hoặc Confluence. Test ghi và phiên bản cũ dùng host giả lập. Xem [pilot sandbox](sandbox-pilot.md).

Trước đó cùng ngày, Codex CLI 0.166.0 đạt discovery đúng và đối chứng. Ba lượt
model chỉ đọc trong project tạm thử báo cáo sprint có và không nêu tên skill cùng
phép tính không liên quan. Hai lượt báo cáo đọc reference và trả đúng 2/3 nghiệm thu.
Lượt phép tính không đọc skill. Skills CLI 1.10.0 cài archive local vào project Codex
tạm khi tắt telemetry và audit từ xa. Các bài thử kích hoạt và cài đặt này diễn ra
trước lượt sửa mã mới nhất. Xem phạm vi trong [bảng host](host-matrix.md).

Tại thời điểm kiểm tra lưu trữ này, CI từ xa, pilot ghi trong sandbox được phép,
audit bảo mật từ xa, cài từ ref đã phát hành, host khác và phê duyệt của chủ sở hữu
vẫn còn chờ. Xem [bảng nghiệm thu](acceptance-matrix.md) và
[lệnh kiểm tra](how-to-verify.md).
