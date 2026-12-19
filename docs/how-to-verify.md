# How to verify / Cách kiểm tra

## English

From the repository root, use Python 3.11 or newer. If the virtual environment
does not exist, create it with `python3 -m venv .venv`, then activate it and install
the development dependencies with `python -m pip install -e '.[dev]'`.

```sh
source .venv/bin/activate
python -m pytest -q
ruff check .
python skills/taskrudder/scripts/check_skill.py skills/taskrudder
python skills/taskrudder/scripts/taskrudder.py validate skills/taskrudder/assets/example.json
python skills/taskrudder/scripts/taskrudder.py report skills/taskrudder/assets/report-example.json --format markdown
python tools/pilot.py
python tools/eval_codex_discovery.py
```

Expect passing tests, `Skill discovery OK`, valid JSON with `valid: true`,
a report with one accepted item, and a synthetic pilot that blocks sprint start.
The discovery test requires Codex CLI.

To check actual activation, copy the skill into a temporary Git project.

```sh
DEMO=$(mktemp -d)
git init -q "$DEMO"
mkdir -p "$DEMO/.agents/skills"
cp -R skills/taskrudder "$DEMO/.agents/skills/"
codex -c 'mcp_servers={}' -c 'analytics.enabled=false' exec --ignore-user-config --ephemeral --sandbox read-only --json -C "$DEMO" 'Use $taskrudder to draft a sprint report from 3 planned items, 2 accepted and 1 blocked for review. Do not write files.'
```

Repeat without naming the skill and check the report. Try an unrelated arithmetic
prompt as a negative control. Look for TaskRudder reference reads in the JSON events.
Model turns use your configured Codex account and may consume usage. One successful
run does not establish reliable activation.

For a live integration check, open Codex with your authorized Jira connector and
ask it to read DEV-421 and summarize its acceptance criteria. Request read-only
access and compare the answer with Jira. A live write or release needs separate
authorization and a suitable sandbox.

## Tiếng Việt

Chạy từ thư mục gốc repo với Python 3.11 trở lên. Nếu chưa có môi trường ảo,
chạy `python3 -m venv .venv`, kích hoạt rồi cài dependency bằng
`python -m pip install -e '.[dev]'`.

Chạy các lệnh ở phần English. Kỳ vọng test đạt, discovery báo OK, JSON có
`valid: true`, báo cáo có một việc được nghiệm thu và pilot giả chặn start sprint.
Bài thử discovery cần Codex CLI.

Để kiểm tra model chọn skill, dùng project tạm và lệnh Codex ở trên. Thử thêm
prompt báo cáo sprint không nêu tên skill và prompt tính toán không liên quan.
Xem JSON events để kiểm tra việc đọc reference TaskRudder. Lượt model dùng tài khoản
Codex và có thể tính vào hạn mức. Một lần chạy đạt chưa bảo đảm mọi prompt đều đạt.

Để kiểm tra tích hợp thật, mở Codex với connector Jira được cấp quyền và yêu cầu
đọc DEV-421, tóm tắt tiêu chí nghiệm thu ở chế độ chỉ đọc. Đối chiếu với Jira.
Thao tác ghi hoặc phát hành cần quyền riêng và sandbox phù hợp.
