# Ads Audit — Thư viện Prompt mẫu

[English](EXAMPLES.md) · Tiếng Việt · [Về hướng dẫn](README.vi.md)

Copy bất kỳ prompt nào bên dưới vào Codex (`$ads-audit`), Claude Code / Antigravity (`/ads-audit`), hoặc Gemini CLI. Nhớ sửa phần trong ngoặc `[...]` cho khớp với dự án của bạn.

---

## 1. Quét nhanh lần đầu (`quick-audit`)

**Khi nào dùng:** Bạn mới mở dự án và muốn biết nhanh SDK quảng cáo, vị trí hiển thị và code xin quyền (consent) đang nằm ở đâu.

```text
$ads-audit Chạy quick-audit cho dự án này. Chỉ đọc mã — nêu rõ đường dẫn file, số dòng và liệt kê những chỗ vẫn cần test thực tế. Không sửa code.
```

**Kết quả nhận được:** Danh sách SDK, vị trí quảng cáo, đoạn code xin quyền và những điểm đọc mã tĩnh chưa thể kết luận.

---

## 2. Rà soát toàn diện trước bản release lớn (`full-audit`)

**Khi nào dùng:** Bạn muốn kiểm tra kỹ cả code, chính sách mạng quảng cáo/store, trải nghiệm người dùng và dữ liệu doanh thu.

```text
$ads-audit Chạy full-audit cho dự án [Android / iOS / Web] này.
- Thị trường phát hành: [ví dụ: Việt Nam, Mỹ, EU]
- Đối tượng người dùng: [phổ thông / trẻ em / cả hai]
- Gói sử dụng: [Free có quảng cáo + Pro tắt quảng cáo]
- Mạng quảng cáo: [ví dụ: AdMob, AdSense, AppLovin]
Chỉ đọc mã. Nhóm các phát hiện theo mức độ nghiêm trọng, gắn mã ID rõ ràng và cho mình biết còn thiếu bằng chứng test nào.
```

**Kết quả nhận được:** Danh sách phát hiện có mã ID (ví dụ `AA-01`), mức độ ưu tiên, đối chiếu chính sách và danh sách việc cần test thêm.

---

## 3. Chốt lần cuối trước khi lên store / production (`pre-release`)

**Khi nào dùng:** Ngay trước khi build bản nộp App Store, Google Play hoặc đẩy web lên production.

```text
$ads-audit Chạy pre-release cho bản [Android / iOS / Web]. Kiểm tra giúp mình mã quảng cáo test vs production, cách xử lý khi không có quảng cáo (no-fill), logic tắt quảng cáo cho user Pro và cách tắt nhanh quảng cáo nếu có sự cố.
```

**Kết quả nhận được:** Bản tóm tắt sẵn sàng phát hành, chỉ rõ các lỗi chặn phát hành (nếu có) và phương án hoàn tác.

---

## 4. Kiểm tra UX & tránh lỗi bấm nhầm (`ux-review`)

**Khi nào dùng:** Người dùng phàn nàn quảng cáo che nút, hoặc bạn muốn tránh bị phạt vì lỗi đặt quảng cáo gây bấm nhầm.

```text
$ads-audit Chạy ux-review cho [tên màn hình / toàn dự án]. Kiểm tra xem banner có đè nút bấm không, quảng cáo xen kẽ (interstitial) có bật ngang khi user đang thao tác không, và có bị nhảy layout khi tải quảng cáo không.
```

**Kết quả nhận được:** Các điểm rủi ro UX cụ thể kèm file/dòng code và gợi ý chỉnh bố cục an toàn hơn.

---

## 5. Lên phương án đặt quảng cáo mới (`placement-plan`)

**Khi nào dùng:** Bạn chuẩn bị gắn quảng cáo cho app hoặc tính năng mới và muốn lên kế hoạch an toàn trước khi code.

```text
$ads-audit Chạy placement-plan cho [loại app, ví dụ: app tiện ích / web nội dung].
- Gói người dùng: [Free / Pro]
- Mục tiêu: [tăng doanh thu ổn định nhưng không làm tụt retention]
Gợi ý vị trí đặt quảng cáo hợp lý, giới hạn tần suất hiển thị, xử lý khi no-fill và công tắc tắt nhanh.
```

**Kết quả nhận được:** Phương án đặt quảng cáo cụ thể kèm các ngưỡng bảo vệ trải nghiệm người dùng.

---

## 6. Phân tích số liệu doanh thu (`revenue-review`)

**Khi nào dùng:** Bạn có số liệu eCPM, fill rate, impression từ dashboard và muốn tìm chỗ cải thiện.

```text
$ads-audit Chạy revenue-review dựa trên số liệu bên dưới. Cho mình biết chỉ số nào ổn, chỗ nào bất thường và nên thử nghiệm thay đổi gì tiếp theo:
[dán bảng số liệu hoặc CSV vào đây]
```

**Kết quả nhận được:** Phân tích bám sát số liệu thực tế bạn cung cấp, không suy diễn, kèm các giả thuyết có thể thử nghiệm.

---

## 7. Duyệt sửa mã & kiểm tra lại (`re-audit`)

**Khi nào dùng:** Sau khi xem danh sách lỗi ở bước đọc mã, bạn muốn AI sửa đúng các lỗi đã chọn rồi kiểm tra lại.

```text
$ads-audit Chỉ sửa các mã lỗi [AA-01, AA-03] trong phạm vi [đường dẫn file được phép] trên nhánh [tên nhánh]. Không đụng vào [file/thư mục loại trừ]. Cho mình xem diff trước, chạy test liên quan rồi chạy re-audit lại các mã đó.
```

**Kết quả nhận được:** Phần sửa đúng phạm vi đã duyệt, kết quả chạy test và trạng thái `re-audit` cho từng mã lỗi.

---

## 8. Kiểm tra cập nhật chính sách (`policy-update`)

**Khi nào dùng:** Mạng quảng cáo hoặc store vừa đổi quy định và bạn muốn xem app mình có bị ảnh hưởng không.

```text
$ads-audit Chạy policy-update cho [AdMob / AdSense / Google Play / App Store], tập trung vào mảng [consent / trẻ em / interstitial]. Đối chiếu xem dự án hiện tại có bị ảnh hưởng chỗ nào không.
```

**Kết quả nhận được:** Các quy định liên quan được ánh xạ vào mã nguồn hiện tại và ghi chú rõ phần nào cần con người/pháp lý xác nhận thêm.

---

## Mẹo dùng hiệu quả

- Luôn nói rõ **thị trường phát hành** (ví dụ: EU/EEA cần xin consent chặt hơn) và **đối tượng người dùng** (app cho trẻ em có quy định SDK rất nghiêm).
- Lần đầu cứ để AI **chỉ đọc mã**, xem xong mã lỗi rồi mới duyệt từng file cho AI sửa.

## Lập kế hoạch và đánh giá doanh thu

Với ứng dụng ôn thi, bảo vệ câu hỏi có thời gian và đề xuất vị trí ở màn hình
kết quả. Xác nhận chiến lược trước khi tích hợp. Đọc
references/approval-readiness.md trước khi gửi xét duyệt. Với lịch nhắc việc,
tắt quảng cáo khi mở ứng dụng từ thông báo.

Chạy forecast_revenue.py với ba kịch bản gồm daily_opportunities, fill_rate,
display_rate, ecpm, currency, source và confidence. Với 10.000 lượt hiển thị
và eCPM 2 USD, đặt hai tỷ lệ bằng 1 để dự báo 20 USD. Khi so sánh theo nhóm,
cung cấp option, market, platform, network, format và scenarios. Đối chiếu
chỉ số UX với ngưỡng đã duyệt và điều tra trước khi đổi production.
