# Frontend 0.1.0

## English

The frontend guide helps install curated upstream skills for web and mobile projects.
React and Next.js are the default frameworks. Vue, Angular, Svelte, React Native
and Expo are available on request. Expo includes React Native.

- Pin upstream sources and preview the installation plan and warnings.
- Automatically include web SEO and detect i18next when present.
- Keep Ads, cloud, analytics, monitoring, Figma and CI skills opt-in.
- Stage downloads before copying and preserve existing skill directories.
- Support local npm scripts and a packaged CLI with Python 3.11+.

## Install the guide

```sh
npx skills add https://github.com/thongdn-it/skills/tree/frontend-v0.1.0 --skill frontend -a codex
```

Replace `codex` with `antigravity` for Antigravity. The guide previews the
installation and requests approval before installing upstream skills.

## Verification and limitations

[PR #15](https://github.com/thongdn-it/skills/pull/15) integrated the feature.
[CI](https://github.com/thongdn-it/skills/actions/runs/50959807372) passed on
`e11510c5d7f174e60a85d347800594599ba92ed1`. Independent Antigravity retesting
passed local checks, including npm 10 and 11 and a clean packaged CLI dry-run.
A live default Codex installation into a temporary project installed all 16
selected skills. Other framework and agent combinations were not live-tested.

The [Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B) contains 11 skills and excludes Ads
and cloud. Five default skills remain available through the direct installer. Review the
[license audit](../docs/frontend/release-prep.md) before redistribution.
Skills with unresolved licensing remain available through the direct installer.

## Tiếng Việt

Hướng dẫn frontend hỗ trợ cài skill từ nguồn gốc cho dự án web và mobile.
React và Next.js là mặc định. Có thể chọn Vue, Angular, Svelte, React Native
và Expo. Expo tự kèm React Native.

- Ghim nguồn, xem trước kế hoạch cài và các cảnh báo.
- Tự kèm SEO cho web và phát hiện i18next khi có.
- Ads, cloud, analytics, monitoring, Figma và CI là tùy chọn.
- Tải vào thư mục tạm trước khi sao chép, giữ nguyên thư mục skill hiện có.
- Hỗ trợ npm script và CLI đóng gói với Python 3.11+.

Dùng lệnh cài hướng dẫn ở trên và thay `codex` bằng `antigravity` nếu cần.
Đã cài thật 16 skill mặc định cho Codex trong dự án tạm. Các tổ hợp khác chưa
được cài thử đầy đủ. [Pack Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B) gồm 11 skill, không kèm Ads và cloud.
Năm skill còn lại cài trực tiếp từ nguồn. Bằng chứng và giới hạn nằm ở phần tiếng Anh cùng các liên kết PR, CI
và [bảng giấy phép](../docs/frontend/release-prep.md).
