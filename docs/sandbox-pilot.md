# Sandbox pilot / Thử nghiệm sandbox

## English

Run `python tools/pilot.py` for the in-memory host contract pilot. It checks
create, update, readback, stale versions, a Confluence page, QA and the sprint
approval gate. It uses synthetic data and has no network access.

Live acceptance requires an explicitly authorized Jira Free sandbox and a
Confluence space. Discover permissions and fields, use synthetic issues, read back
each write and test the sprint as a dry run. Record versions, evidence and missing
capabilities. Do not run the pilot against a production project. Live acceptance
remains unverified until the owner supplies an authorized sandbox.

## Tiếng Việt

Chạy `python tools/pilot.py` để kiểm tra hợp đồng host trong bộ nhớ. Pilot kiểm tra
tạo, sửa, đọc lại, phiên bản cũ, trang Confluence, QA và quyền bắt đầu sprint.
Dữ liệu giả lập và không gọi mạng.

Nghiệm thu trực tiếp cần sandbox Jira Free và space Confluence được cấp quyền rõ.
Khám phá quyền và trường, dùng issue giả lập, đọc lại từng thay đổi và dry run sprint.
Ghi phiên bản, bằng chứng và khả năng còn thiếu. Tránh chạy trên project production.
Nghiệm thu trực tiếp vẫn chưa xác minh khi chưa có sandbox được duyệt.

## Read-only evidence / Bằng chứng chỉ đọc

On 2026-12-17, Atlassian MCP returned two Jira issues in two pages and one
Confluence page. Local adapters mapped the returned data. Jira create metadata was
also inspected. No writes were attempted. This checks read mapping only. The
authorized live write and sprint dry-run pilot remains pending.

Ngày 2026-12-17, Atlassian MCP trả hai issue Jira qua hai trang và một trang
Confluence. Adapter local đã ánh xạ dữ liệu trả về. Đã xem metadata tạo issue Jira.
Chưa thử ghi. Kết quả chỉ xác minh ánh xạ dữ liệu đọc. Pilot ghi thật và dry run
sprint trong sandbox được phép vẫn chờ.
