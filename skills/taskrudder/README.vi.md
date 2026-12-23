# TaskRudder

[English](README.md) · Tiếng Việt · [Ví dụ mẫu](EXAMPLES.vi.md) · [SKILL.md](SKILL.md)

Skill giúp trợ lý AI lập kế hoạch sprint, theo dõi tiến độ, điều phối bàn giao giữa người và AI, kiểm tra chất lượng và soạn báo cáo Jira hoặc Confluence — luôn bám sát bằng chứng thực tế và không tự ý thay đổi khi chưa được duyệt.

## Bắt đầu nhanh (2 bước)

### 1. Cài đặt

Chạy lệnh này trong thư mục dự án (cần có sẵn [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Chọn `taskrudder` trong danh sách hiện ra và chọn ứng dụng AI bạn đang dùng.

### 2. Nhắn trợ lý AI hỗ trợ

Mở công cụ AI rồi dán câu mẫu bên dưới:

```text
$taskrudder Tóm tắt giúp mình báo cáo sprint từ dữ liệu này, nêu rõ việc nào đang bị kẹt và bước tiếp theo. Chỉ tạo bản nháp trước.
```

Xem thêm nhiều prompt mẫu theo từng tình huống tại [EXAMPLES.vi.md](EXAMPLES.vi.md).

## Điểm cần biết trước khi dùng

- **Ưu tiên bản nháp:** Nếu chưa kết nối Jira hoặc Confluence (hoặc chưa có quyền ghi), skill vẫn soạn sẵn nội dung để bạn duyệt trước.
- **Không tự ý chốt Done:** AI không tự chuyển trạng thái `Done`, không tự merge, deploy hay đổi sprint nếu chưa có người nghiệm thu.
- **Dùng được cả khi offline:** Bạn có thể dán ghi chú thô, danh sách task hoặc file JSON để AI tổng hợp.

<details>
<summary>Cài đặt nâng cao & công cụ Python offline (tùy chọn)</summary>

### Cài riêng hoặc cài dùng chung

Cài thẳng `taskrudder`, hoặc thêm `--global` để dùng cho mọi dự án trên máy:

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill taskrudder -a codex --global
```

Cố định phiên bản 0.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex
```

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` tùy ứng dụng bạn dùng. Tải lại ứng dụng nếu chưa thấy skill.

### Công cụ Python offline (tùy chọn)

Nếu muốn chạy kiểm tra schema JSON hoặc xuất báo cáo Markdown/CSV/HTML trên máy (cần Python 3.11+):

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_skill.py .
python scripts/taskrudder.py validate assets/example.json
```

Xem thêm [hướng dẫn nhanh](references/quickstart.md), [chi tiết cài đặt](references/installation.md) và [tài liệu cài đặt & xử lý lỗi](https://github.com/thongdn-it/skills/blob/master/docs/install-and-troubleshoot.md).

</details>
