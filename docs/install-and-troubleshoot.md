# Install and troubleshoot Skills

This guide covers installing TaskRudder, Ads Audit, and Frontend.
The repository was renamed to `thongdn-it/skills`. The old name redirects to
the new repository. Installing a skill does not grant tracker permissions or validate output.
Review the source and the skills CLI before running commands; the CLI is a separate
third-party package and needs Node.js, npm and network access.

## Quick interactive install

From your project root, run:

```sh
npx skills add thongdn-it/skills
```

Pick the skill(s) you want (`taskrudder`, `ads-audit`, `frontend`) and your AI host.
For `frontend`, this installs the coordinator first; after installation, ask your
agent to install the frontend bundle for your project. See
[frontend/README.md](frontend/README.md) for bundle options.

## Install in a project (explicit flags)

From the project root, select a host. These examples use the CLI version checked
below, select project scope explicitly and ignore its YAML configuration. Omit
`--no-telemetry` only if you accept the CLI's telemetry behavior. Review CLI flags
and host documentation when using another version.

| Host | Command |
| --- | --- |
| Codex | `npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a codex -p --no-config --no-telemetry` |
| Claude Code | `npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a claude-code -p --no-config --no-telemetry` |
| Gemini CLI | `npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a gemini-cli -p --no-config --no-telemetry` |
| Antigravity | `npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a antigravity -p --no-config --no-telemetry` |

Confirm the CLI's prompt and proposed destinations. Run `npx skills@1.11.0 list`
from that project to inspect installation. The CLI may use a shared project skill
folder and additional host-specific copies or links; do not assume the list proves
that a host loaded or executed the skill. Reload the host if needed, then test a
relevant prompt and an unrelated control prompt. Consult the [host matrix](host-matrix.md)
for actual host-version evidence and untested cases. Refer to the
[CLI documentation](https://github.com/vercel-labs/skills/blob/main/README.md) for
current syntax, installation scope, lock files and configuration.

To pin released tags instead of the default branch:
- TaskRudder 0.2.0: `https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0`
- Ads Audit 1.0.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0`
- Ads Audit 1.1.0: `https://github.com/thongdn-it/skills/tree/ads-audit-v1.1.0`
- Frontend 0.2.0: `https://github.com/thongdn-it/skills/tree/frontend-v0.2.0`

To try a local Ads Audit checkout, pass the absolute path to `skills/ads-audit`
as the CLI source and select `--skill ads-audit`. Its scanner requires Python
3.11+ and the standard library; the optional report renderer needs
`scripts/requirements.txt`. From the installed skill directory run
`python3 scripts/audit.py quick-audit --project PROJECT`. Redact paths before
sharing output.

## Optional Python tools

TaskRudder's offline scripts require Python 3.11 or newer and the dependencies in
its own `scripts/requirements.txt`. For the project install shown above, after checking
the CLI's actual destination:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r .agents/skills/taskrudder/scripts/requirements.txt
python .agents/skills/taskrudder/scripts/check_skill.py .agents/skills/taskrudder
```

If your installer or host uses a different directory, use that directory instead.
The scripts are offline; live Jira/Confluence access needs a host connector, valid
credentials, permissions and an authorized task. Keep credentials and workspace
policy out of the repository and shared evidence. Do not paste tokens into logs.

## Upgrade, rollback and remove

Before changing versions, record the installed source/version and back up local
customizations outside the managed installation. In the project root,
`npx skills@1.11.0 update taskrudder -p` checks and updates this project skill. Read
the result and verify the installed content and host behavior again; a check reporting
up to date is not an upgrade test. To roll back, restore the previously reviewed
version with the installer's supported source/ref syntax and repeat the checks.
Do not assume a version tag or URL exists without verifying it first.

To remove the project installation, run `npx skills@1.11.0 remove taskrudder` and
review the selection before confirming. Omitting an agent can remove all project
host links for that skill; don't use `--all` unless removal of every skill is intended.
Run `npx skills@1.11.0 list` afterwards. This does not remove independent global
installations, Python environments, private configuration or other copies. Inspect
those separately and preserve any files you need.

## Common problems

| Symptom | Check |
| --- | --- |
| Source unavailable or skill not found | Check network, current source and access, then inspect `npx skills@1.11.0 add thongdn-it/skills --list` before retrying. The old repository name redirects to the new source. |
| Host does not see the skill | Check project scope, CLI destinations and `SKILL.md`; reload the host, review its version-specific discovery documentation and repeat a positive/negative prompt test. |
| `ModuleNotFoundError: jsonschema` | Activate the intended Python environment and install the selected skill's requirements; verify `python --version` and interpreter path. |
| Jira/Confluence unavailable | Confirm host connector availability, authentication, authorization and task scope. Offline validation cannot prove a remote action succeeded. |
| Update or removal affects unexpected files | Stop, inspect the scope and CLI output, recover from a known backup if needed and check project and global installations separately. |

## Evidence and limitations

At candidate `6b122dbaef547fbf37cd41704f282f8e4d768a40`, skills CLI 1.11.0
installed the GitHub ref into isolated Codex homes and projects. The TaskRudder-only,
Ads Audit-only, combined project and combined global cases passed. All installed
tracked files matched the candidate byte for byte. The update check reported
up to date in all four cases. These checks use an immutable commit ref, so they
do not demonstrate an upgrade to a newer version or host activation.

To repeat against an already pushed commit, first ensure the pinned CLI is in the
npm cache. The script uses temporary homes, checks the installed files and removes
its temporary directories. GitHub access is required for the source clone.

```sh
python3 tools/eval_skill_install.py --ref "$PUSHED_COMMIT"
```

On 2026-12-21, `skills` CLI 1.11.0 installed the public default-branch TaskRudder
into a temporary project using `--copy -p -y --no-config --no-telemetry`, selecting
all four hosts above. The CLI reported the shared `.agents/skills/taskrudder` and
`.claude/skills/taskrudder` destinations. `list` found the skill; an update check
reported it current; `remove taskrudder -y` followed by `list` reported no project
skills. A separate Codex project reinstall, fresh Python environment, dependency
install and `check_skill.py` command also passed on this machine. This was a CLI
file-installation and offline discovery-script check only: it did not test host discovery,
actual execution, a changed-version upgrade, or global scope. Independently run
these tests on the candidate and record commit, host versions, expected/actual
results and redacted evidence before acceptance. See [host-matrix.md](host-matrix.md).


## Skill invocation

Use `$ads-audit` in a prompt or `/skills` to browse skills in Codex CLI and
the IDE extension. Typing `/ads-audit` does not invoke an installed skill in Codex. In
Antigravity, type `/ads-audit` and select the skill from the menu. If it
was just installed, start a new conversation and check
`~/.gemini/config/skills/ads-audit/SKILL.md` or
`~/.agents/skills/ads-audit/SKILL.md`.
Antigravity's global skill directory is `~/.gemini/config/skills/`. Check that
the file is readable and its frontmatter does not set
`disable-slash-command: true`, which hides the skill from the slash menu.
The [Antigravity skills guide](https://antigravity.google/docs/skills/) describes
the supported locations. If the file is present, reload Antigravity and open a
new conversation. You can also ask the agent to use Ads Audit by name.
In ChatGPT, type `@` to select an available skill. Reload the host after
installation if it has not refreshed its skill list.

Trong Codex, dùng `$ads-audit` hoặc mở `/skills` để chọn kỹ năng. Trong
Antigravity, gõ `/ads-audit` và chọn kỹ năng trong menu. Nếu chưa thấy, hãy
mở cuộc trò chuyện mới, kiểm tra đường dẫn ở trên và tải lại ứng dụng.
Tùy chọn `disable-slash-command: true` trong `SKILL.md` sẽ ẩn lệnh khỏi menu.

For a project installation, check `.agents/skills/ads-audit/SKILL.md` in the
project. For a user installation, check `~/.agents/skills/ads-audit/SKILL.md`.
The frontmatter name must be `ads-audit`. Codex CLI discovery can be checked
without a model turn using `python3 tools/eval_codex_discovery.py --skill ads-audit`
from this repository. This isolated check does not prove that every UI picker
has refreshed.

## Verify release-tag installation

Use a GitHub tree URL for a release tag. The shorthand `owner/repo@name` can
select a skill and does not reliably pin a Git ref in the skills CLI.

On 2026-12-21, skills CLI 1.11.0 installed both published tag URLs into
isolated project and global homes. Installed files matched the tagged Git
blobs byte for byte. The checks also covered separate installs and update
checks. Reproduce with a local checkout containing the tags, a cached CLI
package and network access to GitHub.

```sh
python tools/eval_skill_install.py --ref taskrudder-v0.2.0 --tag-source
python tools/eval_skill_install.py --ref ads-audit-v1.1.0 --tag-source
```

Both tags pointed to the same commit during this check. When future tags
diverge, compare each skill against its own release tag.

Hai tag khi kiểm tra cùng trỏ tới một commit chứa cả hai skill. Khi các tag
khác nhau, đối chiếu từng skill với tag phát hành tương ứng.

### Host sign-in and activation

If Claude Code lists the skill but cannot run a prompt, check
`claude auth status` and the account's Claude Code entitlement. A browser
session on Claude.ai may still show a plan selection screen. See the
[setup guide](https://code.claude.com/docs/en/setup) for supported accounts.

Google ended Gemini CLI serving for individual free and Google AI Pro/Ultra
accounts on June 18, 2026. Check the
[service announcement](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)
for enterprise and API access options. Antigravity has its own skill picker.
A successful local skill listing does not verify model access.

### Đăng nhập và kích hoạt

Kiểm tra `claude auth status` và quyền sử dụng Claude Code. Phiên Claude.ai
có thể vẫn yêu cầu chọn gói khi đăng nhập CLI. Google đã ngừng phục vụ
Gemini CLI cho tài khoản cá nhân miễn phí và Google AI Pro/Ultra từ
18/06/2026. Xem các liên kết chính thức ở trên để biết lựa chọn hỗ trợ.
Trong Antigravity, chọn skill từ menu sau khi gõ `/ads-audit`.
