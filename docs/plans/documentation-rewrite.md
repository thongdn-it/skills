# Kế hoạch viết lại tài liệu dự án (`README.md`, `EXAMPLES.md`, `SKILL.md`)

> Trạng thái: **Chờ duyệt** — Chỉ lập kế hoạch, chưa chỉnh sửa các file tài liệu hay mã nguồn.

## 1. Mục tiêu & Nguyên tắc thiết kế

1. **Tối ưu lượt cài đặt trọn bộ skill:** Đặt duy nhất 1 lệnh ngắn gọn làm cách cài mặc định ở cả gốc repo và từng skill:
   ```sh
   npx skills add thongdn-it/skills
   ```
   Lệnh này mở menu tương tác để người dùng chọn một hoặc tất cả skill và chọn công cụ AI đang dùng, giúp tăng tỷ lệ cài đặt và khám phá trọn bộ skill trong repo.
2. **Thân thiện với người ít rành công nghệ:**
   - Mở đầu bằng mô tả ngắn gọn "skill này giúp bạn làm gì" bằng ngôn ngữ đời thường.
   - Quickstart chỉ gồm 2–3 bước rõ ràng (Cài bằng 1 lệnh → Mở công cụ AI → Dán prompt mẫu).
   - Ẩn toàn bộ cờ dòng lệnh nâng cao (`--skill`, `-a`, `--global`, pin version tag, cài trên web Claude/Gemini, chạy script Python cục bộ) vào khối gập `<details>` hoặc dẫn sang `docs/install-and-troubleshoot.md`.
3. **Tách biệt ngôn ngữ sạch sẽ:** Tách `README.md` (Tiếng Anh mặc định) và `README.vi.md` (Tiếng Việt) ở cả gốc repo và cả 3 skills, kèm thanh chuyển ngôn ngữ ở ngay đầu trang.
4. **Prompt mẫu dễ dùng, không làm dài trang gốc:**
   - Gốc repo (`EXAMPLES.md` / `EXAMPLES.vi.md`) chỉ chứa **2–3 prompt khởi đầu ngắn gọn** cho mỗi skill và dẫn link sang thư viện prompt đầy đủ trong từng skill.
   - Thư viện prompt đầy đủ nằm ngay trong thư mục từng skill (`skills/<name>/EXAMPLES.md` / `EXAMPLES.vi.md`) để khi người dùng cài lẻ 1 skill vẫn có sẵn đầy đủ ví dụ đi kèm.
5. **Giữ `SKILL.md` gọn nhẹ cho AI agent (~45–60 dòng):** Chuẩn hóa cấu trúc giữa 3 skills, tối ưu `description` để agent dễ nhận diện và kích hoạt, bổ sung hướng dẫn phản hồi thân thiện cho người mới ở lần đầu dùng, đồng thời giữ nguyên 100% quy tắc an toàn và phân quyền hiện có.

---

## 2. Các quyết định đã chốt

| Hạng mục | Quyết định |
| --- | --- |
| Phạm vi phiên hiện tại | Chỉ lập kế hoạch lưu tại `docs/plans/documentation-rewrite.md` để duyệt trước |
| Tách ngôn ngữ | Tách `README.md` (EN) + `README.vi.md` (VI) cho **cả gốc repo và cả 3 skills** |
| Tổ chức prompt mẫu | Gốc repo (`EXAMPLES.md` / `EXAMPLES.vi.md`) ngắn gọn (2–3 prompt/skill) → link tới file `EXAMPLES.md` / `EXAMPLES.vi.md` đầy đủ bên trong từng skill |
| Mức sửa `SKILL.md` | Giữ gọn (~45–60 dòng), chuẩn hóa bố cục, tối ưu `description`, thêm gợi ý phản hồi thân thiện cho người mới, bảo toàn quy tắc an toàn |
| Cài đặt & tùy chọn nâng cao | 1 lệnh chính `npx skills add thongdn-it/skills`; gom các lệnh nâng cao vào `<details>` hoặc `docs/install-and-troubleshoot.md` |
| Tài liệu phụ & test liên quan | Đồng bộ `docs/install-and-troubleshoot.md`, `skills/taskrudder/references/quickstart.md`, `tests/test_ads_host_guidance.py`, `tests/test_install_sources.py` |

---

## 3. Bản đồ file cần tạo mới & cập nhật

### 3.1. Gốc repository

| File | Hành động | Vai trò |
| --- | --- | --- |
| `README.md` | Viết lại | Trang giới thiệu tiếng Anh ngắn gọn, cài đặt 1 lệnh, bảng 3 skills, teaser prompt mẫu, `<details>` cho phần nâng cao & dev |
| `README.vi.md` | Tạo mới | Bản tiếng Việt tương đương `README.md` |
| `EXAMPLES.md` | Tạo mới | 2–3 prompt khởi đầu cho mỗi skill (copy-paste ngay) + link tới `skills/<name>/EXAMPLES.md` |
| `EXAMPLES.vi.md` | Tạo mới | Bản tiếng Việt tương đương `EXAMPLES.md` + link tới `skills/<name>/EXAMPLES.vi.md` |

### 3.2. Skill `ads-audit`

| File | Hành động | Vai trò |
| --- | --- | --- |
| `skills/ads-audit/README.md` | Viết lại | Hướng dẫn tiếng Anh ngắn gọn: công dụng, cài đặt 1 lệnh, 2–3 prompt mẫu, bảng 8 chế độ tóm tắt, `<details>` chứa lệnh nâng cao, hướng dẫn từng host (Codex, Claude Code, Gemini CLI, Antigravity, Claude/Gemini web) và Python scanner |
| `skills/ads-audit/README.vi.md` | Tạo mới | Bản tiếng Việt tương đương `skills/ads-audit/README.md` |
| `skills/ads-audit/EXAMPLES.md` | Tạo mới | Thư viện prompt mẫu đầy đủ cho cả 8 chế độ (`quick-audit`, `full-audit`, `pre-release`, `ux-review`, `placement-plan`, `revenue-review`, `re-audit`, `policy-update`) + tình huống duyệt sửa mã |
| `skills/ads-audit/EXAMPLES.vi.md` | Tạo mới | Bản tiếng Việt tương đương |
| `skills/ads-audit/SKILL.md` | Chuẩn hóa | Giữ ~45–60 dòng, tối ưu `description`, chuẩn hóa bố cục, bổ sung dòng hướng dẫn giải thích dễ hiểu cho người mới, giữ nguyên quy tắc read-only & scoped patch |

### 3.3. Skill `taskrudder`

| File | Hành động | Vai trò |
| --- | --- | --- |
| `skills/taskrudder/README.md` | Viết lại | Hướng dẫn tiếng Anh ngắn gọn: công dụng, cài đặt 1 lệnh, 2–3 prompt khởi đầu, lưu ý kết nối Jira/Confluence, `<details>` cho lệnh nâng cao & Python offline |
| `skills/taskrudder/README.vi.md` | Tạo mới | Bản tiếng Việt tương đương |
| `skills/taskrudder/EXAMPLES.md` | Tạo mới | Thư viện prompt mẫu đầy đủ theo nhóm việc: lập kế hoạch sprint/backlog, báo cáo tiến độ, bàn giao người–AI, rà soát chất lượng/nghiệm thu, soạn trang Confluence, dùng offline không cần Jira |
| `skills/taskrudder/EXAMPLES.vi.md` | Tạo mới | Bản tiếng Việt tương đương |
| `skills/taskrudder/SKILL.md` | Chuẩn hóa | Giữ ~45–60 dòng, tối ưu `description`, chuẩn hóa bố cục, giữ nguyên quy trình 5 bước, danh sách references và quy tắc phân quyền/nghiệm thu |
| `skills/taskrudder/references/quickstart.md` | Cập nhật | Đổi mở đầu từ "copy thư mục thủ công + cài venv" sang luồng cài nhanh bằng `npx skills add thongdn-it/skills`, đẩy phần Python offline xuống mục tùy chọn |

### 3.4. Skill `frontend`

| File | Hành động | Vai trò |
| --- | --- | --- |
| `skills/frontend/README.md` | Viết lại | Hướng dẫn tiếng Anh ngắn gọn theo đúng luồng 2 bước: Bước 1 chạy `npx skills add thongdn-it/skills` chọn `frontend`, Bước 2 nhắn agent cài bộ frontend (chọn framework & nhóm tùy chọn); `<details>` cho cài global-link, yêu cầu môi trường và link sang `docs/frontend/README.md` |
| `skills/frontend/README.vi.md` | Tạo mới | Bản tiếng Việt tương đương |
| `skills/frontend/EXAMPLES.md` | Tạo mới | Thư viện prompt mẫu đầy đủ: cài mặc định React + Next.js, cài Vue/Angular/Svelte, cài React Native/Expo, chọn nhóm tùy chọn (Cloud, Ads, Analytics, Monitoring, Figma, CI), cài global dùng chung nhiều dự án |
| `skills/frontend/EXAMPLES.vi.md` | Tạo mới | Bản tiếng Việt tương đương |
| `skills/frontend/SKILL.md` | Chuẩn hóa | Giữ ~45–60 dòng, tối ưu `description`, giữ nguyên lời nhắc lần đầu `"Ask your agent to install the frontend bundle."`, quy trình 5 bước và lưu ý an toàn |

### 3.5. Tài liệu phụ & Kiểm thử tự động

| File | Hành động | Vai trò |
| --- | --- | --- |
| `docs/install-and-troubleshoot.md` | Cập nhật | Bổ sung `frontend` vào phạm vi, đưa `npx skills add thongdn-it/skills` lên đầu mục cài nhanh, giữ các lệnh pin version tag URL (`taskrudder-v0.2.0`, `ads-audit-v1.0.0`, `ads-audit-v1.1.0`, `frontend-v0.2.0`) và phần xử lý sự cố |
| `tests/test_ads_host_guidance.py` | Cập nhật | Đổi từ việc tách chuỗi `## Hướng dẫn tiếng Việt` trong 1 file sang đọc độc lập `skills/ads-audit/README.md` và `skills/ads-audit/README.vi.md` để vẫn bảo đảm đầy đủ hướng dẫn từng host ở cả 2 ngôn ngữ |
| `tests/test_install_sources.py` | Kiểm tra (giữ nguyên nếu đạt) | Đảm bảo các tag URL phát hành vẫn tồn tại đúng định dạng `https://github.com/thongdn-it/skills/tree/<tag>` và không dùng cú pháp `@<tag>` |

---

## 4. Thiết kế chi tiết nội dung từng loại tài liệu

### 4.1. Khung chuẩn cho `README.md` / `README.vi.md` ở gốc repo

Mục tiêu độ dài: **~80–110 dòng mỗi ngôn ngữ** (giảm gần một nửa so với 211 dòng hiện tại).

1. **Header gọn:** Logo (`<picture>` dark/light) + thanh điều hướng 1 dòng:
   `English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [Sponsors](...)`
2. **Mô tả 1–2 câu:** Giải thích rõ repo cung cấp bộ 3 AI Skills sẵn dùng cho quản lý dự án, kiểm tra quảng cáo và phát triển frontend.
3. **Quickstart (3 bước cho người mới):**
   - **Bước 1 — Cài đặt** (cần Node.js):
     ```sh
     npx skills add thongdn-it/skills
     ```
     Giải thích 1 câu: lệnh sẽ mở danh sách để bạn chọn skill và ứng dụng AI (Codex, Claude Code, Gemini CLI, Antigravity...).
   - **Bước 2 — Mở ứng dụng AI** trong thư mục dự án (khởi động lại nếu vừa cài).
   - **Bước 3 — Dán 1 prompt mẫu:** Hiển thị 3 dòng prompt cực ngắn (1 dòng/skill) + link tới [EXAMPLES.md](EXAMPLES.md).
4. **Danh sách 3 skills (bảng gọn 3 cột):** Tên skill | Giúp bạn làm gì (1 câu đời thường) | Liên kết (`README`, `Examples`, `SKILL.md`).
5. **Ghi chú nhanh cho Frontend:** Nhắc 1 đoạn ngắn về luồng 2 bước (cài `frontend` → nhắn agent cài bộ skill theo framework).
6. **Khối gập `<details>` — Tùy chọn cài đặt nâng cao:**
   - Cài riêng từng skill (`--skill`), chỉ định host (`-a codex|claude-code|gemini-cli|antigravity`), cài dùng chung mọi dự án (`--global`).
   - Cố định phiên bản phát hành bằng GitHub tag URL.
   - Link sang `docs/install-and-troubleshoot.md` và `docs/host-matrix.md`.
7. **Khối gập `<details>` — Cấu trúc repo & Phát triển (dành cho contributor):**
   - Cây thư mục gọn + lệnh kiểm tra Python (`validate_skills.py`, `validate_policy_rules.py`, `pytest`, `ruff`).
   - Link `CONTRIBUTING.md`, `SECURITY.md`, `docs/how-to-verify.md`.
8. **Support & License:** GitHub Sponsors, Buy Me a Coffee, MIT License.

### 4.2. Khung chuẩn cho `README.md` / `README.vi.md` của từng skill

Mục tiêu độ dài: **~60–90 dòng mỗi ngôn ngữ** (phần hiển thị chính rất ngắn; chi tiết kỹ thuật nằm trong `<details>`).

1. **Header + thanh chuyển ngôn ngữ:**
   `English · [Tiếng Việt](README.vi.md) · [Examples](EXAMPLES.md) · [SKILL.md](SKILL.md)`
2. **Skill này làm được gì?** (2–3 gạch đầu dòng ngắn gọn, không dùng thuật ngữ khó nếu không cần thiết).
3. **Cài đặt nhanh (2 bước):**
   - Chạy lệnh:
     ```sh
     npx skills add thongdn-it/skills
     ```
     Chọn `<tên-skill>` trong danh sách hiện ra.
   - *(Riêng `frontend`)*: Bước 2 nhắn agent *"Install the frontend bundle for this project"* / *"Cài bộ skill frontend cho dự án này"*.
4. **Thử ngay với prompt mẫu:** 2–3 prompt ngắn copy-paste được ngay + link `[Xem thêm prompt mẫu](EXAMPLES.md)`.
5. **Điểm cần biết trước khi dùng:** 2–3 lưu ý cốt lõi nhất (ví dụ: `ads-audit` mặc định chỉ đọc, không tự sửa code; `taskrudder` cần kết nối Jira/Confluence nếu thao tác trực tiếp; `frontend` cần mạng và Python 3.11+ để tải skill gốc).
6. **Khối gập `<details>` — Cài đặt nâng cao, cách gọi trên từng ứng dụng & công cụ dòng lệnh:**
   - Lệnh cài trực tiếp 1 skill / `--global` / pin version tag URL.
   - Cách gọi trên từng host (`$skill` trên Codex, `/skill` trên Claude Code & Antigravity, `/skills list` & `/skills reload` trên Gemini CLI) và cách upload ZIP lên Claude/Gemini web *(đặc biệt giữ đủ toàn bộ từ khóa kiểm thử cho `ads-audit`)*.
   - Lệnh Python offline (nếu có) và link tới `references/`.

> **Lưu ý kỹ thuật cho link trong `skills/<name>/*.md`:**
> `tools/validate_skills.py` cấm mọi link tương đối trỏ ra ngoài thư mục skill (như `../../docs/...`). Do đó:
> - Link giữa `README.md`, `README.vi.md`, `EXAMPLES.md`, `EXAMPLES.vi.md`, `SKILL.md`, `references/*.md` trong cùng 1 skill dùng **link tương đối nội bộ**.
> - Link từ trong thư mục skill ra tài liệu ở gốc repo (như `docs/frontend/README.md` hay `docs/install-and-troubleshoot.md`) phải dùng **URL GitHub đầy đủ** (`https://github.com/thongdn-it/skills/blob/master/...`).

### 4.3. Khung chuẩn cho `EXAMPLES.md` / `EXAMPLES.vi.md`

- **Ở gốc repo (`EXAMPLES.md`, `EXAMPLES.vi.md`):**
  - Thanh chuyển ngôn ngữ + hướng dẫn 2 dòng cách gọi skill (gõ `$tên-skill` trên Codex, `/tên-skill` trên Claude Code/Antigravity, hoặc nhắc thẳng tên skill trong câu lệnh).
  - 3 mục tương ứng 3 skills (`TaskRudder`, `Ads Audit`, `Frontend`), mỗi mục chỉ gồm **2–3 prompt khởi đầu phổ biến nhất**, mỗi prompt có tiêu đề 1 dòng + khối `text` để copy nhanh + link `[Xem đầy đủ ví dụ cho <Skill>](skills/<name>/EXAMPLES.md)`.
- **Trong từng skill (`skills/<name>/EXAMPLES.md`, `skills/<name>/EXAMPLES.vi.md`):**
  - Phân nhóm theo tình huống thực tế (từ người mới bắt đầu → nâng cao).
  - Mỗi ví dụ gồm: **Khi nào dùng** (1 câu) + **Prompt mẫu** (dạng code block `text` dễ copy, có placeholder rõ ràng như `[tên dự án]`, `[thị trường]`) + **Kết quả mong đợi** (1 câu ngắn).
  - Bổ sung 1 mục ngắn **"Mẹo viết prompt hiệu quả"** (nêu thông tin nên cung cấp thêm để agent trả lời sát nhu cầu nhất).

### 4.4. Khung chuẩn cho `SKILL.md` (3 skills)

Mục tiêu: Giữ **~45–60 dòng**, đảm bảo mọi `SKILL.md` đều có cấu trúc thống nhất, dễ đọc cho agent, không tăng tải token không cần thiết:

```markdown
---
name: <skill-name>
description: <Mô tả rõ trigger + phạm vi sử dụng, <= 300 ký tự để hiển thị đẹp trên catalog>
license: MIT
compatibility: <Yêu cầu tối thiểu rõ ràng>
---

# <Skill Title>

<1–2 câu mở đầu: khớp ngôn ngữ người dùng, đọc references liên quan, hướng dẫn thân thiện ngắn gọn nếu người dùng mới bắt đầu hoặc yêu cầu còn chung chung.>

## Start / Workflow
<Các bước thực hiện chính — đánh số rõ ràng, giữ nguyên logic & lệnh thực thi hiện có>

## Output and safety rules
<Quy tắc định dạng báo cáo, ranh giới chỉ đọc/phân quyền, xác nhận trước khi sửa đổi, không suy diễn dữ liệu chưa kiểm chứng>
```

Cụ thể cho từng skill:
- `skills/ads-audit/SKILL.md`: Bổ sung `license: MIT` và `compatibility` trong frontmatter cho đồng bộ với 2 skill còn lại; tối ưu `description`; thêm gợi ý hỏi gọn thông tin thiếu (nền tảng, thị trường, mạng quảng cáo) bằng ngôn ngữ dễ hiểu khi người mới chạy lần đầu; giữ nguyên scanner command, read-only default và link `references/*`.
- `skills/taskrudder/SKILL.md`: Tinh gọn phần mô tả mở đầu và danh sách references; giữ nguyên 5 bước operating sequence, quy tắc không tự đánh dấu Done khi chưa có người nghiệm thu và quy tắc offline dependencies.
- `skills/frontend/SKILL.md`: Tinh chỉnh `description` nêu rõ các framework hỗ trợ + cơ chế tải từ repo gốc; giữ nguyên lời nhắc lần đầu `"Ask your agent to install the frontend bundle."`, 5 bước workflow và quy tắc không tự cài/không ghi đè khi chưa duyệt.

---

## 5. Lộ trình thực thi (sau khi kế hoạch được duyệt)

Tuân thủ [docs/git-flow.md](../git-flow.md) và `AGENTS.md`:

1. **Giai đoạn 0 — Chuẩn bị nhánh & kiểm tra nền:**
   - Tạo nhánh `feature/<issue-hoặc-docs-rewrite>` từ `develop` hiện tại.
   - Chạy bộ kiểm tra nền (`validate_skills.py`, `pytest`, `ruff`) để ghi nhận trạng thái trước khi sửa.
2. **Giai đoạn 1 — Tài liệu gốc repo:**
   - Viết lại `README.md`, tạo `README.vi.md`, `EXAMPLES.md`, `EXAMPLES.vi.md`.
3. **Giai đoạn 2 — Tài liệu cho 3 skills (`ads-audit`, `taskrudder`, `frontend`):**
   - Viết lại `README.md` + tạo `README.vi.md`, `EXAMPLES.md`, `EXAMPLES.vi.md` cho từng skill.
   - Chuẩn hóa `SKILL.md` cho cả 3 skills.
   - Cập nhật `skills/taskrudder/references/quickstart.md`.
4. **Giai đoạn 3 — Đồng bộ tài liệu phụ & test:**
   - Cập nhật `docs/install-and-troubleshoot.md`.
   - Cập nhật `tests/test_ads_host_guidance.py` cho bố cục 2 file `README.md` / `README.vi.md`.
5. **Giai đoạn 4 — Kiểm tra chất lượng & xác minh:**
   - Chạy toàn bộ lệnh kiểm thử tự động:
     ```sh
     python tools/validate_skills.py
     python tools/validate_policy_rules.py
     python tools/check_public_files.py
     python -m pytest
     ruff check .
     ```
   - Rà soát thủ công mọi link nội bộ và link chuyển ngôn ngữ (EN ↔ VI), kiểm tra không còn đường dẫn riêng tư hoặc cú pháp `thongdn-it/skills@<tag>`.
   - Mở PR vào `develop`, ghi rõ commit ứng viên, kết quả test và đề xuất kiểm thử độc lập trước khi merge.

---

## 6. Tiêu chí nghiệm thu (Acceptance Criteria)

- [ ] Cả gốc repo và 3 skills đều có đầy đủ 4 file: `README.md`, `README.vi.md`, `EXAMPLES.md`, `EXAMPLES.vi.md` với thanh chuyển ngôn ngữ hoạt động chính xác.
- [ ] Lệnh `npx skills add thongdn-it/skills` là lệnh cài đặt chính đầu tiên ở `README.md` / `README.vi.md` của gốc repo và cả 3 skills.
- [ ] Người ít rành công nghệ có thể đọc hiểu và thử được trong dưới 1 phút (không bị ngợp bởi cờ nâng cao ở phần đầu trang).
- [ ] `EXAMPLES.md` / `EXAMPLES.vi.md` ở gốc repo ngắn gọn (2–3 prompt/skill) và dẫn link đúng tới thư viện ví dụ đầy đủ trong từng skill.
- [ ] Cả 3 file `SKILL.md` giữ dung lượng gọn (~45–60 dòng), thống nhất bố cục, giữ nguyên toàn bộ quy tắc an toàn và vượt qua `tools/validate_skills.py`.
- [ ] Toàn bộ bộ kiểm tra (`validate_skills.py`, `validate_policy_rules.py`, `check_public_files.py`, `pytest`, `ruff check .`) đều đạt.
- [ ] Không sửa đổi tag lịch sử `v0.1.0`, không chứa dữ liệu riêng tư hay đường dẫn máy cá nhân.

---

## 7. Rủi ro & Biện pháp kiểm soát

| Rủi ro | Biện pháp kiểm soát |
| --- | --- |
| `tools/validate_skills.py` báo lỗi link trỏ ra ngoài thư mục skill | Chỉ dùng link tương đối cho file nằm trong `skills/<name>/`; mọi link sang `docs/` dùng URL GitHub đầy đủ |
| `tests/test_ads_host_guidance.py` lỗi vì không còn heading `## Hướng dẫn tiếng Việt` trong `skills/ads-audit/README.md` | Cập nhật test đọc cả `README.md` và `README.vi.md`, đồng thời giữ đủ hướng dẫn từng host và web upload trong khối `<details>` của cả 2 bản |
| `tests/test_install_sources.py` lỗi nếu xóa mất các URL tag phát hành | Giữ nguyên các URL tag phát hành (`https://github.com/thongdn-it/skills/tree/<tag>`) trong `docs/install-and-troubleshoot.md` và mục nâng cao `<details>` |
| `SKILL.md` bị phình to làm tốn token context của AI agent | Giới hạn nghiêm ngặt ~45–60 dòng; chỉ để hướng dẫn vận hành cho agent, đưa toàn bộ nội dung hướng dẫn người dùng sang `README.md` và `EXAMPLES.md` |

---

## 8. Phê duyệt

Kế hoạch đã sẵn sàng để bạn xem xét. Việc chỉnh sửa các file tài liệu và test chỉ bắt đầu sau khi bạn xác nhận duyệt kế hoạch này.
