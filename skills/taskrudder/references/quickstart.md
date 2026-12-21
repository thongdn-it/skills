# Quickstart / Bắt đầu nhanh

## English

Copy the `taskrudder` directory into the host's skills directory. Follow that
host's installation instructions. From the skill directory, use Python 3.11 or
newer and install the optional script dependencies in a virtual environment.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r scripts/requirements.txt
python scripts/check_skill.py .
python scripts/taskrudder.py validate assets/example.json
python scripts/taskrudder.py report assets/report-example.json --format markdown
python scripts/taskrudder.py report assets/report-example.json --format html
```

The example uses synthetic records. Validation returns JSON and exit 0 on success.
Reports use the same source snapshot for JSON, Markdown, CSV and static HTML. No command connects
to a tracker. For a real task, ask the host to read the relevant references and
discover its Jira or Confluence connector. Verify permissions before planning writes.

If imports fail, activate the environment and reinstall the requirements. If a
connector is missing, use a draft and report the missing capability. If a mapping
fails, compare it with actual field metadata. Keep private workspace files outside
the skill distribution.

## Tiếng Việt

Sao chép thư mục `taskrudder` vào thư mục kỹ năng của ứng dụng và làm theo
hướng dẫn cài đặt của ứng dụng. Trong thư mục kỹ năng, dùng Python 3.11 trở lên
và cài các thư viện cần thiết trong môi trường ảo theo các lệnh trên.

Ví dụ dùng dữ liệu giả lập. Lệnh xác thực trả JSON và mã thoát 0 khi hợp lệ. Báo cáo
dùng cùng một bản dữ liệu cho JSON, Markdown, CSV và HTML tĩnh. Các lệnh không
kết nối hệ thống theo dõi công việc. Với công việc thực, yêu cầu ứng dụng đọc
tài liệu tham chiếu và tìm kết nối Jira hoặc Confluence. Kiểm tra quyền trước
khi lập kế hoạch ghi.

Nếu lỗi nhập thư viện, kích hoạt môi trường và cài lại các thư viện cần thiết.
Khi thiếu kết nối, trả bản nháp và báo khả năng còn thiếu. Khi ánh xạ trường lỗi,
đối chiếu thông tin trường thực tế. Giữ cấu hình không gian làm việc riêng ngoài
gói kỹ năng.
