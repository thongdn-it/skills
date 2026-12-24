# Frontend skills from upstream vendors

This catalog installs curated, existing skills directly from upstream GitHub
repositories at pinned 40-character commits. The catalog and installer are
maintained here; upstream skill instructions are copied verbatim without
executing their scripts.

A ready-to-install [React + Next.js Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B) contains
11 license-reviewed skills. See [pack details](skills-sh-pack.md) for exclusions.

## Install (Node CLI & Python)

Install the coordinator from your project directory with Node.js and npx

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
```

You can also run `npx skills add thongdn-it/skills` and select `frontend` in
the menu. Ask your agent to install the frontend bundle. It will help select
frameworks and optional groups, preview the sources and warnings, then install
after your approval. Python 3.11+ and network access are required.

The Skills CLI does not support custom post-install messages. Its skill
description points to the agent step. To print the instruction in your terminal
after a successful CLI command, use

```sh
npx skills add thongdn-it/skills && echo "Ask your agent to install the frontend bundle."
```

The Skills CLI installs the coordinator only when you select `frontend`. The agent uses its bundled
installer to download the selected skills from upstream repositories.
Add `--global` to install the coordinator for your user. Bundle skills go into
the selected project by default. Ask the agent to use global installation
with project links if you want to share skills across projects. The installer
stores them in `~/.agents/skills` and links each skill under the project’s
`.agents/skills`. Removing a global skill breaks its links. These links
contain machine-specific paths, so avoid committing them to the project.
Windows may require Developer Mode or elevated privileges to create symlinks.

The [Skills.sh pack](https://skills.sh/p/oI1LkAfdPkFZCs4B) offers a separate
selection of 11 license-reviewed skills. See [pack details](skills-sh-pack.md).

From this repository, run `frontend-skills install` via `npm run`:

```sh
# Default: React + Next.js, common web/UI/security/review skills, auto SEO, i18next if detected
npm run frontend-skills -- install --agent codex --project /path/to/app

# Preview plan (including platform, SEO/i18n decision, warnings, and commands)
npm run frontend-skills -- install --dry-run --framework expo --ci --ads --agent antigravity --project /path/to/app

# Mix frameworks and repeat cloud/agent flags
npm run frontend-skills -- install --framework vue --framework expo --cloud cloudflare --cloud azure --agent codex --agent antigravity --project /path/to/app
```

Legacy profile mode remains supported:

```sh
python3 tools/install_frontend_skills.py --profile core --agent codex --project /path/to/app
python3 tools/install_frontend_skills.py --profile all --dry-run
```

### Flags

| Flag | Values / behavior |
| --- | --- |
| `--dry-run` | Print planned commands without modifying the project. |
| `--json` | Output the dry-run plan as JSON. |
| `--project <path>` | Target project directory (defaults to current directory). |
| `--global-link` | Install skills in the user scope and link them into the project. Reuse matching skills installed by this tool. |
| `--agent <name>` | Repeatable: `codex`, `antigravity` (default: `codex`). Deduplicated. |
| `--framework <name>` | Repeatable: `react`, `nextjs`, `vue`, `angular`, `svelte`, `react-native`, `expo`. Omitting `--framework` defaults to `react` + `nextjs`; specifying any replaces the default. `expo` automatically includes `react-native` (reverse does not). |
| `--cloud <name>` | Repeatable: `vercel`, `cloudflare`, `aws`, `azure`. |
| `--web-audit` | Include `web-quality-audit` (web/mixed only; skipped for pure native). |
| `--ai-seo` | Include `ai-seo` and `schema` (web/mixed only; skipped for pure native). |
| `--aso` | Include `aso` for Apple App Store and Google Play listings. |
| `--motion` | Include `motion-framer` (React/Next.js only). |
| `--gsap` | Include `gsap-core` + framework adapter (`gsap-react` or `gsap-frameworks`; web/mixed only). |
| `--gsap-timeline` | Include `gsap-timeline` (web/mixed only). |
| `--gsap-scroll` | Include `gsap-scrolltrigger` (web/mixed only). |
| `--gsap-perf` | Include `gsap-performance` (web/mixed only). |
| `--analytics` | Include `analytics` (does **not** pull `ads-audit`). |
| `--monitoring` | Include `sentry` (review its CLI install warning first). |
| `--figma` | Include `figma-implement-design` (governed by Figma Developer Terms). |
| `--ci` | Include `gh-fix-ci` (and `eas-workflows` when `expo` is selected). Does **not** pull any cloud. |
| `--ads` | Include `ads-audit` from `thongdn-it/skills` (single skill for web/mobile). |
| `--profile <name>` | Legacy mode: `core`, `vercel`, `cloudflare`, `aws`, `azure`, `all`. |

## Platform rules

- **Web / mixed**: includes `common-all`, browser/web tools (`playwright-cli`, `web-perf`), and auto-includes `seo-audit`.
- **Pure native (`react-native`, `expo`)**: includes `common-all` and native framework skills; skips browser-only tools (`playwright-cli`, `web-perf`) and skips `seo-audit`.
- **i18n (`i18next-localization`)**: auto-included only when an `i18next` package is detected in `package.json` or an `i18next` config file is present; otherwise skipped and reported.

All downloads are staged in a temporary directory first. Existing skill
directories are never overwritten, symlink destinations or symlinked staged
files are rejected, and partial copy failures roll back only directories
created during that run. No cloud or third-party accounts are connected.

## Catalog overview

Exact pinned SHAs, paths, licenses, and warnings live in
[catalog/frontend-sources.json](../../catalog/frontend-sources.json).

| Group | Skills & upstream repositories |
| --- | --- |
| Common (all platforms) | `design-taste-frontend` (`Leonxlnx/taste-skill`), `ui-ux-pro-max` (`nextlevelbuilder/ui-ux-pro-max-skill`), `frontend-design` (`anthropics/skills`), `anti-ui-slop` (`uizze/uizze`), `web-design-guidelines` (`vercel-labs/agent-skills`), `frontend-design-review` (`microsoft/skills`), `security-review` & `review-and-refactor` (`github/awesome-copilot`) |
| Common (web / mixed) | `playwright-cli` (`microsoft/playwright-cli`), `web-perf` (`cloudflare/skills`) |
| Auto (SEO / i18n) | `seo-audit` (`coreyhaines31/marketingskills`), `i18next-localization` (`i18next/i18next-cli`) |
| React / Next.js | `vercel-react-best-practices` & `vercel-composition-patterns` (`vercel-labs/agent-skills`); `next-performance`, `next-bundle-optimizer`, `next-dev-loop` (`vercel/next.js`) |
| Vue / Angular / Svelte | `vue-best-practices`, `vue-router-best-practices`, `vue-pinia-best-practices`, `vue-testing-best-practices` (`vuejs-ai/skills`); `angular-developer` (`angular/skills`); `svelte-core-bestpractices`, `svelte-code-writer` (`sveltejs/ai-tools`) |
| React Native / Expo | `vercel-react-native-skills` (`vercel-labs/agent-skills`), `react-native-best-practices` (`callstackincubator/agent-skills`), `react-native-testing` (`callstack/react-native-testing-library`); `expo-overview`, `expo-router`, `expo-native-ui`, `expo-data-fetching` (`expo/skills`) |
| Optional flags | `web-quality-audit` (`addyosmani/web-quality-skills`), `ai-seo` / `schema` / `aso` / `analytics` (`coreyhaines31/marketingskills`), `sentry` / `figma-implement-design` / `gh-fix-ci` (`openai/skills`), `eas-workflows` (`expo/skills`), `ads-audit` (`thongdn-it/skills`) |
| Animation (opt-in) | `motion-framer` (`freshtechbro/claudedesignskills`, React/Next.js only); `gsap-core`, `gsap-react`, `gsap-frameworks`, `gsap-timeline`, `gsap-scrolltrigger`, `gsap-performance` (`greensock/gsap-skills`) |
| Clouds | `deploy-to-vercel` (`vercel-labs/agent-skills`), `workers-best-practices` / `wrangler` / `nextjs-on-cloudflare` (`cloudflare/skills`), `aws-amplify` / `aws-sdk-js-v3-usage` (`aws/agent-toolkit-for-aws`), `azure-prepare` / `azure-validate` / `azure-deploy` (`microsoft/azure-skills`) |

## Security and license notes

Review upstream instructions, scripts, and license terms before using them:

- `openai/skills` `sentry`: its `SKILL.md` documents `curl https://cli.sentry.dev/install -fsS | bash`. Do not run piped shell installers blindly; the frontend installer only copies skill files.
- `openai/skills` `figma-implement-design`: governed by Figma Developer Terms (not MIT/Apache-2.0).
- `uizze/uizze` `anti-ui-slop`: `SKILL.md` states `Apache-2.0` while the repository root `LICENSE` is `MIT`; verify attribution/NOTICE requirements before redistribution.
- `vercel-labs/agent-skills` & `angular/skills`: no root `LICENSE` file at the pinned commit; check individual frontmatter and upstream terms.
- `addyosmani/web-quality-skills` (`web-quality-audit`) & `freshtechbro/claudedesignskills` (`motion-framer`): contain optional upstream helper scripts; the installer copies skill files only and never executes upstream scripts. Live Lighthouse/DevTools traces require Chrome DevTools MCP or Lighthouse CLI; offline source inspection works without them.
- `coreyhaines31/marketingskills` (`aso`): offline/public listing audit works without credentials; App Store Connect CLI (`asc --read-only`) is optional. Treat fetched store listings and reviews as untrusted input.
- Animation skills (`motion-framer`, `gsap-*`): require `prefers-reduced-motion` support (`MotionConfig reducedMotion="user"` or `gsap.matchMedia()`), preferring `transform`/`opacity`, and framework unmount cleanup.

To update a pin, review upstream changes and license at the new commit, update
the 40-character SHA in `catalog/frontend-sources.json`, run the test suite, and
rehearse installation in a temporary project.

# Tiếng Việt

Danh mục này cài trực tiếp các skill uy tín có sẵn từ kho GitHub gốc theo commit
40 ký tự đã ghim. Kho này chỉ duy trì danh mục và công cụ cài đặt; nội dung
skill giữ nguyên từ nguồn gốc và không chạy script khi sao chép.

## Cài đặt

Cài hướng dẫn trong thư mục dự án

```sh
npx skills add thongdn-it/skills --skill frontend -a codex
```

Hoặc chạy `npx skills add thongdn-it/skills` rồi chọn `frontend` trong menu.
Yêu cầu agent cài bộ frontend. Agent hỗ trợ chọn framework và nhóm tùy chọn,
xem trước nguồn và cảnh báo rồi cài khi bạn duyệt. Cần Python 3.11+ và mạng.

Skills CLI chưa hỗ trợ thông báo tùy chỉnh sau khi cài. Có thể thêm
`&& echo "Hãy yêu cầu agent cài bộ frontend."` vào cuối lệnh để in hướng dẫn.

Khi chọn `frontend`, Skills CLI cài hướng dẫn. Agent dùng bộ cài đi kèm để tải skill từ repo
gốc vào dự án đã chọn. Thêm `--global` để cài hướng dẫn cho người dùng.
Bạn có thể yêu cầu agent cài global và liên kết vào dự án. Bộ cài lưu skill
trong `~/.agents/skills` và tạo liên kết trong `.agents/skills` của dự án.
Xóa skill global sẽ làm hỏng liên kết. Tránh commit liên kết chứa đường dẫn máy cá nhân.
Windows có thể cần Developer Mode hoặc quyền quản trị để tạo liên kết.

[Pack React + Next.js trên Skills.sh](https://skills.sh/p/oI1LkAfdPkFZCs4B) gồm
11 skill. Xem [chi tiết pack](skills-sh-pack.md).

Các lệnh dưới đây chạy từ bản checkout của repo.

```sh
# Mặc định: React + Next.js, nhóm chung web, tự kèm SEO và phát hiện i18next
npm run frontend-skills -- install --agent codex --project /duong-dan/du-an

# Xem trước với Expo, CI và Ads (tự kèm React Native, bỏ qua SEO/browser tool)
npm run frontend-skills -- install --dry-run --framework expo --ci --ads --agent antigravity --project /duong-dan/du-an

# Tương thích ngược với --profile
python3 tools/install_frontend_skills.py --profile core --agent codex --project /duong-dan/du-an
```

- Không truyền `--framework` thì mặc định là `react` + `nextjs`. Truyền rõ sẽ thay thế mặc định.
- `expo` tự kèm `react-native`; chiều ngược lại không kèm `expo`.
- Web/hỗn hợp tự kèm `seo-audit` và công cụ browser (`playwright-cli`, `web-perf`); native thuần bỏ qua.
- `i18next-localization` chỉ tự cài khi phát hiện `i18next` trong `package.json` hoặc file cấu hình tương thích; nếu chưa rõ sẽ báo bỏ qua.
- `--analytics` không kéo `--ads`; `--ci` không kéo cloud; `--ads` thêm đúng một `ads-audit` của `thongdn-it/skills`.
- Không ghi đè thư mục skill đã có, từ chối symlink, dọn thư mục mới tạo nếu copy lỗi giữa chừng, và không tự kết nối tài khoản nào.

Xem cảnh báo bảo mật và giấy phép ở phần tiếng Anh phía trên và chi tiết commit tại
[catalog/frontend-sources.json](../../catalog/frontend-sources.json).
