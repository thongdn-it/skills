# Thong Dang Skills

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="resources/brand/project-icon-dark.png">
  <img src="resources/brand/project-icon.png" alt="Skills project icon" width="96" height="96">
</picture>

[English](README.md) · Tiếng Việt · [Ví dụ mẫu](EXAMPLES.vi.md) · [GitHub Sponsors](https://github.com/sponsors/thongdn-it) · [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it)

Bộ skill gọn nhẹ dành cho các trợ lý AI lập trình (Codex, Claude Code, Gemini CLI, Antigravity). Cài một lần là bạn có thể nhờ AI lên kế hoạch công việc, rà soát quảng cáo trước khi phát hành, hoặc cài nhanh bộ chuẩn frontend cho dự án.

## Bắt đầu nhanh (3 bước)

### 1. Cài đặt

Máy chỉ cần có sẵn [Node.js](https://nodejs.org/), sau đó mở terminal tại thư mục dự án và chạy đúng một lệnh:

```sh
npx skills add thongdn-it/skills
```

Terminal sẽ hiện danh sách để bạn tick chọn skill muốn dùng và ứng dụng AI bạn đang mở.

### 2. Mở trợ lý AI

Mở ứng dụng AI trong thư mục dự án. Nếu đang mở sẵn thì tải lại hoặc mở cuộc trò chuyện mới để ứng dụng nhận skill.

### 3. Dán một câu lệnh mẫu

Thử ngay một trong các câu sau:

```text
Dùng taskrudder tóm tắt tiến độ sprint từ dữ liệu mình gửi bên dưới và liệt kê các việc đang bị kẹt.
```

```text
Dùng ads-audit chạy quick-audit cho dự án này. Chỉ đọc mã, ghi rõ file và dòng liên quan, không tự sửa code.
```

```text
Cài bộ skill frontend cho dự án này giúp mình.
```

Xem thêm nhiều câu mẫu dễ copy tại [EXAMPLES.vi.md](EXAMPLES.vi.md).

## Trong bộ này có gì?

| Skill | Giúp bạn làm gì? | Tài liệu & Ví dụ |
| --- | --- | --- |
| **TaskRudder** | Lập kế hoạch sprint, theo dõi tiến độ, phối hợp bàn giao giữa người và AI, soạn báo cáo Jira/Confluence. | [Hướng dẫn](skills/taskrudder/README.vi.md) · [Ví dụ](skills/taskrudder/EXAMPLES.vi.md) · [SKILL.md](skills/taskrudder/SKILL.md) |
| **Ads Audit** | Rà soát SDK quảng cáo, hỏi xin quyền người dùng (consent), vị trí đặt quảng cáo và rủi ro chính sách trước khi release. Mặc định chỉ đọc. | [Hướng dẫn](skills/ads-audit/README.vi.md) · [Ví dụ](skills/ads-audit/EXAMPLES.vi.md) · [SKILL.md](skills/ads-audit/SKILL.md) |
| **Frontend** | Chọn framework web/mobile (React, Next.js, Vue, React Native, Expo...) để tải đúng bộ skill chuẩn từ repo gốc về dự án. | [Hướng dẫn](skills/frontend/README.vi.md) · [Ví dụ](skills/frontend/EXAMPLES.vi.md) · [SKILL.md](skills/frontend/SKILL.md) |

Lưu ý nhỏ cho **Frontend**: lệnh cài ban đầu mới chỉ đưa phần hướng dẫn vào máy. Sau đó bạn nhắn cho AI *"Cài bộ skill frontend cho dự án này"*, AI sẽ hỏi bạn dùng framework nào, cho xem trước danh sách rồi mới tải về. Bạn cũng có thể xem [pack React + Next.js trên Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B).

<details>
<summary>Cài đặt nâng cao (cài lẻ từng skill, cài dùng chung, cố định phiên bản, xử lý lỗi)</summary>

Cài riêng từng skill cho một ứng dụng cụ thể (`codex`, `claude-code`, `gemini-cli` hoặc `antigravity`):

```sh
npx skills add thongdn-it/skills --skill taskrudder -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill frontend -a codex
```

Cài cả 3 cùng lúc và thêm `--global` nếu muốn dùng chung cho mọi dự án trên máy:

```sh
npx skills add thongdn-it/skills --skill taskrudder ads-audit frontend -a codex --global
```

Cố định phiên bản phát hành:

- TaskRudder 0.2.0: `https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0`
- Ads Audit 1.0.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0`
- Ads Audit 1.1.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0`
- Frontend 0.2.0: `https://github.com/thongdn-it/skills/tree/frontend-v0.2.0`

Xem thêm hướng dẫn theo từng ứng dụng và cách xử lý lỗi tại [install-and-troubleshoot.md](docs/install-and-troubleshoot.md), [host-matrix.md](docs/host-matrix.md) và [hướng dẫn Frontend](docs/frontend/README.md).

</details>

<details>
<summary>Cấu trúc thư mục & Kiểm tra cho người đóng góp (Developer)</summary>

```text
skills/       Các skill có thể cài đặt, script, tài liệu tham khảo và ví dụ
docs/         Tài liệu cài đặt, phát triển và phát hành
resources/    Bộ nhận diện thương hiệu, bản nháp chính sách và nguyên mẫu
release/      Ghi chú và mẫu phát hành
templates/    Mẫu tạo skill mới
tools/        Công cụ kiểm tra catalog và đóng gói
tests/        Kiểm thử tự động và dữ liệu giả lập
```

Các kiểm tra yêu cầu Python 3.11 trở lên (chạy ở thư mục gốc):

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python tools/validate_skills.py
python tools/validate_policy_rules.py
python tools/check_public_files.py
python -m pytest
ruff check .
```

Xem [hướng dẫn kiểm tra](docs/how-to-verify.md), [hướng dẫn đóng góp](CONTRIBUTING.md), [chính sách bảo mật](SECURITY.md) và [tài nguyên thương hiệu](resources/brand/README.md).

</details>

## Ủng hộ & Giấy phép

Phát hành theo giấy phép [MIT](LICENSE).

Nếu bộ skill này giúp ích cho công việc của bạn, bạn có thể ủng hộ tác giả qua [GitHub Sponsors](https://github.com/sponsors/thongdn-it) hoặc [Buy Me a Coffee](https://buymeacoffee.com/thongdn.it). Xem thêm các dự án mã nguồn mở khác trên [GitHub](https://github.com/thongdn-it), gồm [Isolate Flutter](https://github.com/thongdn-it/isolate_flutter).
