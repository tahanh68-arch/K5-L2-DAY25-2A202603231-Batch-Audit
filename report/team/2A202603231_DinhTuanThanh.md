# Báo cáo cá nhân · Đinh Tuấn Thành

- MSSV: 2A202603231
- Mã vai: P1
- Phần việc: Kế hoạch, script đo cả lô và tích hợp hồ sơ

## Phạm vi xác nhận

Nhóm xác nhận đã đối chiếu các nội dung T1–T6 và xác nhận snapshot `r2_L3_K2.csv` là đúng bản Day24 v1 Coach chỉ định cho T1. Bảng dưới ghi kết luận theo vai được phân công và bằng chứng chung đã xác nhận, có AI hỗ trợ. Nhật ký gốc vẫn phân biệt 18 ca nhóm kiểm tập thể với 14 lượt xác minh và QC60 do AI thực hiện; không đổi các lượt đó thành ba học viên đã kiểm độc lập.

Các mã `pN` của ca trước cleanup tham chiếu phiên bản lúc mở, không dùng để tìm theo thứ tự trong JSON sau khi xóa box. Đối chiếu mã ca V/Q và CVAT shape ID trong nhật ký/hướng dẫn.

## Phiếu T1 và các vòng T4

| Phần | Kết luận đã đối chiếu theo vai | Dấu hiệu và số liệu | Cần xem thêm / hành động tiếp |
|---|---|---|---|
| T1 · s04f20 | Giữ bản sửa của 10 box đầu theo pp_id. | 23 pre-label; trong 10 box đầu giữ 7, sửa 3. pp_id2 đổi yaw 1,5784 → 4,7200 rad. Cost hình học 0,5. | Dùng đúng CSV v1 đã xác nhận; 13 box ngoài phạm vi kiểm đầu tiên không được tính là đã kiểm. |
| Vòng 1 · lo1, lo2 | Không gắn lỗi cả lô chỉ từ một vài cờ E2/E6. | Script trả L-NONE cho cả hai. QC cuối lo1 có E6 4/9; lo2 không có E6 trong 8 mẫu. | Giữ đối chứng giữa các lô và kiểm camera; không dùng L-NONE như chứng nhận sạch. |
| Vòng 2 · lo5, lo6 | Giữ dz cho Car/Cyclist lo6; ghi riêng E6 ở lo5. | Lo6: sai số đáy Car 0,518 m → 0,079 m, Cyclist 0,555 m → 0,116 m. V09 lo5 s05f19:p9 trước cleanup là hedge, đã xóa. | Không dịch Pedestrian thiếu mẫu. Các ca mới của QC còn trong phiếu lỗi. |
| Vòng 3 · lo3, lo4 | Giữ scale lo4 nhưng vẫn Hold; lo3 Release theo tiêu chí lỗi cả lô. | V13 s04f07:p6: rộng 1,5807 m → 1,8470 m; V14 là box khác xác minh. QC lo4 còn E6 5/9 và E1 Q30. | Giữ quyết định đã chốt, tiếp tục đối chiếu đáp án Coach ở T7. |
| Cảnh báo chưa đủ căn cứ sửa | Không sửa/xóa tự động ca lo1 s01f29:p5 chỉ vì cờ. | Script có E2 và E6; audit vòng2 ghi nhóm giữ ca này, code OK. Đây là kết luận giữ của nhóm tại thời điểm audit; lần xem lại ảnh camera và LiDAR chưa đủ xác nhận box hợp lệ hoặc kết luận cờ sai. | Giữ nguyên theo quyết định đã chốt; không gọi đây là false positive đã xác minh. Ít điểm đơn lẻ chưa đủ căn cứ để xóa hoặc sửa z. |
| Box định giữ nhưng kiểm kỹ phải sửa | T1 pp_id2 ôm thân nhưng ngược đầu–đuôi. | Camera cho thấy hướng thật ngược heading; yaw 1,5784 → 4,7200 rad, tâm và kích thước giữ nguyên. | Đã kiểm tra API CVAT task71, shape8571: yaw 4,719992654 rad, tăng đúng 180°; tâm/kích thước không đổi. [Mở task T1](http://localhost:8080/tasks/71/jobs/79). PCA/BEV không phân biệt được đảo 180°. |

**Điều thay đổi hoặc còn phân vân trước T7:** Tôi giữ kết luận Hold lo4 dù phép scale làm hết cờ cả lô, vì QC còn E1 Q30 và các E6. Hết cờ chưa đủ để chốt toàn bộ box đúng.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** Lỗi cả lô là một sai lệch có tính lặp theo class qua nhiều frame. Ví dụ **L-SIZE lo4**: 135 Car ban đầu có trung vị dài/rộng/cao **3,540 / 1,486 / 1,274 m**; dài 3,540 m thấp hơn mốc 3,8 m và rộng 1,486 m thấp hơn mốc 1,7 m của Bảng4.3. Một box nhỏ riêng lẻ không đủ bằng chứng cho kết luận này.
2. **Giữ hay hoàn tác phép sửa:** Sau scale và cleanup, trung vị Car lo4 từ **3,540 / 1,486 / 1,274 m** thành **4,040 / 1,737 / 1,496 m** (135 Car trước, 134 sau khi xóa một Car giả). Đối chứng cùng một box V13 s04f07:p6 có rộng **1,5807 m → 1,8470 m**; V14 ở frame khác cũng được xem lại. Giữ khi thân/roof khớp tốt hơn và số đo cải thiện; hoàn tác nếu cắt vật thật hoặc số đo xấu đi. QC còn lỗi lẻ nên giữ Hold lo4.
3. **Nếu lô chỉ còn 7 box đủ QC:** kiểm hết7, giữ **Hold**, ghi `qc_shortfall` vào `diagnosis.json` và số thực tế vào `decision.md`. Bù mẫu từ lô khác để đạt60 nếu tổng quần thể cho phép. Lô thiếu mẫu vẫn giữ Hold đến khi nộp.

## Bằng chứng

- [Báo cáo nhóm và xác nhận bổ sung T1](group_report.md).
- [Nhật ký audit](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv) và [QC60](../../ket-qua/qc.csv).
- [Số đo trước](../../ket-qua/batch_report.json), [số đo sau](../../ket-qua/batch_report_sau_sua.json) và [task/shape ID](../../ket-qua/huong_dan_kiem_cvat.md).

## Đối chiếu sau T7

Chưa có đáp án Coach hoặc phản biện T7–T8. Phần này sẽ ghi kết quả thực tế sau khi công bố, không điền trước đáp án hoặc trải nghiệm phản biện.
