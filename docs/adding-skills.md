# Adding a skill / Thêm skill

## English

A skill has a directory and a `SKILL.md` with YAML frontmatter. Choose a concise,
distinct lowercase name using letters, digits and single hyphens, at most 64
characters. The `name` field and directory name must match. The `description`
should say what the skill does and when to use it; keep it under 1,024 characters.

1. Copy `templates/skill/SKILL.md` to `skills/<name>/SKILL.md` and replace every
   starter instruction with task-specific content. Describe actual capabilities;
   do not imply authority to act or promise integrations that are unavailable.
2. Add only needed resources inside the skill: `references/` for conditional
   guidance, `scripts/` for reusable deterministic operations and `assets/` for
   files used in output. Link relevant resources from the instructions. Avoid
   dependencies on the parent repository so the skill can be installed separately.
3. Use synthetic examples. Exclude secrets, personal data and private project
   details; verify permissions and licenses for included material. Follow the
   repository's approval and release process.
4. Install development dependencies and run `python tools/validate_skills.py`,
   `python -m pytest -q` and `ruff check .`. Run any new scripts and demonstrate
   a realistic example in an isolated temporary project. Record the environment,
   commands, results and limitations for review. The validator checks metadata and
   Markdown links; it does not prove the quality or safety of skill behavior.

Checklist: name matches directory; description is specific; instructions are
concise; necessary resources are self-contained and linked; examples are synthetic;
license and permissions are checked; applicable tests pass; evidence is recorded.
Do not put experimental skills in the release catalog until they are reviewed.

## Tiếng Việt

Mỗi skill có thư mục và `SKILL.md` với YAML frontmatter. Chọn tên ngắn, phân biệt,
chỉ gồm chữ thường, chữ số và dấu gạch nối đơn, tối đa 64 ký tự. Trường `name`
phải trùng tên thư mục. `description` nêu chức năng và khi nên dùng, tối đa 1.024
ký tự.

1. Sao chép `templates/skill/SKILL.md` vào `skills/<name>/SKILL.md` và thay toàn bộ
   nội dung hướng dẫn mẫu bằng nội dung phù hợp. Mô tả khả năng thực tế; không tự
   cấp quyền thao tác hoặc hứa có tích hợp chưa tồn tại.
2. Chỉ thêm tài nguyên cần thiết bên trong skill: `references/` cho hướng dẫn theo
   ngữ cảnh, `scripts/` cho thao tác lặp lại cần kết quả xác định và `assets/` cho
   file tạo đầu ra. Liên kết tài nguyên từ hướng dẫn; tránh phụ thuộc thư mục cha
   để skill cài độc lập được.
3. Dùng ví dụ giả; loại thông tin xác thực, dữ liệu cá nhân và dự án riêng tư. Kiểm
   tra quyền sử dụng, giấy phép và tuân thủ quy trình duyệt, phát hành của repo.
4. Cài dependency phát triển rồi chạy `python tools/validate_skills.py`,
   `python -m pytest -q` và `ruff check .`. Chạy script mới và thử một ví dụ thực
   tế trong project tạm cô lập. Ghi môi trường, lệnh, kết quả và giới hạn để review.
   Validator kiểm tra metadata và liên kết Markdown, không chứng minh hành vi đúng
   hoặc an toàn.

Checklist: tên khớp thư mục; mô tả cụ thể; hướng dẫn ngắn gọn; tài nguyên cần
thiết tự chứa và được liên kết; ví dụ giả; đã kiểm tra giấy phép, quyền và test;
đã ghi bằng chứng. Không đưa skill thử nghiệm vào danh mục phát hành khi chưa review.
