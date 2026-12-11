# Kế hoạch kiểm định · Nhóm 2A202603231

Kế hoạch lập trước khi chạy phép đo hình học hoặc mở box của 6 lô. Đầu vào đã xem: tên frame và số box theo class. Đây là kế hoạch thực hiện, không phải bằng chứng đã kiểm tay. Giờ push do GitHub ghi nhận; không khai đã đạt hạn lớp khi chưa được Coach xác nhận.

## 1. Giả thuyết và cách bác bỏ

- H1: Một class có thể bị dịch đứng đồng loạt. Bác bỏ nếu trung vị đáy so với mặt đất cục bộ lệch không quá 0,30 m hoặc không khác các lô còn lại ít nhất 0,25 m; cần ít nhất 8 box và 3 frame có số đo.
- H2: Một class có thể bị co/giãn kích thước. Bác bỏ nếu mọi cạnh có trung vị lệch dưới 15% so với trung vị của các lô đối chứng đủ mẫu, hoặc dưới 50% box nằm ngoài Bảng 4.3. Không suy ra lỗi từ một xe tải lớn đơn lẻ.
- H3: Cyclist có thể bị đảo hướng. Bác bỏ nếu dưới 60% cặp Cyclist–Car gần nhất trong 8 m lệch yaw trên 135°, hoặc không cao hơn lô đối chứng ít nhất 30 điểm phần trăm. Cần ít nhất 8 cặp và xem camera ít nhất 2 box trước khi kết luận/sửa.
- H4: Một class có thể bị dịch ngang. Bác bỏ nếu trung vị vector tâm điểm–tâm box không quá 0,30 m, độ lệch so với các lô khác không quá 0,30 m hoặc dưới 70% vector cùng hướng. Cần ít nhất 8 box trên 3 frame, mỗi box ít nhất 20 điểm. LiDAR chỉ thấy một phía có thể làm lệch tâm điểm nên đây là cảnh báo cần xác minh.

## 2. Thống kê và đối chứng

| Chỉ số theo class/lô | Đối chứng | Ngưỡng |
|---|---|---|
| Trung vị dài/rộng/cao; tỷ lệ ngoài Bảng 4.3 | Bảng 4.3 và ≥3 lô khác, mỗi lô ≥8 box cùng class | Lệch cạnh >15%, ngoài bảng ≥50% |
| Trung vị đáy, đáy trừ mặt đất; số box có mặt đất | Mặt đất quanh footprint, đáy tham chiếu, các lô khác | Sai số >0,30 m; khác lô khác >0,25 m; ≥60% box cùng dấu |
| Tâm điểm trong box trừ tâm box | Các lô khác cùng class; kiểm góc nhìn bên | >0,30 m và ≥70% cùng hướng |
| Tỷ lệ Cyclist lệch Car gần nhất >135° | Cùng frame, trong 8 m; lô khác; camera | ≥60%, hơn đối chứng ≥30 điểm phần trăm |
| Số cờ E2/E3/E6 và số box theo class | Trước/sau sửa, khoảng cách <15/15–30/30–50 m | Cờ là ứng viên, không tự ghi lỗi thật |

Các phép đo chỉ xét bán kính ngang ≤50 m. Không có đủ điểm/mẫu thì ghi chưa đủ bằng chứng, không coi là sạch. Đối chứng lô khác không dùng nhãn chuẩn hoặc đáp án Coach.

## 3. Ngân sách 40 lượt mở box

| Lô | T1 đã mở | Vòng 2 | Vòng 3 | Dự phòng | Tổng |
|---|---:|---:|---:|---:|---:|
| lo1 | 0 | 3 | 2 | 1 | 6 |
| lo2 | 0 | 3 | 2 | 1 | 6 |
| lo3 | 0 | 3 | 2 | 2 | 7 |
| lo4 | 0 | 3 | 2 | 2 | 7 |
| lo5 | 0 | 3 | 2 | 2 | 7 |
| lo6 | 0 | 3 | 2 | 2 | 7 |
| **Cộng** | **0** | **18** | **12** | **10** | **40** |

T1 dùng frame Day 24 riêng, không dùng box của 6 lô. Nếu phát sinh mở trong 6 lô thì ghi nhật ký và trừ dự phòng. Vòng 2: ưu tiên tối đa 3 box xác nhận, phủ ít nhất 2 frame và các dải khoảng cách; lô không có cảnh báo lấy ngẫu nhiên seed `2A202603231-audit`. Vòng 3: ít nhất 2 box khác box đã dùng để chọn tham số, trên bản sửa. Giữ dự phòng cho camera xác minh yaw và ca không rõ; mỗi lần mở lại vẫn tính một lượt. QC T6 không tính ngân sách này.

## 4. Dừng, sửa và quyết định

- Không vượt 40 lượt; nghi ngờ còn lại ghi Hold/chưa kiểm thay vì tự điền kết quả.
- Chỉ giữ phép sửa cả lô khi có xác nhận hình học, số đo trước/sau tốt hơn và kiểm lại ít nhất 2 box khác. Giữ task gốc, tạo task bản sửa riêng; thử nghiệm nằm trong `local/`.
- Không chọn tham số chỉ để hết cờ. Không tự sửa yaw từ quan hệ với Car vì Cyclist có thể đi ngược chiều thật.
- QC sau sửa rút ít nhất 60 box, ít nhất 8/lô, seed `2A202603231`. Mỗi dòng chỉ có kết quả khi người kiểm thực sự xem đúng bản có SHA256 tương ứng.
- Release/Hold/Rework theo README cho bản cuối. Ít mẫu giữ Hold; còn lỗi cả lô giữ Rework; lỗi lẻ ghi phiếu. Hold/Rework có nguyên nhân gốc.
- Thành/P1: script và tích hợp; Tính/P2: T1, nhật ký và phiếu; Đức/P3: QC và slide. Luân phiên lô theo TEAM.md. Mã vai là người thực hiện thực tế, không thay cho tác giả AI.

## 5. Thay đổi sau khóa

Chưa có. Mọi thay đổi phải ghi thời điểm thật và lý do; giữ nguyên kế hoạch gốc.

Thay đổi 2026-12-11 11:50 UTC+7: Bổ sung nhánh đối chứng Car vì chỉ so trung vị giữa các lô có thể bỏ sót khi model vốn có thiên lệch kích thước. Cảnh báo nếu ít nhất 2 cạnh có trung vị ngoài Bảng 4.3 hơn 5%, đồng thời lệch đối chứng hơn 10%, và ít nhất 80% box ngoài bảng. Giữ nguyên nhánh 15% ban đầu; giữ kiểm đủ mẫu và xác minh độc lập. Đây là thay đổi sau lần chạy đầu, không khai là giả thuyết đã khóa trước khi đo.

Thay đổi 2026-12-11 12:34 UTC+7: Nhóm xác nhận Coach cho AI xem ảnh/point cloud và nhóm đã duyệt 18 ca, giữ lo4/lo6 proposal. AI kiểm 12 box khác và dùng thêm 2 lượt dự phòng lo4 để xác minh Car thật. Tổng audit 32/40, còn 8 lượt. QC 60 box tách riêng, không cộng ngân sách. Mọi quan sát AI ghi reviewer=AI; không thay tên người học. Ảnh vẫn chỉ lưu local, không đưa lên fork.
