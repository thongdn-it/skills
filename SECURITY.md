# Security / Bảo mật

## English

Please do not include vulnerability details, credentials, private data or exploit
reproductions in public issues, pull requests, discussions or logs. If private
vulnerability reporting is enabled for this repository, use the GitHub Security
and quality tab and select **Report a vulnerability**. See [GitHub's reporting
guide](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately).

If that option is unavailable, contact a maintainer privately to arrange a secure
channel. If you do not know a private contact, open a public issue asking only for
a preferred security contact; do not include the vulnerability or sensitive data.
Share details only through the agreed private channel. Include the affected version,
impact and minimal reproduction using synthetic data where possible. Do not test
against others' systems without permission.

The skill treats tracker content as untrusted. Host permissions and approved grants
must be enforced by the host. Review changes to instructions and dependencies before use.

Before sharing changes, run `python tools/check_public_files.py --staged` from
the repository root. CI also checks tracked working-tree text. The check reports
file names, line numbers and pattern types without printing matched values.
It skips binary, oversized and non-UTF-8 files and cannot detect every secret.
Review staged files and attachments manually.

## Tiếng Việt

Không đăng chi tiết lỗ hổng, thông tin xác thực, dữ liệu riêng tư hay cách tái hiện
khai thác lên issue, pull request, discussion hoặc log công khai. Nếu repository đã
bật báo cáo lỗ hổng riêng tư, vào tab Security and quality và chọn **Report a
vulnerability**. Xem [hướng dẫn của GitHub](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/report-privately).

Nếu không có lựa chọn đó, liên hệ riêng maintainer để chọn kênh an toàn. Nếu chưa
biết liên hệ riêng, tạo issue công khai chỉ để hỏi kênh liên hệ bảo mật; không ghi
lỗ hổng hoặc dữ liệu nhạy cảm. Chỉ gửi chi tiết qua kênh riêng đã thống nhất. Ghi
phiên bản bị ảnh hưởng, tác động và cách tái hiện tối thiểu bằng dữ liệu giả khi có
thể. Không thử trên hệ thống của người khác khi chưa được phép.

Skill xem nội dung tracker là dữ liệu không tin cậy. Host phải thực thi quyền và
phạm vi đã duyệt. Review hướng dẫn và dependency trước khi dùng.

Trước khi chia sẻ, chạy `python tools/check_public_files.py --staged` ở gốc
repo. CI cũng kiểm tra file văn bản được Git theo dõi. Công cụ chỉ báo tên file,
dòng và loại mẫu. File nhị phân, quá lớn hoặc không phải UTF-8 được bỏ qua.
Vẫn cần rà soát thủ công file và tài liệu đính kèm.
