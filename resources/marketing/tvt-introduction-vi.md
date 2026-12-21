# TaskRudder: Quản lý công việc với AI dựa trên bằng chứng

Bản nháp cập nhật cho [bài TVT.Technology](https://tvt.technology/post/taskrudder-ai-agent-jira-confluence). Giữ URL và tiêu đề hiện tại.

## TaskRudder hỗ trợ gì?

TaskRudder là một Agent Skill hỗ trợ lập kế hoạch, bàn giao giữa con người và tác nhân AI, kiểm tra chất lượng và soạn báo cáo. Khi tác nhân báo hoàn tất, nhóm có thể dùng kỹ năng để đối chiếu phạm vi, bằng chứng kiểm tra và người chịu trách nhiệm nghiệm thu.

TaskRudder có thể hỗ trợ làm việc với Jira và Confluence khi host cung cấp connector và quyền phù hợp. Các thao tác ghi cần được cho phép theo phạm vi công việc. Quyết định nghiệm thu vẫn thuộc về con người.

TaskRudder nằm trong [Thong Dang Skills](https://github.com/thongdn-it/skills). Bộ này còn có Ads Audit để rà mã tích hợp quảng cáo, ghi nhận tín hiệu và xác định những kiểm tra cần bằng chứng từ môi trường chạy.

## Cài đặt trong Codex

Cần Node.js có npx. Trong thư mục dự án, cài [TaskRudder 0.2.0](https://github.com/thongdn-it/skills/releases/tag/taskrudder-v0.2.0).

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex -p --no-config --no-telemetry
```

Nếu cần [Ads Audit 1.0.0](https://github.com/thongdn-it/skills/releases/tag/ads-audit-v1.0.0), cài riêng.

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0 --skill ads-audit -a codex -p --no-config --no-telemetry
```

Xem phạm vi cài đặt và cảnh báo bảo mật của trình cài trước khi tiếp tục. Trong Codex, dùng `/skills` để xem danh sách hoặc chọn `$taskrudder` và `$ads-audit` trong yêu cầu.

## Thử với dữ liệu giả

Gửi yêu cầu sau cho Codex.

```text
$taskrudder Soạn báo cáo sprint từ 5 việc đã lên kế hoạch, 3 đã nghiệm thu,
1 bị chặn và 1 đang làm. Chỉ dùng số liệu này và nêu bước tiếp theo.
```

Để thử bộ quét Ads Audit mà không cần quảng cáo thật, chạy đoạn Python sau từ thư mục dự án đã cài skill. Đoạn mã tạo một thư mục tạm chứa tệp mẫu và gọi bộ quét chỉ đọc.

```python
import subprocess
import sys
import tempfile
from pathlib import Path

with tempfile.TemporaryDirectory() as demo:
    (Path(demo) / "AdSlot.tsx").write_text(
        "const adUnitId = 'synthetic';\n", encoding="utf-8"
    )
    subprocess.run([
        sys.executable, ".agents/skills/ads-audit/scripts/audit.py",
        "quick-audit", "--project", demo,
    ], check=True)
```

Kết quả mẫu có `assessment: INCOMPLETE`, `compliance: UNKNOWN`,
`external_writes: false` và một tín hiệu vị trí quảng cáo. Tín hiệu trong mã cần được xem xét cùng bằng chứng chạy thực tế.

## Tìm hiểu thêm

[Hướng dẫn cài đặt và sử dụng](https://github.com/thongdn-it/skills#installation) có ví dụ cho từng skill. Khả năng thao tác với Jira và Confluence phụ thuộc vào công cụ kết nối của host.

---

## Ghi chú biên tập

Bản nháp dùng để duyệt cập nhật. Giữ URL bài hiện tại, thay hướng dẫn cài đặt cũ và kiểm tra hình ảnh trước khi đăng. Demo chỉ dùng dữ liệu giả.
