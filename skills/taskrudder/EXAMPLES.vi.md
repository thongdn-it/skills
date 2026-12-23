# TaskRudder — Thư viện Prompt mẫu

[English](EXAMPLES.md) · Tiếng Việt · [Về hướng dẫn](README.vi.md)

Copy bất kỳ prompt nào bên dưới vào Codex (`$taskrudder`), Claude Code / Antigravity (`/taskrudder`), hoặc Gemini CLI. Sửa phần trong ngoặc `[...]` theo dự án của bạn.

---

## 1. Lập kế hoạch Sprint & Backlog

**Chia nhỏ tính năng thành Epic và Task**
```text
$taskrudder Chia nhỏ tính năng dưới đây thành 1 Epic và các Task cụ thể kèm điều kiện nghiệm thu rõ ràng. Chỉ trình bày bản nháp để mình duyệt trước, chưa ghi lên Jira:
[mô tả tính năng và các ràng buộc]
```

**Sắp xếp lại backlog lộn xộn**
```text
$taskrudder Rà soát danh sách việc dưới đây, phân nhóm ưu tiên (P0/P1/P2), chỉ ra các task đang phụ thuộc lẫn nhau và gợi ý những việc nên đưa vào sprint tới:
[dán danh sách mã ticket hoặc ghi chú]
```

---

## 2. Báo cáo tiến độ

**Viết báo cáo sprint hoặc báo cáo tuần**
```text
$taskrudder Soạn giúp mình báo cáo tiến độ sprint ngắn gọn từ dữ liệu bên dưới. Tách rõ việc đã xong có bằng chứng và việc đang phỏng đoán, nêu các điểm kẹt và bước tiếp theo:
[dán dữ liệu Jira, danh sách PR hoặc ghi chú thô]
```

---

## 3. Bàn giao giữa người và AI

**Soạn phiếu bàn giao để người khác hoặc AI khác kiểm tra tiếp**
```text
$taskrudder Tạo bản bàn giao cho ticket [DEV-123]. Ghi rõ nhánh/commit hiện tại, những gì đã test, giới hạn còn tồn tại và những điểm người review cần kiểm tra trước khi nghiệm thu.
```

---

## 4. Kiểm tra chất lượng & điều kiện nghiệm thu

**Rà soát trước khi chốt Done**
```text
$taskrudder Kiểm tra xem ticket [DEV-123] đã đủ điều kiện nghiệm thu chưa dựa trên PR và kết quả test bên dưới. Liệt kê rõ phần nào chưa kiểm chứng được và không tự chuyển trạng thái Done:
[dán thông tin PR / log test]
```

---

## 5. Soạn tài liệu Confluence

**Viết nháp trang tổng kết hoặc tài liệu dự án**
```text
$taskrudder Soạn giúp mình bản nháp trang Confluence tóm tắt [nội dung phát hành / quyết định kỹ thuật] cho [đối tượng đọc]. Trình bày ngắn gọn, dễ đọc và chờ mình duyệt rồi mới đăng.
```

---

## 6. Dùng offline (không cần kết nối Jira)

**Tổng hợp từ ghi chú cá nhân**
```text
$taskrudder Hiện tại mình không kết nối Jira. Bạn đọc ghi chú bên dưới rồi chia thành danh sách task rõ ràng kèm người phụ trách, việc bị kẹt và một bản tóm tắt Markdown để mình gửi team:
[dán ghi chú vào đây]
```

---

## Mẹo dùng hiệu quả

- Nói rõ ngay từ đầu là bạn muốn **chỉ tạo bản nháp** hay **cho phép ghi trực tiếp lên Jira/Confluence** (và ghi rõ phạm vi được phép sửa).
- Dán kèm log test hoặc mã ticket thật để AI không phải đoán.
