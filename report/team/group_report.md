# Báo cáo nhóm · Day25 · 2A202603231

Thành/P1, Tính/P2, Đức/P3, theo [TEAM.md](../../TEAM.md). Nhóm đã xác nhận cùng xem 18 ca, giữ hai bản sửa đề xuất. Coach/nhóm cho phép AI xem trực tiếp ảnh/point cloud; AI thực hiện thêm 14 lượt xác minh và QC60. Không ghi các lượt AI là học viên đã gán hoặc QC độc lập.

## 1. Dữ liệu, script và phiên bản nhãn

Đủ 6 lô, 36 frame, 1.092 pre-label gốc. Sau xóa 4 E6 rõ, còn 1.088 box (1.056 trong bán kính ≤50 m). Dữ liệu gốc, camera, LiDAR, calib, ZIP và ảnh phân tích giữ ngoài Git. Chỉ nộp nhãn số/văn bản/PDF sơ đồ.

Code triển khai 4 nhóm kiểm cả lô: độ cao, kích thước, hướng Cyclist so Car gần và lệch tâm điểm; có đối chứng liên lô và điều kiện đủ mẫu. Ngưỡng/timeline thật tại audit_plan.md. Script trước sửa cảnh báo L-SIZE/lo4 và L-Z/lo6, sau sửa không còn cờ cả lô theo các ngưỡng hiện tại. Đây không phải chứng nhận mọi box đúng.

Nhóm giữ scale Car lo4 và dz Car/Cyclist lo6. V13/V14 là hai Car khác để xác minh kích thước; V11/V12 kiểm vị trí đứng sau dz. AI xóa thêm cây/hàng rào bị nhận nhầm ở V01/V07/V08/V09 trong các task final riêng. JSON cuối lấy đúng từ phiên bản đã dựng trên CVAT, số box và hình học được đối chiếu API. Tất cả task cũ vẫn giữ để so sánh.

## 2. Ngân sách, T1 và QC

Audit 32/40 lượt, gồm 18 nhóm xác nhận tập thể và 14 AI. Còn 8 dự phòng. QC60 tách riêng, 9/8/9/9/11/14 box cho lo1…lo6. SHA256 trong qc.csv khớp đúng bản cuối; chưa chỉnh nhãn sau lần rút mẫu này.

T1 chạy PointPillars thật trên s04f20, 23 box. Kiểm 10 đầu: giữ 7, chỉnh yaw 1 và occluded 2 trong task71. Công sửa hình học theo script 0,5; không tính attribute edits. Nhóm đã xác nhận snapshot r2_L3_K2.csv đúng bản v1 Coach chỉ định; frame s04f20 có5 box tham chiếu. Ba phép so sánh T1 dùng đúng bản đó, không ngoại suy phép ghép thành độ chính xác trên toàn cảnh. Xem [prelabel_report.md](../../ket-qua/prelabel_report.md).

QC AI quan sát 16 OK, 23 E6, 16 E8 nhẹ, 2 E4 và 1 mỗi E1/E2/E3. Tỷ lệ lỗi mẫu 44/60 không phải recall/precision và nhóm đã dùng bảng QC này để chốt quyết định; vẫn phân biệt quan sát AI với QC độc lập của học viên. Với target bị che hoàn toàn chưa chứng nhận tồn tại/hình học. Có ≥3 phiếu, kèm mã frame/box và giới hạn. Xem [QC và task](../../ket-qua/huong_dan_kiem_cvat.md).

## 3. Quyết định T1–T6 đã chốt và phần T7–T8 còn lại

Nhóm đã chốt Hold lo1/4/5/6, Release lo2/lo3 ở tiêu chí lỗi cả lô sau khi nhận bảng QC. Đây là xác nhận quyết định, không phải tuyên bố từng học viên đã tự QC độc lập60 box. E6 lặp >30% ở bốn lô khiến tool gợi ý Rework; do lỗi nền model xuất hiện nhiều lô, cần phân biệt với lỗi riêng cả class trước áp L-OTHER. Hold là lựa chọn khi bằng chứng còn chưa đủ. Root cause model là giả thuyết phù hợp với false positive nhìn thấy, chưa khẳng định lỗi cảm biến.

Chưa có đáp án Coach hoặc phản biện T7/T8. T1–T6 khóa bằng lock-d25 tại commit gửi lần này. Chưa tạo verdict_revised.json hay submit-d25 vì chưa có phản biện T7–T8. Thời điểm push kế hoạch xem GitHub, không hồi tố thời gian hoặc khai đạt hạn chỉ vì file đủ cấu trúc. Nhóm đã xác nhận nội dung T1–T6 của báo cáo cá nhân; đã bổ sung bảng T1/từng vòng và exit ticket có số trước/sau. Phần phản biện T7–T8 vẫn chờ thông tin thực tế.

## 4. Đối chiếu Day24 và kiểm tra kỹ thuật

Day24 ghi nhận điểm yếu E1 của Thành và E2 của Tính giảm 4/30 xuống 1/30, nhưng Day25 còn các ca hướng và độ cao phải xem lại bằng camera/ground. E8 chiếm 6/9 dòng audit Day24 vòng2; Day25 có 16/60 E8 trong mẫu, không dùng hai mẫu khác phạm vi để kết luận cải thiện cá nhân. Không gán lịch sử của Quân cho Đức.

CVAT2.81 thực tế nhập/xuất được cuboid với SDK2.81. Đã sửa hỗ trợ MSSV chữ-số và pp_id=0; công cụ export gốc đã dùng shape.type.value tương thích SDK, được kiểm chứng bằng round-trip23 cuboid; có regression test, T1 round-trip thật xuất đủ23 box. Log test tại local/test_results.txt. Checker setup gốc vẫn cảnh báo yêu cầu server≥2.83, giữ nguyên cảnh báo và ghi ngoại lệ môi trường. Không chỉnh dữ liệu gold, gốc hoặc checker để che thất bại.


## 5. Xác nhận bổ sung sau lock-d25

Ngày 11/12/2026, người dùng xác nhận các nội dung cần xác nhận đã được nhóm chốt, gồm snapshot `r2_L3_K2.csv` đúng bản Day24 v1 Coach chỉ định để đối chiếu T1. Snapshot này có5 box ở s04f20, còn pre-label và bản cuối T1 có23 box. Kết quả ghép vẫn là cost7,4 khi so từng bản với v1; số18 không ghép trong CSV không tự chứng minh18 box ma hoặc độ chính xác toàn cảnh.

`ket-qua/prelabel_report.md` ở tag khóa còn ghi “chưa xác nhận” vì phản ánh thông tin lúc khóa. Xác nhận sau khóa được bổ sung ở báo cáo nhóm này và PDF theo phạm vi cho phép của SUBMISSION.md. Không sửa file chứng cứ đã khóa, không dời tag hoặc đổi nhãn/QC. Ba báo cáo cá nhân đã bổ sung phiếu6 dòng và số đo trước/sau từ chứng cứ hiện có. Lượt kiểm do AI vẫn giữ nguyên nguồn trong audit/QC; xác nhận nội dung không đổi chúng thành kiểm độc lập của ba học viên.

## Chốt hai ví dụ trong phiếu cá nhân

- **Cảnh báo chưa đủ căn cứ sửa:** Thành dùng lo1 `s01f29:p5` (E2/E6), Tính dùng lo2 `s02f22:p9` (E2), Đức dùng lo3 `s03f45:p18` (E2/E6). Nhóm đã giữ các ca này trong audit. Việc giữ không chứng minh cờ sai hoặc box hoàn toàn đúng; ít điểm có thể do che khuất, nên không tự xóa/sửa từ cờ đơn lẻ. Lần xem lại camera và LiDAR của ca Thành chưa đủ xác nhận box hợp lệ, vì vậy báo cáo ghi rõ giới hạn này.
- **Box phải sửa sau khi xem kỹ:** T1 `pp_id2` cần đảo hướng đầu–đuôi. Đối chiếu trực tiếp API CVAT task71, shape8571: yaw **1,5784 → 4,719992654 rad**, tăng đúng **π rad (180°)**, tâm và kích thước giữ nguyên. Nhãn trên CVAT đã có phép sửa này; không xoay thêm lần nữa. [Mở task T1](http://localhost:8080/tasks/71/jobs/79). Đức dùng ca V07 lo4 `s02f06:p18` trước cleanup: Car giả đã xóa trong bản final, như nhật ký đã ghi.

Đây là phần làm rõ bằng chứng trong báo cáo sau lock; không sửa lại nhãn đã khóa, audit log, QC hoặc quyết định Hold/Release. T7–T8 vẫn chờ nội dung thực tế từ Coach.
