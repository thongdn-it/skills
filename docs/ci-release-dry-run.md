# Skill release dry run / Diễn tập phát hành skill

## English

The manual `Skill release dry run` workflow is a read-only candidate check. Choose
`taskrudder` or `ads-audit`, specify a semantic version without the `v` prefix, and run it on the
candidate ref. It installs development dependencies, checks the catalog and skill,
runs tests and lint, builds and smoke-tests a temporary archive, verifies that the
example release manifest is rejected, and prints a proposed tag. Failures stop the
job. It does not create tags, upload release assets, publish or grant approval.
The example rejection tests one missing-evidence case; it is not a substitute for
checking the actual release manifest and verified human approval on the exact commit.

Each skill has its own package and smoke check. The ordinary CI workflow runs on
push and pull requests and uploads separate candidate archives and checksums. Neither workflow can prove an independent
review, an unrun host test, or an approval. A local rehearsal is not a GitHub Actions
run. Follow [skill versioning](skill-versioning.md) and the release checklist before
any separately approved publication.

## Tiếng Việt

Workflow thủ công `Skill release dry run` chỉ kiểm tra ứng viên. Chọn `taskrudder` hoặc `ads-audit`,
nhập semantic version không có tiền tố `v`, và chạy trên ref ứng viên. Workflow cài
dependency phát triển, kiểm tra catalog và skill, chạy test và lint, đóng gói và
smoke test archive tạm, xác minh manifest mẫu thiếu bằng chứng bị từ chối, rồi in
tag dự kiến. Lỗi dừng job. Workflow không tạo tag, tải artifact phát hành, công bố
hay cấp phê duyệt. Ca từ chối manifest mẫu chỉ kiểm tra một trường hợp thiếu bằng
chứng; vẫn phải kiểm tra manifest phát hành thực tế và phê duyệt của người trên
đúng commit.

Mỗi skill có gói và smoke check riêng. CI thông thường chạy khi push và PR, lưu
archive và checksum riêng cho từng skill. Hai workflow không chứng
minh review độc lập, test host chưa chạy hoặc phê duyệt. Diễn tập local không phải
lượt chạy GitHub Actions. Xem [phiên bản skill](skill-versioning.md) và checklist
phát hành trước khi công bố sau phê duyệt riêng.
