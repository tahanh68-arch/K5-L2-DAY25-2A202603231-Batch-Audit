# Quyết định 6 lô · Nhóm đã chốt T1–T6

Seed QC: `random.seed("2A202603231")`. Lệnh: `python scripts/qc_sample.py draw data --group 2A202603231 --fixed ket-qua --out ket-qua/qc.csv`. Đã xem đủ 60 box, mỗi lô ≥8, đúng SHA256 bản sau sửa.

**Nhóm đã chốt Hold lo1/4/5/6, Release lo2/lo3 sau khi nhận bảng QC và bản dự thảo.** Nhóm đã duyệt 18 ca và hai phép sửa ban đầu; AI thực hiện thêm 14 lượt audit và QC60 theo quyền được cấp. Xác nhận quyết định không được diễn giải thành ba học viên đã QC độc lập toàn bộ60 box. Người dùng xác nhận chưa có đáp án Coach hoặc phản biện T7–T8.

| Lô | Ban đầu | QC n | E6 | E8 nhẹ | Lỗi khác | Quyết định đã chốt | Nguyên nhân giả thuyết |
|---|---|---:|---:|---:|---|---|---|
| lo1 | L-NONE | 9 | 4 | 4 | Không | Hold | model |
| lo2 | L-NONE | 8 | 0 | 2 | E3=1 | Release | model |
| lo3 | L-NONE | 9 | 2 | 2 | E4=1 | Release | model |
| lo4 | L-SIZE | 9 | 5 | 2 | E1=1 | Hold | model |
| lo5 | L-NONE | 11 | 7 | 2 | Không | Hold | model |
| lo6 | L-Z | 14 | 5 | 4 | E4=1, E2=1 | Hold | model |

## Căn cứ từng lô

- **lo1:** QC có 4/9 box E6 và 4/9 E8. Cần phân xử lỗi nền model với suy giảm riêng lô và xác minh các target bị che.
- **lo2:** QC 8 box, không E6, 1 E3 và 2 E8. Không thấy lỗi lặp cả class theo các phép đo; giữ phiếu cho lỗi lẻ, chưa chứng nhận toàn bộ box đúng.
- **lo3:** QC 9 box, 2 E6, 1 E4 và 2 E8. Các lỗi rải rác có cùng kiểu ở lô khác; chưa có bằng chứng L-YAW hoặc lỗi cả class riêng lô.
- **lo4:** Sửa L-SIZE giúp hai Car độc lập V13/V14 ôm thân tốt hơn, nhưng QC còn 5/9 E6 và 1 E1 mức nặng. Chưa đủ căn cứ xác nhận lô dùng được.
- **lo5:** QC còn 7/11 E6, tỷ lệ cao nhất mẫu; cần kiểm lại tầng model/miền dữ liệu trước bàn giao.
- **lo6:** Sau dz không còn L-Z theo script; QC còn 5/14 E6, 1 E4 và 1 E2 riêng box. Các target bị che cần xác minh tồn tại/hình học.

Sau sửa, script không còn cảnh báo cả lô trong 6 lô. Điều đó chưa xác nhận các lỗi lẻ đã hết: QC trực quan còn 23 E6, 16 E8, 2 E4 và mỗi E1/E2/E3 một ca. Có 16/60 mẫu chưa xác nhận lỗi trong các góc đã xem. Không dùng tỷ lệ này làm precision/recall toàn lô.

Công cụ qc_sample.py gợi ý Rework cho lo1/4/5/6 vì E6 lặp >30% mẫu. README yêu cầu phân biệt lỗi model chung với lỗi cả class riêng lô. E6 xuất hiện ở 5/6 lô, trong nhiều frame/class. Vì chưa phân biệt đủ nguồn, nhóm chốt Hold cho 4 lô đó thay vì tự khẳng định L-OTHER/Rework. Root cause model hiện là giả thuyết, không có bằng chứng kết luận lỗi cảm biến.

Release lo2/lo3 có nghĩa chấp nhận ở tiêu chí lỗi cả lô của bài, vẫn giữ các lỗi lẻ trong phiếu model. Nhóm đã chấp nhận Release lo2/lo3 theo tiêu chí lỗi cả lô và giữ phiếu lỗi lẻ. Mốc T1–T6 dùng tag lock-d25 tại commit khóa bài lần này; submit-d25 chờ T7–T8. Thời điểm push kế hoạch xem dấu vết thực trên GitHub, không dùng giờ commit để khai đã đạt hạn lớp.
