# Publishing / Phát hành

## English

The proposed first version is `v0.1.0`, matching the Python package version.
The source is `thongdn-it/taskrudder` and the skill name is `taskrudder`.
Review the [naming and rights](naming-review.md), [acceptance evidence](acceptance-matrix.md)
and [release checklist](release-checklist.md) before approval.

### Prepare and review

1. Confirm the namespace, copyright holder and rights. Review the related brand and registered domain. Record the owner's decision.
2. Review all P0 tickets and the authorized Jira and Confluence sandbox evidence.
   Check the host matrix and security findings.
3. Approve the exact commit and the public push. The GitHub repository is already
   public. Pushing any branch makes its history public.
4. Inspect the commit author addresses. If an address should remain private,
   decide how to prepare the history before any push.

### Git Flow

Confirm the remote points to the approved repository before the first push. Once the public push is approved, publish
the bootstrap branches and the reviewed feature branch. This also starts CI.

```sh
git push -u origin master develop feature/DEV-467-public-release-preparation
```

Open a draft pull request from the feature branch to `develop`. Review the full
change and the Actions results. The `master` and `develop` branches start at the
bootstrap commit, so the first pull request contains the full project.

After human approval, merge the feature into `develop`. Create
`release/0.1.0` from the updated `develop` and open a pull request into
`master`. Review the release commit and CI before approving the merge.
Merge release fixes back into `develop` as needed.

After approval of the release, tag the approved commit on `master` as `v0.1.0`.
Build the ZIP from that commit, record its SHA-256, and create the GitHub Release
using [the draft notes](../release/v0.1.0-notes.md). Attach the ZIP and checksum.
Check the exact released ref and record the installation result.

### Install and verify

In a clean project, install the published tag and check the skill in Codex.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

The skills CLI reports installations through its telemetry when enabled.
The [skills.sh FAQ](https://www.skills.sh/docs/faq) describes how the leaderboard
updates. Check the listing after publication. Listing and ranking depend on the
service and actual installs.

## Tiếng Việt

Phiên bản đầu tiên được đề xuất là `v0.1.0`, khớp phiên bản package Python.
Nguồn là `thongdn-it/taskrudder` và tên skill là `taskrudder`.
Trước khi duyệt, xem [tên và quyền](naming-review.md), [bằng chứng nghiệm thu](acceptance-matrix.md)
và [checklist phát hành](release-checklist.md).

### Chuẩn bị và review

1. Xác nhận namespace, chủ thể bản quyền và quyền sử dụng nội dung. Xem lại tên tương tự và tên miền đã đăng ký. Ghi quyết định của chủ sở hữu.
2. Review ticket P0 và bằng chứng sandbox Jira, Confluence được phép.
   Xem bảng host và kết quả bảo mật.
3. Duyệt commit cụ thể và việc đẩy lên public. Repo GitHub hiện đã public.
   Đẩy nhánh sẽ công khai lịch sử của nhánh đó.
4. Kiểm tra email tác giả commit. Nếu cần giữ riêng tư, quyết định cách chuẩn bị
   lịch sử trước khi đẩy.

### Git Flow

Kiểm tra remote trỏ đúng repo đã duyệt trước lần đẩy đầu tiên. Sau khi được duyệt đẩy public, gửi các nhánh khởi tạo
và nhánh tính năng đã review lên GitHub để chạy CI.

```sh
git push -u origin master develop feature/DEV-467-public-release-preparation
```

Mở PR nháp từ nhánh tính năng vào `develop`. Review toàn bộ thay đổi và kết quả
Actions. `master` và `develop` bắt đầu từ commit khởi tạo, nên PR đầu tiên chứa
toàn bộ project.

Sau khi con người duyệt, merge tính năng vào `develop`. Tạo `release/0.1.0` từ
`develop` đã cập nhật và mở PR vào `master`. Review commit phát hành và CI trước
khi duyệt merge. Đưa các bản sửa phát hành về `develop` khi cần.

Sau khi duyệt phát hành, gắn tag `v0.1.0` vào commit đã duyệt trên `master`.
Tạo ZIP từ commit đó, ghi SHA-256 và tạo GitHub Release bằng
[bản nháp ghi chú](../release/v0.1.0-notes.md). Đính kèm ZIP và checksum.
Kiểm tra ref đã phát hành và ghi kết quả cài.

### Cài và xác minh

Trong project sạch, cài tag đã phát hành rồi kiểm tra skill trong Codex.

```sh
npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder -a codex
```

Skills CLI gửi dữ liệu lượt cài qua telemetry khi được bật.
[FAQ skills.sh](https://www.skills.sh/docs/faq) giải thích cách cập nhật bảng xếp
hạng. Kiểm tra trang liệt kê sau khi phát hành. Việc liệt kê và xếp hạng phụ thuộc
dịch vụ và lượt cài thực tế.
