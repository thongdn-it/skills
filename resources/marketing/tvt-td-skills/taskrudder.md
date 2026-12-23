## Từ ghi chú sprint đến báo cáo có bằng chứng

**TaskRudder** trong [TD Skills](/post/gioi-thieu-thong-dang-skills-bo-agent-skill-ai) hỗ trợ trợ lý AI lập kế hoạch, theo dõi tiến độ và bàn giao giữa người với AI. Bạn cũng có thể dùng skill để soạn bản nháp cập nhật Jira hoặc Confluence.

## Những việc có thể giao

- Chia ý tưởng thành đầu việc có phạm vi và tiêu chí nghiệm thu.
- Tổng hợp tiến độ, việc bị chặn và bước tiếp theo từ dữ liệu bạn cung cấp.
- Ghi kết quả kiểm tra, việc còn mở và người tiếp nhận khi bàn giao.
- Đối chiếu đầu ra với tiêu chí chất lượng và ghi rõ bằng chứng còn thiếu.

Việc đọc hoặc ghi trực tiếp Jira và Confluence phụ thuộc vào connector và quyền của ứng dụng. Hãy duyệt phạm vi trước khi ghi. Quyết định nghiệm thu và chuyển Done thuộc về người có trách nhiệm.

## Cài TaskRudder 0.2.0

Cần Node.js có npx và kết nối mạng. Chạy trong thư mục dự án.

```sh
npx skills add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex
```

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` theo ứng dụng. Nếu skill chưa hiện, hãy tải lại ứng dụng. Công cụ Python ngoại tuyến là tùy chọn và cần Python 3.11+ cùng các phụ thuộc trong hướng dẫn.

## Thử với dữ liệu mẫu

Trong Codex, gửi yêu cầu sau.

```text
$taskrudder Soạn báo cáo sprint từ 5 việc đã lên kế hoạch, 3 đã nghiệm thu,
1 bị chặn và 1 đang làm. Chỉ dùng số liệu này, nêu bước tiếp theo.
```

Kiểm tra bản nháp có giữ đúng số liệu, phân biệt trạng thái và ghi rõ thông tin còn thiếu. Bạn có thể thử mà chưa cần kết nối Jira.

## Đọc thêm

Xem [README TaskRudder](https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0/skills/taskrudder), [Ads Audit](/post/gioi-thieu-ads-audit-skill-ra-soat-quang-cao-web-mobile) và [Frontend Skills](/post/gioi-thieu-frontend-skills-cai-bo-skill-frontend-cho-ai-agent).
