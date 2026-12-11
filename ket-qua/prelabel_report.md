# T1 · Đo công sửa pre-label · Nhóm 2A202603231

Frame `s04f20`, lấy từ phần Day24 của Thành. SHA256 BIN trong PointCloud-Day24.zip khớp BIN gốc còn lưu ở bộ Data-VF Day13, đã dùng camera/calibration thật của cùng timestamp. Frame này không thuộc 36 frame Day25 nên các lượt T1 riêng không tính vào ngân sách 40.

PointPillars Day14 với best_config thật tạo 23 box. AI đã xem 10 box đầu theo pp_id=0…9 trong top/side/front và camera. Giữ 7, sửa 3: pp_id2 xoay yaw +pi do ngược đầu–đuôi, pp_id7/9 bật occluded do traffic che. Không xóa/thêm box trong phạm vi T1 đã kiểm. Chưa xác nhận thiếu vật E5; không ghi số 0 E5 cho toàn cảnh. 13 box còn lại giữ nguyên nhưng không được coi đã kiểm độc lập.

Task pre-label #65 giữ nguyên. Task cuối [#71](http://localhost:8080/tasks/71) có camera và 23 cuboid, đã xuất lại đủ 23 bằng API. Công cụ export gốc dùng shape.type.value và xuất đúng cuboid trên SDK2.81; đã xác minh round-trip đủ23. Helper đối chiếu cục bộ dùng str(shape.type). Đã sửa pp_id=0 bị mất khi nhập.

| So sánh cả file | Giữ | Sửa hình học theo cost | Xóa | Thêm | Công sửa |
|---|---:|---:|---:|---:|---:|
| Pre-label so bản cuối T1 | 22 | 1 | 0 | 0 | 0.5 |
| Pre-label so snapshot Day24 v1 | 1 | 4 | 18 | 0 | 7.4 |
| Bản cuối T1 so snapshot Day24 v1 | 1 | 4 | 18 | 0 | 7.4 |

Cost chỉ tính class/tâm/yaw/kích thước, không tính hai chỉnh sửa occluded. “Giữ 22” là số box không đổi hình học trong file 23, bao gồm 13 chưa kiểm. Không dùng để suy tỷ lệ chính xác hoặc mức tiết kiệm công thực tế trên cả frame.

Snapshot v1 lấy theo decision.md repo Day24 từ r2_L3_K2.csv, chỉ có 5 box ở frame này. Chưa xác nhận là bản Coach chỉ định và đầy đủ toàn cảnh. Số xóa 18 trong phép ghép là **23 so với CSV 5 box**, không chứng minh có 18 box ma. Số liệu “tiết kiệm -48%” của phép ghép này không dùng kết luận model kém hơn vẽ mới.

| 3 box tin sau kiểm trong phạm vi mẫu | Căn cứ |
|---|---|
| pp_id0 Car | Cụm thân xe và camera khớp, đầu xe và heading cùng hướng |
| pp_id1 Car | Roof/đáy khớp cụm điểm ở top/side, camera có xe thật |
| pp_id5 Car | Thân xe có cấu trúc LiDAR rõ và camera nhận diện được |

| 3 box cần kiểm/sửa | Căn cứ |
|---|---|
| pp_id2 Car | Camera thấy đầu xe bên trái nhưng heading ban đầu sang phải, sửa +pi |
| pp_id7 Car | Xe bên cạnh che một phần đáng kể, bật occluded |
| pp_id9 Car | Foreground che target, bật occluded và giữ giới hạn về hình học bị che |

Đã chạy checks.py Day24 trên pre-label thật với Data-VF: 6 cờ E2 tại p10/p13/p17/p19/p21/p23. Ví dụ p10 là ứng viên kiểm đáy, không tự gọi là lỗi thật chỉ từ script. Checker bỏ sót E1 đảo 180 độ ở p3/pp_id2 vì PCA trục không có đầu–đuôi. Nhãn nhóm giữ dùng snapshot Day24, không truy cập gold Coach.
