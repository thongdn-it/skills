# Frontend skills from upstream vendors

This catalog installs existing skills directly from the vendors' GitHub
repositories. The catalog and installer are maintained here. Skill instructions
remain in their upstream repositories and are fetched at pinned commits.

## Install

Requirements are Python 3.11+, Node.js with npx, and internet access. From this
repository, run the following in a terminal. Use `--project` to target your app.

```sh
python3 tools/install_frontend_skills.py --profile all --agent codex --project /path/to/app
```

The default profile is `core` and the default agent is `codex`. Repeat
`--profile` and `--agent` to combine choices. Codex and Antigravity share the
project's `.agents/skills` directory in the tested installer version.

```sh
python3 tools/install_frontend_skills.py --profile core --profile cloudflare --agent antigravity --project /path/to/app
python3 tools/install_frontend_skills.py --profile all --dry-run
```

The installer stages downloads before copying skills into the project. Existing
skill directories are never overwritten. Move an existing directory aside to
install a new pinned version. Reload the agent and check skill discovery after
installation. This does not deploy an app or configure cloud credentials.

## Catalog

| Profile | Upstream skill | Purpose |
| --- | --- | --- |
| core | [vercel-react-best-practices](https://github.com/vercel-labs/agent-skills/tree/main/skills/react-best-practices) | React and Next.js performance |
| core | [vercel-composition-patterns](https://github.com/vercel-labs/agent-skills/tree/main/skills/composition-patterns) | Component composition |
| core | [web-design-guidelines](https://github.com/vercel-labs/agent-skills/tree/main/skills/web-design-guidelines) | UI and accessibility review |
| core | [web-perf](https://github.com/cloudflare/skills/tree/main/skills/web-perf) | Web performance and Core Web Vitals |
| vercel | [deploy-to-vercel](https://github.com/vercel-labs/agent-skills/tree/main/skills/deploy-to-vercel) | Vercel deployment workflows |
| cloudflare | [workers-best-practices](https://github.com/cloudflare/skills/tree/main/skills/workers-best-practices) | Workers development |
| cloudflare | [wrangler](https://github.com/cloudflare/skills/tree/main/skills/wrangler) | Wrangler CLI workflows |
| cloudflare | [nextjs-on-cloudflare](https://github.com/cloudflare/skills/tree/main/skills/nextjs-on-cloudflare) | Next.js on Workers |
| aws | [aws-amplify](https://github.com/aws/agent-toolkit-for-aws/tree/main/plugins/aws-core/skills/aws-amplify) | Hosting and app features on AWS |
| aws | [aws-sdk-js-v3-usage](https://github.com/aws/agent-toolkit-for-aws/tree/main/plugins/aws-core/skills/aws-sdk-js-v3-usage) | AWS SDK for JavaScript |

`all` combines every profile. Start with `core` and add cloud profiles when
needed. The exact source commits and CLI version are in
[the catalog](../../catalog/frontend-sources.json). Upstream licenses and notices
apply to the respective skills.

## Security and updates

Review upstream instructions and any included scripts before allowing an agent
to use them. The skills CLI may display third-party security assessments,
including high-risk findings for deployment-related skills. Review the linked
findings and grant cloud permissions only when needed. Deployment instructions
can lead to external changes and costs. A reputable publisher alone does not
guarantee a skill is safe.

To update, review the upstream changes and license at the new commit, update
the catalog SHA, run the installer tests, and rehearse installation in a
temporary project. Do not update to an unpinned branch.

# Tiếng Việt

Đây là danh mục cài trực tiếp skill có sẵn từ Vercel, Cloudflare và AWS.
Kho này chỉ duy trì danh mục và công cụ cài đặt. Xem bảng phía trên để biết
từng skill và công dụng.

Cài `core` cho React/Next.js và kiểm tra giao diện, hiệu năng. Thêm
`vercel`, `cloudflare` hoặc `aws` khi dự án dùng nền tảng tương ứng.
Dùng `all` để cài cả 10 skill cùng lúc. Lệnh cài ở phần Install nhận đường dẫn
dự án qua `--project`. Xem trước lệnh bằng `--dry-run`.

Kiểm tra hướng dẫn, script và cảnh báo bảo mật của bên thứ ba trước khi cho
agent sử dụng. Các skill triển khai có thể thay đổi tài nguyên và phát sinh chi phí.
Công cụ sẽ dừng nếu thư mục skill đã tồn tại.
