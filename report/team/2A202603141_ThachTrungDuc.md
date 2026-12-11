# Báo cáo cá nhân · Thạch Trung Đức

- MSSV: 2A202603141
- Mã vai: P3
- Phần việc: QC, tổng hợp quyết định và PDF

## Phạm vi xác nhận

Nhóm xác nhận đã đối chiếu các nội dung T1–T6 và xác nhận snapshot `r2_L3_K2.csv` là đúng bản Day24 v1 Coach chỉ định cho T1. Bảng dưới ghi kết luận theo vai được phân công và bằng chứng chung đã xác nhận, có AI hỗ trợ. Nhật ký gốc vẫn phân biệt 18 ca nhóm kiểm tập thể với 14 lượt xác minh và QC60 do AI thực hiện; không đổi các lượt đó thành ba học viên đã kiểm độc lập.

Các mã `pN` của ca trước cleanup tham chiếu phiên bản lúc mở, không dùng để tìm theo thứ tự trong JSON sau khi xóa box. Đối chiếu mã ca V/Q và CVAT shape ID trong nhật ký/hướng dẫn.

## Phiếu T1 và các vòng T4

| Phần | Kết luận đã đối chiếu theo vai | Dấu hiệu và số liệu | Cần xem thêm / hành động tiếp |
|---|---|---|---|
| T1 · s04f20 | Phân biệt phạm vi10 box kiểm và chỉ số của cả file23 box. | 10 box đầu: 7 giữ, 1 sửa yaw, 2 sửa occluded. Cost không tính occluded nên bảng toàn file ghi22 giữ hình học và1 sửa. | Không dùng “22 giữ” thành22 box đã kiểm độc lập. |
| Vòng 1 · lo5, lo6 | Lo6 có lệch đứng theo class; lo5 chưa có kết luận lỗi cả lô. | Car lo6 +0,518 m và Cyclist +0,555 m so mặt đất; lo5 L-NONE theo script. | Xem vật thật, nhất là các box ma có nhiều điểm thuộc cây/đường. |
| Vòng 2 · lo3, lo4 | Giữ scale Car lo4 sau đối chiếu; tách lỗi lẻ ở lo3. | Trung vị Car lo4 trước 3,540 / 1,486 / 1,274 m; sau scale/cleanup 4,040 / 1,737 / 1,496 m. V07 Car và V08 Cyclist ở lo4 là box ma, AI xóa riêng. | Không dùng xóa box giả làm bằng chứng scale đã sửa đúng xe thật; dùng V13/V14. |
| Vòng 3 · lo1, lo2 | Hold lo1, Release lo2 ở tiêu chí lỗi cả lô. | QC cuối lo1: E6 4/9 và E8 4/9; lo2: 8 mẫu, E6=0 và E3=1. QC có9/8/9/9/11/14 box theo lo1…lo6, seed2A202603231. | Giữ SHA256 đúng bản cuối và ticket cho các lỗi lẻ; người xem thực tế vẫn ghi AI trong QC. |
| Cảnh báo tôi cho là nhầm trong mẫu | Không xóa lo3 s03f45:p18 chỉ vì cờ E6. | Script có E2/E6 nhưng audit vòng2 ghi nhóm giữ sau đối chiếu. Ít điểm có thể do che khuất, chưa đủ chứng minh vật không tồn tại. | Cần camera và view bên để phân biệt vật bị che với cây/hàng rào. |
| Box định giữ nhưng kiểm kỹ phải sửa | V07 lo4 s02f06:p18 trước cleanup là Car giả. | Hai camera và LiDAR cho thấy cây/hàng rào, không phải Car; AI xóa trong task69, giữ task66 để so sánh. | Ghi E6 và phiên bản trước cleanup, không tra p18 mới như thể là cùng box. |

**Điều thay đổi hoặc còn phân vân trước T7:** Tôi giữ Hold cho bốn lô thay vì tự chuyển gợi ý Rework của tool thành kết luận lỗi cả class. E6 xuất hiện ở5/6 lô; cần phân biệt lỗi model chung trước khi dùng L-OTHER.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** **L-SIZE lo4** có số đo cấp class: n=135 Car, trung vị rộng **1,486 m** thấp hơn cận **1,7 m**, trung vị dài **3,540 m** thấp hơn **3,8 m**. Ngược lại **23 E6/60 mẫu ở5/6 lô** chưa đủ để tự kết luận một lô riêng có L-OTHER.
2. **Giữ hay hoàn tác phép sửa:** Ví dụ cùng chỉ số trước/sau: sai số đáy trung vị Car lo6 **0,518 m → 0,079 m**, Cyclist **0,555 m → 0,116 m** sau dz. V11/V12 xem trên camera và LiDAR để xác minh box khác. Mẫu QC60 còn44 ca có mã lỗi nên phép sửa chỉ giúp lỗi theo lô, chưa làm mọi box đúng; giữ Hold nơi chưa đủ bằng chứng. Nếu chỉ số hoặc hình khớp xấu đi thì hoàn tác.
3. **Nếu lô chỉ còn 7 box đủ QC:** kiểm hết7, giữ **Hold**, ghi `qc_shortfall` vào `diagnosis.json` và số thực tế vào `decision.md`. Bù mẫu từ lô khác để đạt60 nếu tổng quần thể cho phép. Lô thiếu mẫu vẫn giữ Hold đến khi nộp.

## Bằng chứng

- [Báo cáo nhóm và xác nhận bổ sung T1](group_report.md).
- [Nhật ký audit](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv) và [QC60](../../ket-qua/qc.csv).
- [Số đo trước](../../ket-qua/batch_report.json), [số đo sau](../../ket-qua/batch_report_sau_sua.json) và [task/shape ID](../../ket-qua/huong_dan_kiem_cvat.md).

## Đối chiếu sau T7

Chưa có đáp án Coach hoặc phản biện T7–T8. Phần này sẽ ghi kết quả thực tế sau khi công bố, không điền trước đáp án hoặc trải nghiệm phản biện.
