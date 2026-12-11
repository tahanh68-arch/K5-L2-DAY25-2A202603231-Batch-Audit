# Báo cáo lỗi model · 2A202603231

## 1. Phạm vi và kết quả

Đã đo 6 lô trước/sau sửa, sửa kích thước Car lo4 và độ cao Car/Cyclist lo6 theo bản nhóm duyệt, xóa 4 box ma rõ sau đối chiếu hai camera. Các task nguồn vẫn giữ nguyên. QC AI sau sửa gồm 60 box có SHA256: 16 OK, 23 E6, 16 E8, 2 E4 và mỗi E1/E2/E3 một ca. Đây là kết quả AI hỗ trợ có thể bị nhóm phân xử lại, không phải nhãn chuẩn Coach hay precision/recall model.

## 2. Class × khoảng cách × lô

Mỗi ô là **số mẫu có lỗi / số mẫu đã kiểm**; “-” nghĩa không lấy mẫu ở ô đó. Không ngoại suy ô trống thành 0 lỗi. Một box chỉ ghi mã chính trong qc.csv.

| Lô | Class | <15 m | 15–30 m | 30–50 m |
|---|---|---:|---:|---:|
| lo1 | Car | 1/2 | 1/1 | 2/2 |
| lo1 | Cyclist | 2/2 | 2/2 | - |
| lo2 | Car | 0/1 | 1/3 | 1/3 |
| lo2 | Cyclist | - | - | 1/1 |
| lo3 | Car | - | 1/4 | 2/3 |
| lo3 | Cyclist | - | 2/2 | - |
| lo4 | Car | 0/1 | 4/4 | 3/3 |
| lo4 | Cyclist | - | - | 1/1 |
| lo5 | Car | 1/2 | 1/1 | 2/2 |
| lo5 | Cyclist | 1/1 | 2/3 | 1/1 |
| lo5 | Pedestrian | - | 1/1 | - |
| lo6 | Car | 0/1 | 3/4 | 3/4 |
| lo6 | Cyclist | 2/2 | 1/1 | 2/2 |

## 3. Nguyên nhân và mức chắc chắn

- L-SIZE/lo4: cùng class Car có trung vị nhiều cạnh thấp, tăng kích thước theo đối chứng giúp V13/V14 ôm thân tốt hơn. Có thể do bước chuyển kích thước/hiệu chỉnh model. Chưa có log pipeline để khẳng định nguyên nhân gốc.
- L-Z/lo6: Car/Cyclist có cùng xu hướng dịch đứng khoảng +0,44 m so các lô đối chứng. Dịch ngược giúp V11/V12 gần mặt đất/vật thật hơn. Chưa có bằng chứng quy lỗi cho cảm biến.
- E6: camera cho thấy cây, hàng rào, nền đường trong nhiều box Car/Cyclist/Pedestrian. Ít điểm không phải tiêu chí duy nhất: Q36 còn nhiều điểm thuộc mặt đường/hedge. Giả thuyết model khác miền dữ liệu, cần đội model đánh giá negative mining thay vì xóa tự động mọi box ít điểm.
- E8: thuộc tính occluded chưa phản ánh các view có xe/hàng rào/cây che. Camera và LiDAR bổ sung cho nhau; với Q10/Q52/Q60 còn chưa chứng nhận được tồn tại/hình học sau vật che.

## 4. Đối chiếu ít nhất hai điểm yếu Day24

Theo member_report_v1.md và script_report.md của repo Day24 N145: Thành có mục tiêu E1 từ 4/30 xuống 1/30, Tính có mục tiêu E2 từ 4/30 xuống 1/30. Day25 vẫn gặp yaw ngược ở T1 pp_id=2 (đã sửa) và Q30 (cần xử lý); lệch đáy ở lo6 và Q57 cho thấy phải đo mặt đất từng box sau khi sửa cả lô.

Day24 vòng 2 có 6/9 dòng audit là E8 và 3 ca E8 K1 bỏ, K2 mới bắt. Day25 quan sát 16/60 E8, nên giữ camera trong checklist thay vì dựa riêng vào hình học. Các mẫu, thời điểm và nguồn lỗi khác nhau; không so trực tiếp 6/9 với 16/60 thành tỷ lệ cải thiện cá nhân. Đức không có trong nhóm Day24 N145, không gán lịch sử Day24 của Quân cho Đức.

## 5. Điều chưa biết và hành động

Chưa có đáp án Coach, chưa đo recall hoặc công sửa toàn bộ 6 lô với gold. Chưa kiểm trực quan toàn bộ 1.088 box còn lại; 13 box T1 ngoài 10 đầu chưa được coi là đã kiểm. Các target bị che hoàn toàn và class không rõ cần nhóm phân xử. Model team nên đối chiếu các ticket trước sửa dữ liệu huấn luyện, bổ sung negative mẫu cây/hàng rào và kiểm đầu–đuôi bằng camera.

Phiếu chi tiết: [TK-001](tickets/TK-001.md), [TK-002](tickets/TK-002.md), [TK-003](tickets/TK-003.md), [TK-004](tickets/TK-004.md), [TK-005](tickets/TK-005.md).
