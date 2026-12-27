# Ads Audit

[English](README.md) · Tiếng Việt · [Ví dụ mẫu](EXAMPLES.vi.md) · [SKILL.md](SKILL.md)

Skill giúp trợ lý AI rà soát phần quảng cáo trong app hoặc website của bạn trước khi phát hành: kiểm tra SDK, luồng xin quyền người dùng (consent), vị trí đặt quảng cáo, trải nghiệm người dùng, doanh thu và rủi ro chính sách. Mặc định skill chỉ đọc mã, không tự ý sửa code khi bạn chưa duyệt.

## Bắt đầu nhanh (2 bước)

### 1. Cài đặt

Chạy lệnh này trong thư mục dự án (cần có sẵn [Node.js](https://nodejs.org/)):

```sh
npx skills add thongdn-it/skills
```

Chọn `ads-audit` trong danh sách hiện ra và chọn ứng dụng AI bạn đang dùng.

### 2. Nhắn trợ lý AI kiểm tra

Mở công cụ AI trong thư mục dự án rồi dán câu này:

```text
$ads-audit Kiểm tra quảng cáo ở chế độ quick-audit cho dự án này. Chỉ đọc mã, nêu rõ file và dòng liên quan, ghi chú những điểm chưa kiểm chứng được và không sửa code.
```

Xem thêm prompt mẫu cho đủ 8 chế độ tại [EXAMPLES.vi.md](EXAMPLES.vi.md).

## Gọi nhanh các chế độ

Trong Codex, gõ `$ads-audit` để chọn skill, sau đó thêm chế độ và yêu cầu:

```text
$ads-audit full-audit Rà soát quảng cáo của dự án này.
$ads-audit placement-plan Đề xuất vị trí quảng cáo cho luồng onboarding.
$ads-audit revenue-review Phân tích bảng doanh thu tôi cung cấp.
```

Các chế độ dùng chung một skill nên không xuất hiện thành từng mục riêng trong
menu. Muốn có từng mục như Taste Skill, cần đóng gói các quy trình thành các
skill riêng, mỗi skill có `SKILL.md` và tên riêng. Hiện bản này cung cấp một
skill với tám chế độ.

## Skill này kiểm tra được những gì?

| Chế độ | Khi nào nên dùng? |
| --- | --- |
| `quick-audit` | Quét nhanh xem trong mã có SDK quảng cáo, vị trí hiển thị và phần xin consent chưa. |
| `full-audit` | Rà soát kỹ cả mã nguồn, chính sách, UX và bằng chứng doanh thu. |
| `pre-release` | Chốt trước khi phát hành (test ads, xử lý khi không có quảng cáo, phương án tắt nhanh). |
| `ux-review` | Kiểm tra quảng cáo có che nút bấm hay làm phiền thao tác người dùng không. |
| `placement-plan` | Gợi ý chỗ đặt quảng cáo hợp lý kèm biện pháp kiểm soát rủi ro. |
| `revenue-review` | Phân tích số liệu doanh thu quảng cáo bạn cung cấp. |
| `re-audit` | So sánh mã hiện tại với bản quét trước xem đã sửa hết lỗi chưa. |
| `policy-update` | Rà soát cập nhật chính sách chính thức từ mạng quảng cáo hoặc store. |

**Lưu ý nhỏ:** Quét mã tĩnh chưa đủ để khẳng định đã tuân thủ pháp luật hay quảng cáo chắc chắn hiển thị ngoài thực tế. Bạn vẫn cần test consent, trường hợp không có quảng cáo (no-fill) và giao diện trên môi trường thử nghiệm thật.

<details>
<summary>Cài đặt nâng cao, cách gọi trên từng ứng dụng & công cụ quét Python</summary>

### Cài riêng hoặc cài dùng chung

Cài thẳng `ads-audit`, hoặc thêm `--global` để dùng cho mọi dự án trên máy:

```sh
npx skills add thongdn-it/skills --skill ads-audit -a codex
npx skills add thongdn-it/skills --skill ads-audit -a codex --global
```

Cố định phiên bản 1.2.0:

```sh
npx skills add https://github.com/thongdn-it/skills/tree/ads-audit-v1.2.0 --skill ads-audit -a codex
```

Thay `codex` bằng `claude-code`, `gemini-cli` hoặc `antigravity` tùy ứng dụng bạn dùng. Dùng `--skill taskrudder ads-audit` nếu muốn cài cả hai.

### Cách gọi skill trên từng ứng dụng AI

- **Codex CLI / IDE:** Gõ `$ads-audit` hoặc chạy `/skills` để chọn (trong Codex không dùng `/ads-audit`). Nếu chưa thấy, kiểm tra vị trí cài `SKILL.md` rồi tải lại Codex.
- **Antigravity:** Gõ `/ads-audit` và chọn trong menu. Nếu vừa cài xong, hãy mở cuộc trò chuyện mới.
- **ChatGPT:** Gõ `@` để chọn skill có sẵn.
- **Claude Code:** Gõ `/ads-audit`. Nếu chưa thấy, kiểm tra `.claude/skills/ads-audit/SKILL.md` hoặc `~/.claude/skills/ads-audit/SKILL.md` rồi mở phiên mới. (Tài khoản Claude Code tách biệt với Claude trên web.)
- **Gemini CLI:** Chạy `/skills list` và `/skills reload` sau khi cài. Nhờ Gemini dùng `ads-audit` và xác nhận khi được hỏi. Nếu chưa thấy, kiểm tra `.gemini/skills/ads-audit/SKILL.md`, `~/.gemini/skills/ads-audit/SKILL.md`, `.agents/skills/` hoặc `~/.agents/skills/`.

### Dùng trên Claude hoặc Gemini bản web

Tài khoản web dùng thư viện skill riêng, cài ở máy không tự đồng bộ lên web:

- **Claude Web:** Mở **Plugins → Add → Upload plugin**, tải file ZIP thư mục skill lên và bật thực thi mã ở **Settings → Capabilities**. Xem [hướng dẫn Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).
- **Gemini Web:** Mở **Customize → Skills → Create → Upload**, chọn thư mục hoặc file ZIP có `SKILL.md` ở thư mục gốc rồi bấm **Create**. Gõ `/` trong chat mới để gọi skill. Bản web không tự quét repo trên máy bạn được nên hãy dán file hoặc kết quả quét được phép chia sẻ vào khung chat. Gemini không chạy được script cần Internet. Xem [hướng dẫn Gemini](https://support.google.com/gemini/answer/17094296).

### Quét trực tiếp bằng Python (tùy chọn)

Chạy từ thư mục skill đã cài (cần Python 3.11+):

```sh
python3 scripts/audit.py quick-audit --project /path/to/project > scan.json
python3 scripts/audit.py re-audit --project /path/to/project --previous scan.json
```

Để xuất báo cáo Markdown từ `assets/report-example.json`:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/render_report.py assets/report-example.json --format markdown
```

Nhớ che bớt đường dẫn và định danh riêng tư trước khi gửi báo cáo ra ngoài. Xem thêm [quy trình](references/workflow.md), [các chế độ](references/modes.md) và [rà soát chính sách](references/policy.md).

</details>

## Lập kế hoạch và triển khai quảng cáo

Đọc `references/routing.md` để chọn quy trình. Khi triển khai theo yêu cầu,
xác nhận chiến lược và phạm vi trước khi sửa mã hoặc thao tác dashboard.
Tham khảo `references/network-selection.md`, `references/approval-readiness.md`
và `references/templates.md` để chọn mạng, chuẩn bị xét duyệt và dùng mã mẫu.

Dự báo dùng giả định được ghi rõ. Đối chiếu báo cáo doanh thu với chỉ số trải
nghiệm và đề xuất hoàn tác khi vượt ngưỡng đã duyệt. Các mẫu cần kiểm thử với
SDK và thiết bị của dự án trước khi bật quảng cáo thật.
