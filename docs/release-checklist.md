# Release checklist / Kiểm tra phát hành

## English

Build the local candidate with `python tools/package_skill.py --output dist/taskrudder.zip`.
The archive includes the license and all skill references. Run pytest, Ruff, skill
discovery and the synthetic pilot. Verify the archive in a clean environment.
Run `python tools/smoke_package.py dist/taskrudder.zip` to test the unpacked archive
in a temporary directory using the current Python environment.

Before publishing, resolve the [naming review](naming-review.md), obtain explicit
owner approval of the namespace and copyright, complete the authorized Jira and
Confluence sandbox pilot, and record host results in the [matrix](host-matrix.md).
Review all P0 evidence and security findings. The current candidate has no public
release approval. GitHub Actions and clean installation from a published ref still
require evidence.

After approval, follow Git Flow, tag the approved release and publish the approved
ref. Verify installation from that ref with `npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder`
and record the host version and result. Directory listing and ranking depend on the
skills.sh service. Keep release notes and the archive hash with the approval.

Copy `release/manifest.example.json` to a private `release/*.local.json` file.
Record evidence for the exact candidate and run
`python tools/check_release.py release/candidate.local.json`. After an approved
publication, run the same command with `--phase postpublish` and record the clean
installation evidence. The checker validates recorded references. A human must
verify their authenticity and scope.

## Tiếng Việt

Tạo bản thử local bằng `python tools/package_skill.py --output dist/taskrudder.zip`.
ZIP gồm license và reference của skill. Chạy pytest, Ruff, discovery và pilot giả lập.
Kiểm tra archive trong môi trường sạch.
Chạy `python tools/smoke_package.py dist/taskrudder.zip` để thử bản giải nén trong
thư mục tạm với môi trường Python hiện tại.

Trước khi phát hành, giải quyết [rà soát tên](naming-review.md), xin chủ sở hữu duyệt
namespace và bản quyền, hoàn thành pilot Jira và Confluence trong sandbox được phép,
ghi kết quả host trong [bảng](host-matrix.md). Review bằng chứng P0 và bảo mật.
Bản hiện tại chưa được duyệt public. GitHub Actions và cài từ ref đã phát hành
vẫn cần bằng chứng.

Sau khi duyệt, theo Git Flow, gắn tag và phát hành ref đã duyệt. Kiểm tra cài từ ref
bằng `npx skills add thongdn-it/taskrudder@v0.1.0 --skill taskrudder` rồi ghi phiên bản host và kết quả.
Việc liệt kê và xếp hạng phụ thuộc dịch vụ skills.sh. Lưu release notes và hash ZIP
cùng bằng chứng duyệt.

Sao chép `release/manifest.example.json` vào file riêng `release/*.local.json`.
Ghi bằng chứng cho đúng commit rồi chạy
`python tools/check_release.py release/candidate.local.json`. Sau khi phát hành
được duyệt, chạy với `--phase postpublish` và ghi bằng chứng cài sạch.
Lệnh kiểm tra tham chiếu đã ghi. Người phụ trách phải xác minh tính xác thực và phạm vi.
