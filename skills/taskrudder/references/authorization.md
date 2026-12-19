# Authorization / Phân quyền

## English

The offline authorization check takes an operation, an exact resource, an aware time
and an optional grant. Read only mode denies all writes. Bounded write mode permits
listed normal actions only within an active grant. High risk actions require a separate
explicit grant with the high risk flag and mode. Unknown actions are denied.
For links, assignments and sprint membership, the grant must also name the
specific target. A grant for an issue alone does not authorize arbitrary targets.

The host must authenticate the approver and protect grants from modification. Classify
operations by their actual effect before checking them. A production or payment change
must use a high risk action. Enforce connector permissions at execution time.

## Tiếng Việt

Kiểm tra quyền offline nhận thao tác, tài nguyên chính xác, thời gian có múi giờ và
quyền được cấp. Chế độ chỉ đọc chặn mọi thao tác ghi. Chế độ ghi có phạm vi chỉ cho
phép thao tác thường trong thời hạn quyền. Thao tác rủi ro cao cần quyền duyệt riêng,
cờ rủi ro cao và chế độ tương ứng. Thao tác chưa biết bị từ chối.
Với liên kết, phân công và thêm vào sprint, quyền phải nêu đúng đích cụ thể.

Host phải xác thực người duyệt và bảo vệ quyền đã cấp. Phân loại theo tác động thực tế.
Thay đổi production hoặc thanh toán cần dùng thao tác rủi ro cao. Kiểm tra quyền
connector khi thực thi.
