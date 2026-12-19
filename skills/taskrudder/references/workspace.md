# Workspace policy / Chính sách workspace

## English

Copy `workspace.example.toml` to `.taskrudder/workspace.toml` in the working directory.
That directory is ignored by Git. The loader defaults to UTC and the generic method
when the private file is absent. An explicitly selected file must exist.

Version 1 accepts the timezone, methodology, role names and canonical field mappings.
Use IANA timezone names and unique tracker field IDs. Discover actual fields and roles
through the connector before use. Configuration describes mappings and grants no rights.
Keep credentials in the host's credential store.
Use [department policy](department-policy.md) for versioned overrides and migrations.

## Tiếng Việt

Sao chép `workspace.example.toml` vào `.taskrudder/workspace.toml` trong thư mục làm việc.
Git bỏ qua thư mục này. Khi thiếu file riêng, mặc định là UTC và phương pháp generic.
File được chỉ định trực tiếp phải tồn tại.

Phiên bản 1 nhận múi giờ, phương pháp, tên vai trò và ánh xạ trường chuẩn.
Dùng tên múi giờ IANA và ID trường tracker duy nhất. Khám phá trường và vai trò thực tế
qua connector trước khi dùng. Cấu hình chỉ mô tả ánh xạ và không cấp quyền.
Lưu thông tin đăng nhập trong kho thông tin xác thực của host.
Xem [chính sách phòng ban](department-policy.md) cho override và migration có phiên bản.
