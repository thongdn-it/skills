# Frontend Skills

## Install the guide

From your project directory, with Node.js and network access

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
```

Add `--global` for a user-wide installation. To pin version 0.1.0, use
`https://github.com/thongdn-it/skills/tree/frontend-v0.1.0` as the source.
Replace `codex` with `antigravity` if needed.

The `frontend` skill guides installation of upstream skills. Installing the
guide does not install the upstream collection. To preview the React + Next.js
selection directly from the published release, with Python 3.11+ available

```sh
npm exec --yes --package=github:thongdn-it/skills#frontend-v0.1.0 -- \
  frontend-skills install --dry-run --json --project /path/to/app
```

Review the plan and warnings before running the same command without
`--dry-run --json`. See the [full installer guide](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md)
for framework, cloud and optional skill flags. The [Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B)
offers a separate React + Next.js selection.

## Tiếng Việt

Trong thư mục dự án, với Node.js và kết nối mạng

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
```

Thêm `--global` để cài cho người dùng. Để cố định bản 0.1.0, dùng
`https://github.com/thongdn-it/skills/tree/frontend-v0.1.0` làm nguồn.
Có thể thay `codex` bằng `antigravity`.

Skill `frontend` hướng dẫn cài các skill từ nguồn bên thứ ba. Cài hướng dẫn
chưa tải bộ đó. Để xem trước bộ React + Next.js từ bản phát hành, cần Python 3.11+
và chạy

```sh
npm exec --yes --package=github:thongdn-it/skills#frontend-v0.1.0 -- \
  frontend-skills install --dry-run --json --project /path/to/app
```

Đọc kế hoạch và cảnh báo trước khi chạy lại mà bỏ `--dry-run --json`.
Xem [hướng dẫn installer](https://github.com/thongdn-it/skills/blob/master/docs/frontend/README.md)
về framework, cloud và skill tùy chọn, hoặc [pack Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B).
