# Nháp cập nhật bài TaskRudder trên TVT.Technology

Bài hiện tại: https://tvt.technology/post/taskrudder-ai-agent-jira-confluence

Giữ URL bài và tiêu đề hiện tại. Các đoạn dưới đây đề xuất thay phần cài đặt,
xác minh và liên kết mã nguồn, cùng một đoạn giới thiệu bộ skill. Chưa đăng.

## Bổ sung sau phần giới thiệu

TaskRudder hiện nằm trong Thong Dang Skills, bộ kỹ năng có thể cài riêng
cho từng tác nhân AI. Bộ này còn có Ads Audit để rà mã tích hợp quảng cáo,
ghi nhận bằng chứng và xác định những điểm cần kiểm tra trên thiết bị.

## Cài đặt trong Codex

Trong thư mục dự án, cài TaskRudder từ bản phát hành:

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/taskrudder-v0.2.0 --skill taskrudder -a codex -p --no-config --no-telemetry
```

Nếu cần Ads Audit, cài riêng:

```sh
npx skills@1.11.0 add https://github.com/thongdn-it/skills/tree/ads-audit-v1.0.0 --skill ads-audit -a codex -p --no-config --no-telemetry
```

## Sử dụng trong Codex

Gõ `$taskrudder` hoặc `$ads-audit` để chọn kỹ năng trong Codex. Dùng
`/skills` để xem danh sách. Ví dụ với TaskRudder, hãy yêu cầu lập báo cáo
sprint từ 5 việc đã lên kế hoạch, 3 đã nghiệm thu, 1 bị chặn và 1 đang làm.
Chỉ dùng số liệu giả này và nêu bước tiếp theo.

## Demo Ads Audit với dữ liệu giả

Sau khi cài trong thư mục dự án, chạy ví dụ chỉ đọc sau:

```sh
(
  set -eu
  demo=$(mktemp -d)
  trap 'rm -f -- "$demo/AdSlot.tsx"; rmdir -- "$demo"' EXIT
  printf "const adUnitId = 'synthetic';\n" > "$demo/AdSlot.tsx"
  python3 .agents/skills/ads-audit/scripts/audit.py quick-audit --project "$demo"
)
```

Kết quả dự kiến có `assessment: INCOMPLETE`, `compliance: UNKNOWN` và
`external_writes: false`. Một tín hiệu vị trí quảng cáo xuất hiện trong
`hints`. Ví dụ chưa kiểm tra quảng cáo thực tế.

## Những điều đã được kiểm chứng

Các bản phát hành đã được kiểm tra cài riêng và cài chung. Codex đã nhận diện
cả hai skill trong project thử. Kết quả chạy phụ thuộc phiên bản host và công
cụ sẵn có. Jira hoặc Confluence cần connector và quyền phù hợp. Chính sách
riêng của workspace nên lưu ngoài Git tại
`.taskrudder/workspace.toml`.

## Mã nguồn và hướng dẫn

[Thong Dang Skills](https://github.com/thongdn-it/skills) có hướng dẫn cài
đặt và mã nguồn cho cả hai skill. Xem
[TaskRudder 0.2.0](https://github.com/thongdn-it/skills/releases/tag/taskrudder-v0.2.0)
và [Ads Audit 1.0.0](https://github.com/thongdn-it/skills/releases/tag/ads-audit-v1.0.0)
để biết chi tiết từng bản.

## Ghi chú biên tập

Đã đối chiếu bài hiện tại ngày 2026-12-21. Giữ phần hỏi đáp và nội dung còn
phù hợp của bài gốc. Cần chủ dự án duyệt bản cập nhật và hình ảnh trước khi
đăng. Chỉ dùng dữ liệu giả trong demo.
