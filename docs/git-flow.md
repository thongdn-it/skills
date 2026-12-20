# Git Flow / Quy trình Git Flow

## English

The current GitHub default and release branch is **`master`**, with `develop` for
integration. This is the observed state, not a claim that branch protections are
configured. If the owner later approves and completes a migration to `main`, treat
`main` as the release branch and update the default branch, protections, CI and
links as one verified migration. Until then, do not assume `main` exists or change
the default branch as part of ordinary feature work.

- Start `feature/DEV-123-short-name` from the current `develop`. Open a PR to
  `develop` with the issue, scope, candidate commit, tests and known limitations.
  A maintainer reviews and merges when authorized; an agent's own checks do not
  replace the requested independent Antigravity testing or human acceptance.
- Prepare `release/<skill>-<version>` from `develop`. Review the exact commit and
  relevant independent skill version/changelog, CI and installation evidence.
  Release merges and publication require the applicable owner approval. Merge
  the approved release into the actual release branch, then merge release fixes
  back into `develop`. Use skill-specific tags as described in
  [skill versioning](skill-versioning.md); retain historical `v0.1.0`.
- Start an urgent `hotfix/<skill>-<version>` from the actual release branch. With
  the applicable approval, review and merge the fix into both release and develop
  branches. Record tests and the eventual released commit.
- Do not force-push shared release or integration branches or silently bypass
  review or failing checks. Preserve unrelated work and resolve conflicts with
  evidence. A protected branch setting is effective only after it has actually
  been configured and verified in GitHub.

For code changes, run the checks relevant to the touched skill, at minimum the
catalog validator, applicable skill discovery check, tests and lint; release
candidates also need packaging, installation, security and platform checks as
applicable. GitHub CI must pass on the exact candidate commit before integration;
a local pass is not CI evidence. Record any unavailable check and keep the change
pending rather than inventing a result. Do not mark an issue Done without human
acceptance. Publication and production changes need separate approval.

A local, non-publishing rehearsal can use an isolated clone: create `develop`,
branch a feature, commit a synthetic change, merge it into `develop`, then create
a release branch and merge it into the simulated release and develop branches.
Verify history and check the original repository has not changed. Such a rehearsal
proves only local Git operations; it does not prove GitHub protections or CI.

## Tiếng Việt

Nhánh mặc định và phát hành thực tế trên GitHub hiện là **`master`**; `develop`
dùng để tích hợp. Đây là trạng thái quan sát, không khẳng định đã cấu hình bảo vệ
nhánh. Nếu chủ dự án sau này duyệt và hoàn tất chuyển sang `main`, dùng `main` làm
nhánh phát hành và cập nhật default branch, bảo vệ, CI và liên kết như một lần
chuyển đổi được xác minh. Trước đó không giả định `main` đã tồn tại hay tự đổi
nhánh mặc định khi làm feature.

- Tạo `feature/DEV-123-ten-ngan` từ `develop`. Mở PR vào `develop`, ghi issue,
  phạm vi, commit, test và giới hạn. Maintainer review và merge khi có quyền;
  tự kiểm tra không thay thế kiểm thử độc lập Antigravity hay nghiệm thu của người.
- Tạo `release/<skill>-<version>` từ `develop`. Review đúng commit, version và
  changelog của skill, CI và bằng chứng cài đặt. Merge phát hành và công bố cần
  phê duyệt phù hợp. Merge bản được duyệt vào nhánh phát hành thực tế, sau đó
  đưa sửa đổi release về `develop`. Dùng tag riêng theo [phiên bản skill](skill-versioning.md);
  giữ tag lịch sử `v0.1.0`.
- Tạo `hotfix/<skill>-<version>` từ nhánh phát hành thực tế; khi được duyệt, review
  và merge vào cả nhánh phát hành và `develop`. Ghi test và commit được phát hành.
- Không force-push nhánh phát hành/tích hợp dùng chung hoặc âm thầm bỏ qua review,
  kiểm tra lỗi. Giữ thay đổi không liên quan và giải quyết conflict có bằng chứng.
  Bảo vệ nhánh chỉ có hiệu lực sau khi thực sự được cấu hình và xác minh trên GitHub.

Với thay đổi code, chạy các kiểm tra phù hợp với skill, tối thiểu gồm validator
danh mục, discovery của skill liên quan, test và lint; bản ứng viên phát hành còn
cần kiểm tra đóng gói, cài đặt, bảo mật và nền tảng tương ứng. GitHub CI phải đạt
trên đúng commit trước tích hợp; test local không phải bằng chứng CI. Ghi kiểm tra
chưa chạy và giữ việc chờ xử lý. Chỉ Done khi người nghiệm thu; công bố và thay đổi
production cần duyệt riêng.

Có thể diễn tập không phát hành bằng clone cô lập: tạo `develop`, tách feature,
commit thay đổi giả, merge vào `develop`, tạo nhánh release rồi merge vào nhánh
phát hành giả và `develop`. Xác minh lịch sử và repo gốc không đổi. Diễn tập chỉ
chứng minh thao tác Git cục bộ, không chứng minh GitHub bảo vệ nhánh hay CI.
