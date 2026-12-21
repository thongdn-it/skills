# NHÁP — Giới thiệu Thong Dang Skills

> Chưa đăng. Repository mới, Ads Audit, link bài TaskRudder hiện tại và việc phát
> hành cần được xác minh trước khi biên tập bản cuối. Không coi tài liệu này là cập
> nhật cho bài cũ: chưa đọc được bài đó để giữ nguyên nội dung và liên kết cần thiết.

## Một bộ skill cho công việc với AI agent

Một yêu cầu như “giúp tôi lập báo cáo sprint” không chỉ cần câu trả lời trôi chảy.
Agent còn cần biết số liệu nào có bằng chứng, ai có quyền thay đổi công việc và khi
nào phải trả bản nháp để con người xem lại.

Thong Dang Skills là hướng tổ chức các hướng dẫn đó thành từng skill. Trong
repository hiện tại, TaskRudder hỗ trợ lập kế hoạch, bàn giao, báo cáo và theo dõi
công việc. Bạn có thể đọc nội dung skill trước khi cài, chọn skill cần dùng và giữ
cấu hình workspace riêng ngoài repository.

## Thử TaskRudder

Trong thư mục project Codex, sau khi xem mã nguồn và các tùy chọn của skills CLI:

```sh
npx skills@1.11.0 add thongdn-it/taskrudder --skill taskrudder -a codex -p --no-config --no-telemetry
```

Đây là nguồn repository hiện tại. Việc đổi tên sang `skills` chưa hoàn tất; cập nhật
URL và chạy thử lại lệnh trên đúng bản phát hành trước khi đăng bài. Cài skill không
cấp quyền truy cập Jira hoặc Confluence: host cần connector, xác thực, quyền phù
hợp và phạm vi công việc được cho phép.

Một ví dụ không dùng dữ liệu thật là kiểm tra bundle mẫu bằng công cụ offline sau
khi cài Python 3.11+ và dependency của skill. Với thư mục cài đặt project như trên:

```sh
python .agents/skills/taskrudder/scripts/taskrudder.py validate .agents/skills/taskrudder/assets/example.json
```

Bản mẫu trong candidate cục bộ trả `{"valid": true, "errors": []}`. Kết quả chỉ
xác nhận bundle mẫu theo bộ kiểm tra; nó không chứng minh một tracker thực đã được
cập nhật. Đường dẫn cài có thể khác theo host và cấu hình.

Bạn cũng có thể yêu cầu agent soạn bản nháp từ số liệu tổng hợp: “Lập báo cáo
sprint với 5 việc đã lên kế hoạch, 3 đã nghiệm thu, 1 bị chặn và 1 đang làm. Chỉ
dùng những số liệu này và nêu bước tiếp theo.” Đây là prompt minh họa, không phải
kết quả model đã kiểm chứng trong lượt này.

## Tiếp theo

Bản nháp Ads Audit trong nhánh cục bộ hỗ trợ quét chỉ đọc, lập báo cáo và sửa
theo phạm vi được duyệt. Bản này được viết mới, chưa đối chiếu với skill cá nhân
gốc và chưa phát hành công khai. Người dùng cần xem lại kết quả, bằng chứng và
quyền trước mọi thay đổi thực tế.

[Mã nguồn TaskRudder hiện tại](https://github.com/thongdn-it/taskrudder)

---

Biên tập trước khi đăng: lấy URL và nội dung bài TaskRudder đang có; đối chiếu
các đường dẫn/citation cần giữ; xác minh URL mới, lệnh, phiên bản và demo trên
release cuối; rà soát Ads Audit và quyền sử dụng hình ảnh; chờ duyệt đăng riêng.

### Thông tin dự kiến sau khi đổi tên

URL dự kiến là https://github.com/thongdn-it/skills. Sau khi đổi tên và
phát hành, kiểm tra lại URL, phiên bản CLI và lệnh sau trên project sạch trước
khi đưa vào bài đăng.

```sh
npx skills@1.11.0 add thongdn-it/skills --skill taskrudder -a codex -p --no-config --no-telemetry
```

Có thể giới thiệu Ads Audit sau khi bản tương ứng được duyệt và cài thử thành
công. Demo cục bộ dùng dữ liệu giả trong `prototypes/` và công cụ quét chỉ đọc
của skill. Không dùng dữ liệu khách hàng trong ảnh chụp hoặc ví dụ.
