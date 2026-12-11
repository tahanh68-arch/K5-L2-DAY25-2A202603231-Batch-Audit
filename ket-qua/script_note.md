# Ghi chú script · 2A202603231

## Quy tắc và đối chứng

`src/batch_checks.py` chạy bốn `batch_rule_*`; `src/batch_metrics.py` tính số đo một lần rồi so từng class với ít nhất 3 lô khác đủ mẫu. Chỉ xét ≤50 m. Mặt đất cần ≥12 điểm vòng quanh; thống kê class cần ≥8 box, ≥3 frame. Ngưỡng ban đầu và thay đổi có thời điểm thật nằm trong audit_plan.md.

- L-Z: trung vị đáy trừ mặt đất >0,30 m, lệch đối chứng >0,25 m, ≥60% box cùng dấu.
- L-SIZE: một cạnh trung vị lệch đối chứng >15%, ≥50% box ngoài bảng. Nhánh Car bổ sung sau lần chạy đầu cần 2 cạnh vượt biên Bảng 4.3 hơn 5% và lệch đối chứng >10%, ≥80% box ngoài bảng.
- L-YAW: Cyclist–Car gần nhất trong 8 m, ≥8 cặp/3 frame, tỷ lệ lệch >135° ≥60% và hơn đối chứng ≥30 điểm phần trăm. Phải kiểm camera ≥2 lần, không tự xoay box.
- L-XY: ≥20 điểm/box, ≥8 box/3 frame; trung vị vector lệch >0,30 m và khác đối chứng >0,30 m; ≥70% vector cùng hướng. Là dấu hiệu cần kiểm, không phải chứng minh dịch thật.

Báo cáo chứa số box, frame, kích thước, tỷ lệ ngoài Bảng 4.3, sai số mặt đất, vector lệch tâm, tỷ lệ đảo hướng, cờ E2/E3/E6 và số lượng theo khoảng cách. Các giá trị class lặp trong evidence để lô không có cảnh báo vẫn có số đo.

## Kết quả chạy, chưa có kết luận của người kiểm

Lần chạy trước sửa: lo4 có L-SIZE/Car; lo6 có L-Z/Car và Cyclist. lo1/2/3/5 không vượt các ngưỡng hiện tại; **không có nghĩa các lô này đã sạch**. Hai bản đề xuất riêng làm hết các cờ cả lô hiện có, nhưng chưa qua kiểm tay hoặc QC nên chưa ghi là sửa thành công.

Chưa có cảnh báo nhầm đã được người xem xác nhận; cũng chưa biết tỷ lệ bỏ sót vì không dùng đáp án Coach. Cảnh báo E6 chỉ là ít điểm: vật xa/bị che vẫn có thể thật. Tâm các điểm nhìn thấy thường lệch về phía cảm biến nên L-XY có thể bỏ sót hoặc nhầm. Quan hệ hướng Car–Cyclist có thể hợp lệ khi đi ngược chiều; quy tắc không đo được hướng thật của vật. Truck/Bus và class ít box thường không đủ đối chứng. Không có score ở lo2 là đặc tính được đề cho phép, không phải lỗi.

## Kiểm lại code và sử dụng AI

Code và tài liệu có AI hỗ trợ. Đối chứng kiểm thử dùng dữ liệu tổng hợp: lô sạch, dịch đứng, sai kích thước, hướng lệch, dịch ngang thiếu nhất quán, ít frame và MSSV có chữ. Lệnh Windows: `$env:PYTHONUTF8='1'; .venv\Scripts\python.exe -m pytest -q`. Kết quả thực tế lưu local/test_results.txt. Giai đoạn đầu chỉ dùng số liệu. Sau đó người dùng xác nhận Coach cho AI xem trực tiếp ảnh/point cloud; AI đã xem 14 ca xác minh và QC60. Chỉ văn bản/số liệu nhãn lên Git; ảnh phân tích vẫn nằm local/. Không ghi người phụ trách đã thực hiện kiểm tay nếu chưa xác nhận.

CVAT hiện 2.81.0: dùng SDK 2.81 tương ứng trong venv riêng, không thay server. Đã nhập/xác minh bằng API: số frame, class và 9 tham số hình học của cuboid khớp nguồn, không bỏ box. `check_setup.py` gốc vẫn yêu cầu server ≥2.83 và sẽ báo phiên bản; không sửa checker để che cảnh báo. Cần ghi rõ ngoại lệ môi trường với Coach khi nộp.

Đã sửa bộ đọc TEAM và báo cáo cá nhân để chấp nhận MSSV chữ-số bắt đầu bằng số (2A...), giữ nguyên đối chiếu đủ thành viên và bảo vệ tệp đã khóa. Có regression test riêng, không bỏ kiểm tra nộp.


## Kiểm trực quan và lỗi tương thích đã xác minh

Nhóm giữ hai proposal và 18 ca không sửa thêm. AI kiểm thêm phát hiện 4 E6 rõ và tạo task final riêng, giữ task cũ. QC60 gắn SHA256 sau cleanup có16OK và44 mẫu có mã lỗi, bao gồm16E8 nhẹ và các ca bị che chưa chứng nhận được hình học. Đây là quan sát thực tế hỗ trợ bởi camera, không dùng hết cờ làm nhãn chuẩn. Q30 yaw180 và Q57 E2 riêng chứng minh script có thể bỏ sót dù chỉ số lô hết cảnh báo.

Đã sửa pp_id=0 bị mất vì fallback truthy; thêm test fake CVAT. Công cụ export gốc dùng shape.type.value, không cần sửa để xử lý enum SDK2.81; đã kiểm chứng T1 task71 round-trip thực tế đủ23 cuboid. Helper khớp hình học cục bộ chuyển ShapeType thành chuỗi để đối chiếu. Không bỏ checker để lấy pass.
