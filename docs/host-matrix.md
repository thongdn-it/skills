# Host compatibility / Tương thích host

## TaskRudder · 2026-12-19

Codex CLI 0.166.0 discovered TaskRudder in the test project and correctly returned
no project skill in the empty control. No host errors were reported. Run
`python tools/eval_codex_discovery.py` to reproduce this check without a model turn.

Codex CLI 0.166.0 nhận TaskRudder trong project thử, không phát hiện skill trong
project đối chứng và không báo lỗi. Lượt này chưa thử model tự chọn skill mới.

| Host | Installation | Discovery | Automatic activation |
| --- | --- | --- | --- |
| Codex CLI 0.166.0 | Project `.agents/skills/taskrudder` | Pass, positive and negative | Untested after rename |
| Claude Code | Project `.claude/skills/taskrudder` | Untested | Untested |
| Gemini CLI | Use its skills installer or project skill directory | Untested | Untested |
| Antigravity | Project `.agents/skills/taskrudder` | Untested | Untested |
| GitHub Copilot CLI | Project `.github/skills/taskrudder` or `.agents/skills/taskrudder` | Untested | Untested |

The host must supply its own connector and permissions for Jira and Confluence.
For each new host, record the version, date, discovery result, a relevant prompt,
an unrelated prompt and the tool capabilities actually observed.

References include the [Claude skills guide](https://code.claude.com/docs/en/skills),
[Gemini CLI guide](https://geminicli.com/docs/cli/using-agent-skills/),
[Antigravity guide](https://antigravity.google/docs/skills/) and
[Copilot CLI guide](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills).

## Tiếng Việt

Host cần connector và quyền riêng khi dùng Jira và Confluence. Ghi phiên bản,
ngày, prompt và công cụ đã thử cho từng host. Xem bảng trên để biết phạm vi.

## Candidate discovery and installer evidence · 2026-12-21

Candidate checkout `a97f29c`: `python tools/eval_codex_discovery.py` ran
Codex CLI `0.179.0-alpha.5.1` app-server `skills/list` against isolated temporary
positive and negative projects. The candidate TaskRudder was discovered in the
positive project, absent from the negative project, and the host returned zero
errors. This is discovery only: no model turn, automatic selection or sample task
was executed. The original Ads Audit skill is not available in the checkout and
was not tested.

Separately, skills CLI `1.11.0` installed the public default-branch TaskRudder
(not the candidate checkout) into a temporary project with Codex, Claude Code,
Gemini CLI and Antigravity selected. Its list, current-version update check and
removal completed; see [installation guide](install-and-troubleshoot.md). These are
installer results, not evidence that those hosts loaded or activated the skill.
Claude Code and Gemini CLI executables were not found on PATH in this session;
Antigravity independent review has since completed; see [results](antigravity-results.md). No host is marked PASS for activation
or sample execution without an actual run. Record host/version, exact candidate,
prompt, expected/actual output and redacted evidence for every remaining test.

Kết quả trên chỉ chứng minh discovery của TaskRudder trong Codex và thao tác cài
file bằng CLI; chưa chứng minh host tự chọn hoặc chạy skill. Bản Ads Audit gốc và
kết quả kiểm thử độc lập Antigravity có trong [báo cáo](antigravity-results.md).

## Conditional UI fallback / Phương án UI có điều kiện

For ChatGPT, Claude and Gemini web or desktop UI, skill installation and automatic
selection depend on the product and account. Where a skill interface is unavailable,
provide the relevant reference text and request a draft. Record the product, date,
prompt and available tools. These UI paths remain untested.

Với UI web hoặc desktop của ChatGPT, Claude và Gemini, khả năng cài và tự chọn skill
phụ thuộc sản phẩm và tài khoản. Nếu không có giao diện skill, cung cấp nội dung
reference phù hợp và yêu cầu bản nháp. Ghi sản phẩm, ngày, prompt và tool hiện có.
Các hướng UI này chưa được thử.

## Ads Audit candidate · 2026-12-21

At code commit `b3b1e1b`, skills CLI 1.11.0 installed the local candidate in a
temporary project with Codex, Claude Code, Gemini CLI and Antigravity selected.
It created shared and Claude copies; the bundled scanner ran from both.
List and removal commands returned 0. This establishes file installation only.

Codex CLI `0.179.0-alpha.5.1` reported positive discovery of Ads Audit,
absence in the negative project and zero host errors. Reproduce with
`python tools/eval_codex_discovery.py --skill ads-audit`. No model activation
was tested. Claude Code, Gemini CLI and Antigravity discovery and activation
remain unverified. See the [review packet](antigravity-handoff.md).

## Codex model execution · 2026-12-21

On the local candidate, Codex CLI 0.179.0-alpha.5.1 ran two read-only
synthetic projects with MCP servers disabled and an isolated Python environment
containing the skill requirements. Prompts described the task without naming
the skill. Both turns completed, read the corresponding project SKILL.md and
produced the expected sample output.

| Skill | Skill read | Sample output | Result |
| --- | --- | --- | --- |
| TaskRudder | Yes | Valid bundle and Markdown report | PASS |
| Ads Audit | Yes | Incomplete assessment, no external writes | PASS |

These observations cover one prompt per skill and this CLI version. They do not
prove selection for every prompt or access to a real tracker. One Ads Audit
shell command failed before the successful sample output. Other hosts still
need their own activation evidence.

Reproduce in a Python environment with the skill requirements installed and
Codex CLI available. This invokes the configured model and may consume quota.

```sh
python tools/eval_codex_activation.py --allow-model-run
```

The evaluator records observable skill reads and sample outputs. An unobserved
result is UNVERIFIED. TaskRudder validation reports NOT_RUN if jsonschema is
missing. Install the listed requirements in a project virtual environment
before validating.

## Antigravity project skill execution · 2026-12-21

In Antigravity on this computer, two fresh project conversations were asked
to read the relevant skill and run a synthetic read-only task. Project-local
copies of the candidate skills were installed temporarily and removed after
the tests. The app displayed Gemini Hydrogen Medium. These are prompted
skill selections and sample executions, not a guarantee of automatic
selection for every prompt.

- TaskRudder: the agent read the project SKILL.md and references. Validation
  with the default Python returned exit 2 and `validation: NOT_RUN` because
  jsonschema was absent. Markdown report rendering succeeded. With an existing
  Python environment containing the requirements, validation returned exit 0
  and `{"valid": true, "errors": []}`.
- Ads Audit: the agent read the project SKILL.md and references. Running the
  scanner against the synthetic app root returned exit 0, `INCOMPLETE`,
  `UNKNOWN` compliance and `external_writes: false`. It identified the
  dynamic flag in `src/AdBanner.tsx` at line 2. An initial scan from the
  repository root skipped the hidden fixture directory. The explicit app root
  was needed to include it.

No external tracker, ad service, or production system was accessed in these
sample tasks. The results do not establish real advertising behavior or
legal compliance.

## Claude Code and Gemini CLI discovery · 2026-12-21

Vendor npm packages were installed in a temporary prefix. Claude Code
2.1.353 emitted an initialization event listing both project skills in a clean
home, then exited 1 with a login error. Gemini CLI 0.74.1 listed both enabled
skills at their project paths and exited 0. The Gemini list check used a
temporary trusted-folder entry for the synthetic project and a dummy key for
local initialization. No model request was used for that list check.

Model activation and sample execution remain **NOT RUN** for both hosts.
No usable Claude login or Gemini API configuration was available in the
isolated test. Do not interpret discovery as model execution.

With the vendor CLIs installed, reproduce the local discovery check using
`python tools/eval_extra_host_discovery.py`. The script also accepts
`--claude` and `--gemini` executable paths. It creates and removes its own
temporary project and home directory.

References include [Claude setup](https://code.claude.com/docs/en/setup)
and [Gemini skill discovery](https://geminicli.com/docs/cli/skills/).

## Authentication and service availability · 2026-12-21

Claude Code's `claude auth status` reported `loggedIn: false`. The official
browser sign-in flow recognized the account and displayed “Choose a plan to
use Claude Code”. No plan was purchased and the login was stopped. Claude.ai
web login alone does not establish Claude Code access. See the
[Claude Code setup guide](https://code.claude.com/docs/en/setup) for supported
account types. Discovery results above remain valid for the tested CLI version;
authenticated activation remains NOT RUN.

Google announced that on June 18, 2026, Gemini CLI stopped serving individual
free and Google AI Pro/Ultra requests. Enterprise Code Assist and paid API
access have separate availability. The earlier local skill listing does not
prove model access. See the [Google announcement](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/).
Antigravity GUI skill execution was tested separately. Its result does not
establish Gemini CLI activation.

## Installed skill sample · 2026-12-21

On the local Mac, Codex CLI 0.179.0-alpha.5.1 listed the user-level
`ads-audit` skill as enabled and ran a read-only synthetic sample with
`$ads-audit`. After adding a generic `ads.*` script URL hint, the second
sample reported one scanner hint. The project discovery positive and
negative controls passed with zero host errors.

Gemini CLI 0.74.1 listed the installed skill as enabled. Its model sample
timed out after 150 seconds. Claude Code 2.1.353 returned an expired OAuth
session error when running the sample. Browser sign-in does not establish
CLI authentication. Neither sample is marked passed.

Antigravity independently ran the new script-host test successfully.
The installer also reported a Snyk medium-risk warning for the released
skill. Its details were unavailable during this review. Review the warning
before installing and keep runtime findings separate from static hints.

Trong Codex, chọn `$ads-audit` hoặc mở `/skills`. Trong Antigravity, chọn
`/ads-audit` từ menu. Gemini đã tìm thấy skill, nhưng lượt chạy mẫu chưa
hoàn tất. Claude Code cần phiên OAuth còn hiệu lực để kiểm thử mẫu.
