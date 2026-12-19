# Event history / Lịch sử sự kiện

## English

Each event has a stable namespaced ID, entity ID, type, source, verification status,
occurrence time and recording time. Times include an offset. A payload may contain
`changes`, a list of objects with `field`, `before` and `after`. Unknown values may be null.

The offline `event_history` function removes identical repeats in input order. A
conflicting reuse of an ID fails. A correction has its own ID and refers to a previous
event for the same entity through `correction_of`. Both records remain in the output.
Supply originals before corrections. This function does not persist or authenticate
records. Jira comments and tracker history can change and are best effort evidence.

## Tiếng Việt

Mỗi sự kiện có ID theo namespace, ID thực thể, loại, nguồn, mức xác minh, thời điểm
xảy ra và ghi nhận. Timestamp có múi giờ. Payload có thể chứa danh sách `changes`
với `field`, `before` và `after`. Giá trị chưa biết có thể là null.

Hàm offline `event_history` loại bản lặp giống nhau theo thứ tự đầu vào. ID trùng
nhưng nội dung khác sẽ báo lỗi. Bản sửa có ID riêng và trỏ tới sự kiện trước của
cùng thực thể qua `correction_of`. Kết quả giữ cả hai bản. Đưa bản gốc trước bản sửa.
Hàm không lưu trữ hoặc xác thực bản ghi. Comment Jira và lịch sử tracker có thể thay
đổi và chỉ cung cấp bằng chứng theo khả năng.
