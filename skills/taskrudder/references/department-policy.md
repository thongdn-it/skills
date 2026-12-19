# Department policy / Chính sách phòng ban

## English

Use `policies.py` to validate a version 1 policy with workspace defaults and
department overrides. Overrides may change timezone, methodology, roles and field
mappings. They cannot grant permissions or change authorization rules. Resolve
operations and software profiles through the same validation. A trusted host must
still authorize every write.

Migrate a version 0 policy with `migrate_policy`. The returned copy retains
evidence and the original source in history. Review and store it privately.
Unknown versions and security overrides are rejected.

## Tiếng Việt

Dùng `policies.py` để kiểm tra policy phiên bản 1 gồm mặc định workspace và
override theo phòng ban. Override chỉ đổi múi giờ, phương pháp, vai trò và ánh xạ
trường. Override không cấp quyền hoặc đổi quy tắc authorization. Cả vận hành và
phần mềm dùng cùng bước kiểm tra. Host vẫn phải cấp quyền cho mỗi lần ghi.

Dùng `migrate_policy` để chuyển policy phiên bản 0. Bản trả về giữ evidence và
nguồn gốc trong lịch sử. Review và lưu riêng tư. Từ chối phiên bản lạ và override
bảo mật.
