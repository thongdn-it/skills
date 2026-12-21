# Nháp giới thiệu Thong Dang Skills

## Bộ skill cho công việc với AI agent

Thong Dang Skills cung cấp các skill cài độc lập. TaskRudder hỗ trợ lập kế
hoạch, bàn giao và báo cáo theo bằng chứng. Ads Audit hỗ trợ rà soát mã tích
hợp quảng cáo và ghi rõ những điểm cần kiểm tra thực tế.

Mã nguồn và hướng dẫn tại https://github.com/thongdn-it/skills

## Thử trong dự án Codex

```sh
npx skills@1.11.0 add thongdn-it/skills@taskrudder-v0.2.0 --skill taskrudder -a codex -p --no-config --no-telemetry
npx skills@1.11.0 add thongdn-it/skills@ads-audit-v1.0.0 --skill ads-audit -a codex -p --no-config --no-telemetry
```

Trong Codex, dùng `$taskrudder` hoặc `$ads-audit` để chọn skill.
Ví dụ với dữ liệu giả: “Rà soát nhanh mã quảng cáo của dự án, chỉ đọc và
liệt kê các điểm cần xác minh.” Cài skill không tự cấp quyền truy cập Jira
hoặc xác nhận tuân thủ chính sách quảng cáo.

## Ghi chú biên tập

Đây là bản nháp giới thiệu. Chưa đối chiếu bài TaskRudder hiện có trên
TVT.Technology. Cần đọc bài gốc, giữ các liên kết còn phù hợp và xin duyệt
đăng riêng. Chỉ dùng hình và dữ liệu đã được phép chia sẻ.
