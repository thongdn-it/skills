# Prompt mẫu khởi đầu nhanh

[English](EXAMPLES.md) · Tiếng Việt · [Về trang chủ](README.vi.md)

Nếu chưa cài, bạn chạy lệnh này trong thư mục dự án trước nhé:

```sh
npx skills add thongdn-it/skills
```

Khi nhắn cho AI, bạn có thể gõ `$tên-skill` (trên Codex), `/tên-skill` (trên Claude Code, Antigravity), hoặc cứ nhắc thẳng tên skill trong câu hỏi như các mẫu bên dưới.

---

## TaskRudder — Lập kế hoạch & báo cáo tiến độ

**Tóm tắt nhanh tình hình sprint**
```text
Dùng taskrudder viết giúp mình bản báo cáo sprint ngắn gọn từ ghi chú bên dưới, nêu rõ việc nào đang bị kẹt và bước tiếp theo cần làm:
[dán ghi chú hoặc danh sách task vào đây]
```

**Chia nhỏ công việc từ một ý tưởng**
```text
Dùng taskrudder chia nhỏ tính năng này thành các task rõ ràng kèm điều kiện nghiệm thu. Chỉ tạo bản nháp để mình duyệt trước, chưa ghi lên Jira:
[mô tả tính năng]
```

[Xem đầy đủ ví dụ của TaskRudder](skills/taskrudder/EXAMPLES.vi.md)

---

## Ads Audit — Kiểm tra quảng cáo & chính sách

**Quét nhanh toàn dự án (chỉ đọc)**
```text
Dùng ads-audit chạy quick-audit cho dự án này. Chỉ đọc mã, liệt kê rõ file và dòng liên quan, ghi chú những điểm chưa kiểm chứng được và không tự sửa code.
```

**Kiểm tra trước khi phát hành (Pre-release)**
```text
Dùng ads-audit chạy chế độ pre-release cho bản [Android / iOS / Web], phát hành tại [Việt Nam / Mỹ / EU]. Kiểm tra giúp mình phần hỏi quyền (consent), xử lý khi không có quảng cáo và phương án tắt nhanh khi có sự cố.
```

[Xem đầy đủ ví dụ của Ads Audit](skills/ads-audit/EXAMPLES.vi.md)

---

## Frontend — Cài bộ skill cho web & mobile

**Cài bộ mặc định (React + Next.js)**
```text
Dùng frontend cài bộ skill mặc định cho React và Next.js vào dự án này. Cho mình xem danh sách trước khi tải về nhé.
```

**Chọn framework khác hoặc app mobile**
```text
Dùng frontend cài bộ skill cho [Vue / Angular / Svelte / Expo]. Lấy thêm nhóm [Cloudflare / Figma / CI] nếu có và cho mình duyệt kế hoạch trước khi tải.
```

[Xem đầy đủ ví dụ của Frontend](skills/frontend/EXAMPLES.vi.md)
