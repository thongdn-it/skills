# Third-party material review / Rà soát tài nguyên bên thứ ba

## English

This is a preliminary inventory, not a clearance of every dependency or asset. The
root and TaskRudder `LICENSE` files are identical and retain the original 2026 Thong
Dang MIT notice. The MIT notice must accompany copies or substantial portions of
the covered software; see the [license text](../LICENSE). It does not automatically
relicense separately supplied third-party material.

On 2026-12-21 a local Python 3.12 environment reported the following metadata for
installed direct dependencies. It is a snapshot of installed versions, not a lock
file or proof of every future resolved version or transitive dependency:

| Package | Role | Installed version | Reported license metadata |
| --- | --- | --- | --- |
| jsonschema | Runtime | 4.26.0 | MIT expression |
| tzdata | Runtime on Windows | Not installed on macOS | Not checked |
| pytest | Development | 9.2.0 | MIT expression |
| ruff | Development | 0.17.8 | MIT expression |
| PyYAML | Development | 6.0.5 | MIT classifier |
| markdown-it-py | Development | 4.4.0 | MIT classifier |
| packaging | Development | 26.4 | Apache-2.0 OR BSD-2-Clause expression |

Before distributing a candidate, review the exact resolved direct and transitive
packages and any bundled files, their source, notices, licenses and obligations.
Record provenance and rights for examples, images, fonts, code and other imported
assets. Do not infer rights merely because no notice was found. The private
Ads Audit original remains unavailable. The new candidate uses repository-authored
scanner code and links to public policy sources; confirm provenance before release.
The package
archive contains the TaskRudder license; dependency packages installed separately
are not included by the archive builder.

## Tiếng Việt

Đây là kiểm kê sơ bộ, chưa xác minh quyền cho mọi dependency hay tài nguyên. Hai
file `LICENSE` ở gốc và trong TaskRudder giống nhau và giữ thông báo MIT 2026 Thong
Dang. Cần giữ thông báo bản quyền và giấy phép khi phân phối bản sao hoặc phần đáng
kể của phần mềm được cấp phép; xem [nội dung giấy phép](../LICENSE). Điều đó không
đương nhiên đổi giấy phép tài nguyên bên thứ ba.

Bảng trên là metadata của các dependency trực tiếp được cài trong môi trường Python
3.12 ngày 21/12/2026, không phải lock file hay bằng chứng cho phiên bản sau hoặc
dependency bắc cầu. `tzdata` chỉ dùng trên Windows và chưa cài/kiểm tra ở macOS.

Trước phân phối ứng viên, rà từng dependency trực tiếp và bắc cầu được resolve thực
tế cùng file đóng gói, nguồn, thông báo, giấy phép và nghĩa vụ. Ghi nguồn và quyền
sử dụng cho ví dụ, ảnh, font, code và tài nguyên nhập vào; không suy đoán quyền
chỉ vì không thấy thông báo. Bản Ads Audit cá nhân gốc chưa có để rà. Bản mới
dùng code scanner trong repo và liên kết nguồn chính thức; cần rà quyền trước phát hành. Archive
TaskRudder có kèm license của skill; các gói dependency cài riêng không nằm trong
archive do công cụ đóng gói tạo.

## Brand assets and license checks · 2026-12-21

The geometric marks, wordmarks and preview layouts in `resources/brand` were
created for this repository. The exports use system sans-serif fonts. No font
files, stock images or third-party logos are bundled. The MIT notice applies
to repository-authored material. Trademark similarity and rights clearance
remain subject to owner review before external use.

The root, TaskRudder and Ads Audit MIT license files were compared byte for
byte for this candidate. The tracked-text check covers selected credential and
local-path patterns. It skips binary assets and cannot establish that every
file is free of sensitive information.

## Tài sản thương hiệu và giấy phép

Các dấu hiệu hình học, wordmark và bố cục preview trong `resources/brand`
được tạo cho repo. Bản xuất dùng font sans-serif của hệ thống, không kèm file
font, ảnh stock hoặc logo bên thứ ba. Chủ dự án cần rà quyền và mức tương đồng
thương hiệu trước khi dùng bên ngoài. Ba file MIT ở gốc và hai skill đã được
so sánh từng byte. Công cụ chỉ kiểm tra một số mẫu trong văn bản và bỏ qua
file nhị phân.
