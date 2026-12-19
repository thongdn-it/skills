# Optional automation / Tự động hóa tùy chọn

## English

Scheduling is opt-in. `plan_schedule` prepares a read-only proposal for a specific
identity and scope after a time-limited, high-risk approval. It never creates a job,
starts a process or runs in the background. A host implementing scheduling must
recheck permissions on every run, support cancellation and record execution evidence.

Use the offline report command with `--format html` for a static, escaped dashboard.
It contains no scripts or network resources. The MCP server proposal is documented
in the repository. A server, scheduler and hosting remain separate products.

## Tiếng Việt

Lịch chạy cần người dùng chủ động chọn. `plan_schedule` chỉ tạo đề xuất đọc cho
identity và scope cụ thể sau khi được duyệt rủi ro cao có thời hạn. Hàm không tạo
job, khởi động process hoặc chạy nền. Host triển khai lịch phải kiểm tra quyền mỗi
lần chạy, hỗ trợ hủy và lưu evidence.

Dùng lệnh report offline với `--format html` để tạo dashboard tĩnh đã escape.
Dashboard không có script hay tài nguyên mạng. Đề xuất MCP server nằm trong
repository. Server, scheduler và hosting là sản phẩm riêng.
