## Rà soát tích hợp quảng cáo cho web và mobile

**Ads Audit** trong [TD Skills](/post/gioi-thieu-thong-dang-skills-bo-agent-skill-ai) giúp agent rà soát SDK quảng cáo, luồng xin đồng ý, vị trí hiển thị, UX và bằng chứng doanh thu. Skill mặc định chỉ đọc mã nguồn và ghi lại các điểm cần xác minh.

## Tám chế độ làm việc

| Chế độ | Mục đích |
| --- | --- |
| `quick-audit` | Quét nhanh tín hiệu và ghi điểm thiếu bằng chứng. |
| `full-audit` | Rà soát tổng thể tích hợp quảng cáo. |
| `pre-release` | Lập danh sách kiểm tra trước phát hành. |
| `ux-review` | Xem bố cục, mật độ và nguy cơ bấm nhầm. |
| `placement-plan` | Lập phương án vị trí hiển thị. |
| `revenue-review` | Rà soát dữ liệu doanh thu được cung cấp. |
| `re-audit` | Kiểm tra lại các phát hiện sau sửa đổi. |
| `policy-update` | Đối chiếu nguồn chính sách chính thức liên quan. |

## Cài và thử với Codex

Cần Node.js có npx. Chạy trong thư mục dự án.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0 --skill ads-audit -a codex
```

Sau đó gửi yêu cầu mẫu.

```text
$ads-audit Chạy quick-audit cho dự án này. Chỉ đọc mã, nêu tệp và dòng liên quan,
liệt kê những điểm chưa xác minh và không sửa code.
```

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` theo ứng dụng. Bộ quét Python tùy chọn cần Python 3.11+.

## Đọc kết quả đúng phạm vi

Bản 1.1.0 bổ sung tham chiếu chính sách, kiểm tra vòng đời consent, bố cục thích ứng và phân tích LTV cho nhóm dữ liệu quan sát đầy đủ. Tín hiệu trong mã cần được đối chiếu với kiểm thử thực tế, gồm luồng consent và trường hợp không có quảng cáo. Quét tĩnh chưa đủ để kết luận tuân thủ hoặc xác nhận doanh thu.

Nếu muốn sửa mã, hãy duyệt mã phát hiện, đường dẫn và nhánh Git trước. Sau khi sửa, kiểm thử và rà soát lại phạm vi đã duyệt.

Xem [README Ads Audit](https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0/skills/ads-audit) và [TaskRudder](/post/taskrudder-ai-agent-jira-confluence) để tổ chức các phát hiện thành đầu việc.
