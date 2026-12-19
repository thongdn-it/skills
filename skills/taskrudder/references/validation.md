# Offline validation / Kiểm tra offline

## English

Install the skill's Python requirements, then run
`python scripts/taskrudder.py validate assets/example.json` from the skill directory.
Exit 0 means valid, 1 means a validation error and 2 means input could not be read.
The JSON output identifies each invalid record. The bundle contains the actors and
work items referenced by assignments and runs. A committed item needs a human
owner, due date and due approval ID. Active items need acceptance criteria.
Unknown values remain null. The command makes no network calls.

The recovery contract checks authorization and the current canonical record before
a write. A host adapter must enforce unique keys and version checks. After an
ambiguous response, read back the record and inspect the result before retrying.

## Tiếng Việt

Cài dependency Python của skill rồi chạy
`python scripts/taskrudder.py validate assets/example.json` trong thư mục skill.
Mã 0 là hợp lệ, 1 là lỗi kiểm tra và 2 là lỗi đọc đầu vào. JSON đầu ra chỉ rõ bản
ghi sai. Bundle chứa actor và công việc được phân công hoặc lần chạy tham chiếu.
Công việc cam kết cần người chịu trách nhiệm, hạn và ID duyệt hạn. Công việc
đang hoạt động cần tiêu chí nghiệm thu. Giá trị chưa biết giữ null. Lệnh không gọi mạng.

Hợp đồng recovery kiểm tra quyền và bản ghi chuẩn trước khi ghi. Adapter của host
phải bảo đảm khóa duy nhất và kiểm tra phiên bản. Khi kết quả chưa rõ, đọc lại
bản ghi và kiểm tra trước khi thử lại.
