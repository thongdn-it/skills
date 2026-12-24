# Frontend Skills

[English](README.md) · Tiếng Việt · [Ví dụ mẫu](EXAMPLES.vi.md) · [SKILL.md](SKILL.md)

Skill điều phối giúp trợ lý AI chọn đúng bộ skill cho dự án web hoặc mobile (React, Next.js, Vue, Angular, Svelte, React Native, Expo) rồi tải trực tiếp từ các repo gốc về máy khi bạn duyệt.

## Bắt đầu nhanh (2 bước)

### 1. Cài phần điều phối

Chạy lệnh này trong thư mục dự án (cần có sẵn [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Chọn `frontend` trong danh sách hiện ra và chọn ứng dụng AI bạn đang dùng.

### 2. Nhắn trợ lý AI cài bộ skill

Mở công cụ AI rồi nhắn một câu:

```text
Cài bộ skill frontend cho dự án này giúp mình.
```

AI sẽ hỏi bạn dùng framework nào và có cần thêm nhóm tùy chọn không (mặc định là React + Next.js), cho bạn xem trước danh sách nguồn gốc rồi mới tải về khi bạn đồng ý.

Xem thêm nhiều câu mẫu theo từng framework tại [EXAMPLES.vi.md](EXAMPLES.vi.md).

## Điểm cần biết trước khi dùng

- **Quy trình 2 bước:** Lệnh đầu tiên mới cài phần hướng dẫn `frontend`; bước thứ hai mới tải các skill thực tế từ repo gốc.
- **Nhóm audit, ASO & animation tùy chọn:** Chọn thêm kiểm tra chất lượng web (`--web-audit`), AI SEO + Schema (`--ai-seo`), ASO (`--aso`), Motion (`--motion` cho React/Next.js), hoặc GSAP (`--gsap`, `--gsap-timeline`, `--gsap-scroll`, `--gsap-perf`) khi cần.
- **Liệt kê & định tuyến audit:** Cài [`td-skills`](https://github.com/thongdn-it/skills/blob/master/skills/td-skills/README.vi.md) để xem danh mục, kiểm tra trạng thái cài đặt thực tế và định tuyến yêu cầu audit.
- **An toàn, không tự ý ghi đè:** Bộ cài không ghi đè skill đang có sẵn và luôn cho bạn xem trước kế hoạch trước khi tải.
- **Yêu cầu môi trường:** Máy cần Python 3.11+, Node.js có `npx` và kết nối mạng khi tải bộ skill.

<details>
<summary>Cài đặt nâng cao, dùng chung nhiều dự án & tài liệu chi tiết</summary>

### Cài riêng hoặc cài dùng chung

Cài thẳng `frontend`, hoặc thêm `--global` để dùng cho mọi dự án trên máy:

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
npx skills add thongdn-it/skills --skill frontend -a codex --global
```

Cố định phiên bản 0.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.2.0 --skill frontend -a codex
```

### Chia sẻ bộ skill giữa nhiều dự án

Mặc định bộ skill sẽ được cài vào ngay trong dự án hiện tại. Nếu muốn cài một lần để dùng chung, bạn có thể nhắn AI cài chế độ **global kèm liên kết dự án** (lưu tại `~/.agents/skills` và tạo link vào `.agents/skills` của dự án).

Xem thêm [hướng dẫn cài đặt Frontend đầy đủ](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md) và [pack React + Next.js trên Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B).

</details>
