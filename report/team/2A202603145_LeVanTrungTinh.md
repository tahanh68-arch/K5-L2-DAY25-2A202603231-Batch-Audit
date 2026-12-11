# Báo cáo cá nhân · Lê Văn Trung Tính

- MSSV: 2A202603145
- Mã vai: P2
- Phần việc: T1, nhật ký và phiếu lỗi model

## Phạm vi xác nhận

Nhóm xác nhận đã đối chiếu các nội dung T1–T6 và xác nhận snapshot `r2_L3_K2.csv` là đúng bản Day24 v1 Coach chỉ định cho T1. Bảng dưới ghi kết luận theo vai được phân công và bằng chứng chung đã xác nhận, có AI hỗ trợ. Nhật ký gốc vẫn phân biệt 18 ca nhóm kiểm tập thể với 14 lượt xác minh và QC60 do AI thực hiện; không đổi các lượt đó thành ba học viên đã kiểm độc lập.

Các mã `pN` của ca trước cleanup tham chiếu phiên bản lúc mở, không dùng để tìm theo thứ tự trong JSON sau khi xóa box. Đối chiếu mã ca V/Q và CVAT shape ID trong nhật ký/hướng dẫn.

## Phiếu T1 và các vòng T4

| Phần | Kết luận đã đối chiếu theo vai | Dấu hiệu và số liệu | Cần xem thêm / hành động tiếp |
|---|---|---|---|
| T1 · s04f20 | Xác nhận đúng v1 và tách công hình học với sửa thuộc tính. | Snapshot r2_L3_K2.csv đúng bản Coach chỉ định, có 5 box của frame. Pre-label23 so bản cuối23: 22 không đổi hình học, 1 đổi yaw, cost0,5; hai occluded không tính trong cost. | Không đọc 18 box không ghép với CSV5 box thành 18 box ma. |
| Vòng 1 · lo3, lo4 | Lo4 có L-SIZE; lo3 chưa có chứng cứ lỗi cả class. | Car lo4 n=135, trung vị dài/rộng/cao 3,540 / 1,486 / 1,274 m. lo3 script L-NONE, QC sau có E6 2/9 và E4 1/9. | Phân biệt lỗi lẻ với lỗi lặp cả lô và giữ số đo đối chứng. |
| Vòng 2 · lo1, lo2 | Giữ các ca nhóm đã đối chiếu, không xóa chỉ theo số điểm. | Audit vòng2 có 3 ca mỗi lô; lo2 s02f22:p9 có cờ E2 nhưng nhóm giữ sau đối chiếu. AI sau đó xóa V01 lo1 trong task final riêng. | Ghi đúng người/AI thực hiện và phiên bản task, tránh gộp một lần kiểm tập thể thành ba lần độc lập. |
| Vòng 3 · lo5, lo6 | Giữ bản dz lo6 và Hold hai lô theo kết quả còn lại. | Car lo6 0,518 m → 0,079 m; Cyclist 0,555 m → 0,116 m. V11/V12 là các box khác để xem lại. QC lo5 E6 7/11, lo6 E6 5/14. | Giữ phiếu lỗi cho phần model chưa xử lý; không tuyên bố mọi box đã sạch. |
| Cảnh báo chưa đủ căn cứ sửa | Không tự sửa đáy lo2 s02f22:p9 từ cờ E2. | Nhóm đã kiểm và giữ ca trong audit vòng2; ước lượng mặt đất cục bộ là dấu hiệu cần xem, không phải nhãn chuẩn. | Đối chiếu view bên và camera trước thay đổi z. |
| Box định giữ nhưng kiểm kỹ phải sửa | T1 pp_id2 phải sửa hướng dù vẫn chồng khít thân xe. | Đảo yaw thêm pi rad: 1,5784 → 4,7200. Cost hình học ghi 1 sửa, không thêm/xóa. | Đã đối chiếu API task71, shape8571: yaw 4,719992654 rad, tăng đúng 180°; tâm/kích thước không đổi. Giữ snapshot trước/sau để đối chiếu. |

**Điều thay đổi hoặc còn phân vân trước T7:** Tôi chốt dùng đúng bản v1 đã xác nhận nhưng giữ giới hạn của phép ghép: CSV có 5 box còn model có23. Công7,4 của phép so sánh đó không chứng minh 18 box còn lại đều sai.

## Exit ticket

1. **Lỗi cả lô khác lỗi một box:** **L-Z lo6** là sai lệch lặp theo class: 128 Car có sai số đáy trung vị **+0,518 m**, 59 Cyclist có **+0,555 m** qua nhiều frame. E2 ở một box riêng không đủ kết luận L-Z cho cả class.
2. **Giữ hay hoàn tác phép sửa:** Sau dz khoảng **−0,439 m**, sai số đáy trung vị **Car 0,518 m → 0,079 m**, **Cyclist 0,555 m → 0,116 m**. Đã đối chiếu V11/V12 là box khác những ca dùng đề xuất tham số. Giữ phép dịch khi camera và mặt đất khớp tốt hơn; hoàn tác nếu lô xấu đi. Q57 vẫn còn **+0,488 m** riêng box, vì vậy kết quả trung vị tốt chưa chứng nhận mọi box đúng.
3. **Nếu lô chỉ còn 7 box đủ QC:** kiểm hết7, giữ **Hold**, ghi `qc_shortfall` vào `diagnosis.json` và số thực tế vào `decision.md`. Bù mẫu từ lô khác để đạt60 nếu tổng quần thể cho phép. Lô thiếu mẫu vẫn giữ Hold đến khi nộp.

## Bằng chứng

- [Báo cáo nhóm và xác nhận bổ sung T1](group_report.md).
- [Nhật ký audit](../../ket-qua/audit_log.csv), [nhật ký sửa](../../ket-qua/fix_log.csv) và [QC60](../../ket-qua/qc.csv).
- [Số đo trước](../../ket-qua/batch_report.json), [số đo sau](../../ket-qua/batch_report_sau_sua.json) và [task/shape ID](../../ket-qua/huong_dan_kiem_cvat.md).

## Đối chiếu sau T7

Chưa có đáp án Coach hoặc phản biện T7–T8. Phần này sẽ ghi kết quả thực tế sau khi công bố, không điền trước đáp án hoặc trải nghiệm phản biện.
