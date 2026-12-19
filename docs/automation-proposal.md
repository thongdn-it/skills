# Automation proposal / Đề xuất tự động hóa

## English

The skill provides a pure scheduling proposal and a static HTML report. No service,
daemon, timer or MCP server is installed. Run `python tools/demo_automation.py`
for a synthetic opt-in example.

A separate MCP server could expose read, search and verification tools scoped to
a host identity. Each request would authenticate the caller, enforce resource
scope, limit output and record a redacted audit event. Write tools would require
the same bounded grants and readback as the skill. High-risk operations would
remain separately approved. A scheduler would need explicit enrollment, expiring
credentials, per-run authorization, cancellation and an owner for failures.
Deployment, hosting, secret management and operational support require a separate
review. No server or schedule is started by this proposal.

## Tiếng Việt

Skill cung cấp đề xuất lịch thuần và báo cáo HTML tĩnh. Không cài dịch vụ,
daemon, timer hoặc MCP server. Chạy `python tools/demo_automation.py` để xem ví dụ
giả lập có opt-in.

MCP server riêng có thể cung cấp công cụ đọc, tìm kiếm và xác minh theo identity
của host. Mỗi request xác thực người gọi, kiểm tra scope, giới hạn đầu ra và ghi
audit đã che dữ liệu nhạy cảm. Công cụ ghi cần cùng grant có phạm vi và readback.
Thao tác rủi ro cao cần duyệt riêng. Scheduler cần đăng ký rõ ràng, credential
hết hạn, kiểm tra quyền mỗi lần chạy, khả năng hủy và owner xử lý lỗi.
Triển khai, hosting, quản lý secret và hỗ trợ vận hành cần review riêng.
Đề xuất này không khởi động server hoặc lịch chạy.
