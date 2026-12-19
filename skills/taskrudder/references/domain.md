# Domain contracts / Hợp đồng miền

## English

Version 1.0 schemas live in scripts/taskrudder_core/schemas/domain-v1.json. Records
cover organizations, teams, portfolios, projects, work items, actors, iterations,
assignments, runs, reviews, evidence, events, releases, incidents and reports.
IDs use a stable source namespace and local identifier
(for example `tracker:sample-1`); never derive identity from a title. A null value
means unknown or unavailable, not zero or false. Timestamps require an offset;
preserve local dates when the source supplies dates only. Validate records with
`taskrudder_core.domain.validate_record` after installing the package.

## Tiếng Việt

Schema phiên bản 1.0 nằm trong thư mục schemas. Các bản ghi gồm tổ chức, nhóm,
danh mục dự án, dự án, công việc, tác nhân, kỳ, phân công, lần chạy, review,
bằng chứng, sự kiện, phát hành, sự cố và báo cáo.
ID dùng namespace nguồn ổn định và định danh local; không dùng tiêu đề làm ID.
Null là chưa biết hoặc thiếu dữ liệu, khác số 0 và false. Timestamp cần offset;
giữ ngày địa phương nếu nguồn chỉ cung cấp ngày. Dùng hàm validate_record để kiểm tra.
