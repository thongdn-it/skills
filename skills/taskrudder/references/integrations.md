# Host integrations / Tích hợp host

## English

Discover host capabilities, permissions, field metadata and status mappings.
The Python adapters accept a host supplied callback that normalizes responses.
They contain no credentials or direct HTTP client. The callback must implement
the named operations, enforce permissions and preserve version preconditions.

Read all pages or mark the result partial. Search by canonical keys and aliases
before creation. Require scoped authorization for writes, verify readback and
reconcile timeouts before retrying. Jira operations require writable field metadata.
Confluence updates require the current page version. If a tool is unavailable,
return a draft or an unsupported result.

The local-file adapter requires an explicitly selected existing directory.
Use the shared scoped plan and readback path for writes. It uses per-record locks
and revision checks. Keep the directory private and inspect stale locks manually.
GitHub Projects uses a host callback. Enable writes only when the host can enforce
unique creation and version-guarded updates. Otherwise use read-only access.
The optional REST bridge is not included.

## Host operation contracts

For Jira Cloud, use the host's issue search and get tools with discovered field
IDs and status names. Follow every cursor. Use create metadata for the project
and issue type, and edit metadata for the current issue. Map native status names
to canonical states and retain the native issue key as the locator. Unknown
identity or an incomplete search must not authorize a write.

The Python host callback exposes `jira.find`, `jira.create_unique` and
`jira.update_versioned` only if it can guarantee the indicated uniqueness
and version precondition. Resolve assignees in both directions with
`jira.resolve_actor` and `jira.resolve_account`, using verified human identity.
If a date field is unavailable, `plan_dates` returns an audit fallback for an
authorized comment. Never write actual completion to Jira's resolution date.
Pass date evidence and due-date approval with the plan. Starting or reopening
requires evidence and a valid current-state transition. The host must retain
the operation evidence and verify it on readback.

For Confluence, resolve a canonical page key to one page with its ID, HTTPS URL,
version and body. Advertise `confluence.create_unique` or `confluence.update_versioned`
only when the host can enforce those guarantees. Verify the page ID, key,
version and body after writing. A timeout requires readback before retrying.
When a connector cannot enforce the preconditions, return a draft.

## Tiếng Việt

Khám phá khả năng host, quyền, metadata trường và ánh xạ trạng thái.
Adapter Python nhận callback của host để chuẩn hóa phản hồi. Adapter không chứa
credential hoặc HTTP client. Callback thực hiện thao tác đã đặt tên, kiểm tra quyền
và giữ điều kiện phiên bản.

Đọc đủ trang hoặc đánh dấu partial. Tìm khóa chuẩn và bí danh trước khi tạo.
Ghi cần quyền có phạm vi, đọc lại và đối chiếu timeout trước khi thử lại.
Jira cần metadata trường có thể ghi. Confluence cần phiên bản trang hiện tại.
Khi thiếu công cụ, trả bản nháp hoặc trạng thái unsupported.

Adapter file cục bộ cần thư mục có sẵn do người dùng chọn rõ. Khi ghi, dùng
luồng plan có quyền và readback chung. Adapter dùng khóa từng bản ghi và kiểm tra
revision. Giữ thư mục riêng tư và kiểm tra khóa cũ thủ công.
GitHub Projects dùng callback host. Chỉ bật ghi khi host bảo đảm tạo duy nhất
và cập nhật có kiểm tra phiên bản. Nếu thiếu, dùng chế độ chỉ đọc.
Chưa cung cấp REST bridge tùy chọn.

## Hợp đồng thao tác của host

Với Jira Cloud, dùng công cụ tìm kiếm và đọc issue của host sau khi khám phá ID
trường và tên trạng thái. Đọc hết cursor. Lấy metadata tạo theo project và loại
issue, metadata sửa theo issue hiện tại. Ánh xạ trạng thái sang dạng chuẩn và giữ
key Jira làm locator. Thiếu định danh hoặc tìm kiếm chưa đủ thì không ghi.

Callback Python chỉ cung cấp `jira.find`, `jira.create_unique`,
`jira.update_versioned` khi bảo đảm tính duy nhất và điều kiện phiên bản.
Dùng `jira.resolve_actor` và `jira.resolve_account` để xác minh người dùng là
con người. Khi thiếu trường ngày, `plan_dates` trả phương án comment audit cần
cấp quyền. Không ghi ngày hoàn thành thực tế vào resolution date.
Gửi bằng chứng ngày thực tế và duyệt hạn cùng plan. Bắt đầu hoặc mở lại cần
bằng chứng và chuyển trạng thái hợp lệ. Host phải lưu và xác minh evidence.

Với Confluence, ánh xạ khóa chuẩn tới một trang có ID, URL HTTPS, version và body. Chỉ bật
`confluence.create_unique` hoặc `confluence.update_versioned` khi host bảo đảm
điều kiện tương ứng. Đọc lại ID, khóa, version và body sau khi ghi. Nếu timeout,
đọc lại trước khi thử lại. Thiếu điều kiện bảo đảm thì trả bản nháp.
