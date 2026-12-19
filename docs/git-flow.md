# Git Flow / Quy trình Git Flow

## English

The repository uses `master` for releases and `develop` for integration. Start
work from `develop` on `feature/DEV-123-short-name`. Open a pull request into
`develop` when the change is ready for review. Keep the ticket and test evidence
in the pull request.

Prepare a release from `develop` on `release/X.Y.Z`. After approval, merge the
release into `master`, tag the approved commit `vX.Y.Z`, and merge the release
fixes back into `develop`. Start urgent fixes from `master` on
`hotfix/X.Y.Z`. After approval, merge the fix into both branches and tag the
released commit. Use `support/` for maintained older releases when needed.

The initial integration combined dependent tickets in
`feature/DEV-467-public-release-preparation`. Review the full scope and CI before
integrating a feature or release.

The local Git configuration uses the standard Git Flow branch and prefix keys.
Native Git commands work without the optional Git Flow extension. Release and
hotfix merges require explicit approval. Record owner decisions and any release
exceptions alongside the evidence.

For another checkout, set the local configuration after cloning.

```sh
git config init.defaultBranch master
git config gitflow.branch.master master
git config gitflow.branch.develop develop
git config gitflow.prefix.feature feature/
git config gitflow.prefix.release release/
git config gitflow.prefix.hotfix hotfix/
git config gitflow.prefix.support support/
git config gitflow.prefix.versiontag v
```

## Tiếng Việt

Repo dùng `master` cho bản phát hành và `develop` để tích hợp. Bắt đầu từ
`develop` trên nhánh `feature/DEV-123-short-name`. Mở pull request vào
`develop` khi sẵn sàng review. Ghi ticket và bằng chứng test trong pull request.

Chuẩn bị bản phát hành từ `develop` trên `release/X.Y.Z`. Sau khi được duyệt,
merge vào `master`, gắn tag `vX.Y.Z` cho commit đã duyệt và merge các sửa đổi
về `develop`. Bắt đầu bản sửa khẩn từ `master` trên `hotfix/X.Y.Z`. Sau khi
được duyệt, merge bản sửa vào hai nhánh và gắn tag cho commit phát hành.
Dùng `support/` khi cần bảo trì bản cũ.

Lượt tích hợp đầu tiên gom các ticket phụ thuộc trong
`feature/DEV-467-public-release-preparation`. Review toàn bộ phạm vi và CI trước
khi tích hợp tính năng hoặc bản phát hành.

Cấu hình local dùng các khóa nhánh và tiền tố chuẩn của Git Flow. Có thể dùng
lệnh Git thông thường. Merge bản phát hành và bản sửa khẩn cần duyệt rõ ràng.
Ghi quyết định của chủ sở hữu và các ngoại lệ phát hành cùng bằng chứng.

Với checkout khác, đặt cấu hình local theo các lệnh ở trên sau khi clone.
