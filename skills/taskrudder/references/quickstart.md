# Quickstart / Bắt đầu nhanh

## English

Install TaskRudder from your project folder using the Skills CLI (requires Node.js):

```sh
npx skills add thongdn-it/skills
```

Pick `taskrudder` in the menu and select your AI tool. Then ask your assistant to draft a sprint report, break down a feature, or check Jira/Confluence readiness. For live Jira/Confluence writes, make sure your AI host has an authorized Atlassian connector.

### Optional: local Python validation & reports

If you want to run the offline validator or report renderer directly (requires Python 3.11+):

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_skill.py .
python scripts/taskrudder.py validate assets/example.json
python scripts/taskrudder.py report assets/report-example.json --format markdown
python scripts/taskrudder.py report assets/report-example.json --format html
```

These commands use synthetic records and never connect to a tracker. Validation returns JSON with exit code 0 on success. If imports fail, activate `.venv` and reinstall `scripts/requirements.txt`. Keep private workspace files outside the skill distribution.

## Tiếng Việt

Cài TaskRudder ngay tại thư mục dự án bằng Skills CLI (cần có sẵn Node.js):

```sh
npx skills add thongdn-it/skills
```

Chọn `taskrudder` trong menu và chọn ứng dụng AI bạn đang dùng. Sau đó bạn có thể nhờ AI soạn báo cáo sprint, chia nhỏ tính năng hoặc kiểm tra điều kiện nghiệm thu. Nếu cần ghi trực tiếp lên Jira/Confluence, hãy đảm bảo ứng dụng AI đã bật kết nối Atlassian được cấp quyền.

### Tùy chọn: chạy kiểm tra & xuất báo cáo bằng Python

Nếu muốn chạy bộ kiểm tra offline hoặc xuất báo cáo JSON/Markdown/CSV/HTML trực tiếp trên máy (cần Python 3.11+), chạy các lệnh Python ở mục tiếng Anh phía trên trong thư mục skill.

Các lệnh này chỉ dùng dữ liệu mẫu giả lập và không kết nối tới Jira/Confluence thật. Nếu báo thiếu thư viện, hãy kích hoạt lại `.venv` và cài lại `scripts/requirements.txt`. Giữ file cấu hình riêng tư của dự án ở bên ngoài gói skill.
