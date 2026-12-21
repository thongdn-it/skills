# Contributing / Đóng góp

## English

Use Python 3.11 or newer. Follow the setup in the README, run the discovery check,
pytest and Ruff, and include the results in your change description. Add tests for
changed behavior and update both language sections when behavior changes.

Keep examples synthetic. Exclude credentials, private workspace data and personal
information from commits, PR descriptions, screenshots, logs and attachments.
Inspect the staged diff and generated files before sharing; use the private route
in [SECURITY.md](SECURITY.md) for vulnerability details. Record provenance and
license notices for third-party material; see [the review](docs/third-party-review.md).
Run `python tools/check_public_files.py --staged` to check common private-data
patterns before submitting a pull request.
Describe the scope and evidence of changes for review. A maintainer must
approve releases and changes to the public name or license. See [adding a skill](docs/adding-skills.md)
for the template and catalog checks.

## Tiếng Việt

Dùng Python 3.11 trở lên. Làm theo hướng dẫn README, chạy discovery, pytest và Ruff,
rồi ghi kết quả vào mô tả thay đổi. Thêm test cho hành vi thay đổi và cập nhật cả
hai ngôn ngữ khi hành vi thay đổi.

Dùng ví dụ giả lập. Không đưa thông tin xác thực, dữ liệu workspace riêng hoặc dữ liệu
cá nhân vào commit, mô tả PR, ảnh, log hay file đính kèm. Kiểm tra staged diff và
file sinh ra trước khi chia sẻ; gửi chi tiết lỗ hổng theo kênh riêng trong
[SECURITY.md](SECURITY.md). Ghi nguồn và thông báo giấy phép tài nguyên bên thứ ba;
Chạy `python tools/check_public_files.py --staged` trước khi gửi pull request.
xem [bản rà soát](docs/third-party-review.md). Mô tả phạm vi và bằng chứng để review. Maintainer cần duyệt phát hành,
tên public và thay đổi giấy phép. Xem [hướng dẫn thêm skill](docs/adding-skills.md)
để dùng template và kiểm tra danh mục.
