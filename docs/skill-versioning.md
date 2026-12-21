# Independent skill versions / Phiên bản skill độc lập

## English

Each released skill owns `skills/<name>/version.json` with a semantic `version`
string and a `CHANGELOG.md` in its directory. Update only the intended skill's
version and changelog for its release. If the skill also ships a Python package or
other versioned artifacts, update and verify those versions together. TaskRudder's
initial version is 0.1.0 and the historical tag `v0.1.0` remains unchanged.

Use `python tools/plan_skill_release.py taskrudder 0.2.0` to inspect a proposed
`taskrudder-v0.2.0` tag. The command is read-only: it does not update a version,
compare versions, check tag availability or release gates, create a tag, or approve
or publish anything. It validates the name, semantic versions and required files.
Repeat with a different skill name to plan that skill separately.

Before a real release, verify the candidate commit, all applicable tests and
installation, changelog, independent version, tag availability and the required
human approval and release evidence. Follow the release checklist; this planner is
not a substitute for the release gate. Never move the historical tag.

## Tiếng Việt

Mỗi skill đã phát hành có `skills/<name>/version.json` chứa chuỗi `version` theo
semantic versioning và `CHANGELOG.md` riêng. Chỉ cập nhật phiên bản và changelog
của skill cần phát hành. Nếu skill còn có gói Python hoặc artifact khác có phiên
bản, cập nhật và kiểm tra các phiên bản đó cùng nhau. Phiên bản đầu của TaskRudder
là 0.1.0; giữ nguyên tag lịch sử `v0.1.0`.

Chạy `python tools/plan_skill_release.py taskrudder 0.2.0` để xem tag dự kiến
`taskrudder-v0.2.0`. Lệnh chỉ đọc: không cập nhật hay so sánh phiên bản, kiểm tra
tag trùng hoặc điều kiện phát hành, tạo tag, phê duyệt hay công bố. Lệnh kiểm tra
tên, semantic version và các file bắt buộc. Thay tên để lập kế hoạch skill khác.

Trước phát hành thật, kiểm tra commit, test, cài đặt, changelog, phiên bản riêng,
tính khả dụng của tag, phê duyệt của người có thẩm quyền và bằng chứng theo checklist.
Công cụ này không thay thế cổng phát hành; không di chuyển tag lịch sử.
