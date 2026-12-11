# Các task và bản cuối cần đối chiếu · Day25

Nhóm xác nhận đã xem 18 ca ban đầu và giữ hai proposal. Sau đó AI xem 14 ca audit khác, xóa 4 box ma rõ và QC60 trên bản sau sửa. Quan sát mới có mã AI, chưa tự gán cho thành viên. Nhóm đã chốt Hold lo1/4/5/6 và Release lo2/lo3 sau khi nhận kết quả mới.

| Lô | Task dùng cho bản cuối | Cuboid | JSON cuối |
|---|---|---:|---|
| lo1 | [#68](http://localhost:8080/tasks/68) | 219 | ket-qua/lo1_fixed.json |
| lo2 | [#60](http://localhost:8080/tasks/60) | 145 | data/lo2/prelabel.json |
| lo3 | [#61](http://localhost:8080/tasks/61) | 183 | data/lo3/prelabel.json |
| lo4 | [#69](http://localhost:8080/tasks/69) | 168 | ket-qua/lo4_fixed.json |
| lo5 | [#70](http://localhost:8080/tasks/70) | 181 | ket-qua/lo5_fixed.json |
| lo6 | [#67](http://localhost:8080/tasks/67) | 192 | ket-qua/lo6_fixed.json |

T1 bản sửa: [task71](http://localhost:8080/tasks/71), 23 box, đã kiểm 10 box đầu. Task65 và các task gốc 59–64, proposal66–67 vẫn giữ để so sánh.

## QC60 trên đúng bản cuối

Mỗi dòng có frame/box_id trong JSON cuối; số pN thay đổi khi xóa box, không dùng pN của bản cũ để tìm trên bản mới. Dùng shape ID dưới đây. Ảnh phân tích chỉ giữ trong local/visual, không đẩy lên Git.

| Mẫu | Lô/frame/box | Class | Shape ID | Nhận xét AI | Mở CVAT |
|---|---|---|---:|---|---|
| Q01 | lo1 / s01f29 / p2 | Car | 8002 | OK  | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=0) |
| Q02 | lo1 / s01f29 / p6 | Car | 8006 | E6 chinh | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=0) |
| Q03 | lo1 / s01f29 / p13 | Cyclist | 8013 | E6 chinh | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=0) |
| Q04 | lo1 / s01f29 / p34 | Car | 8034 | E8 nhe | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=0) |
| Q05 | lo1 / s03f21 / p25 | Cyclist | 8102 | E8 nhe | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=2) |
| Q06 | lo1 / s03f21 / p28 | Car | 8105 | E6 chinh | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=2) |
| Q07 | lo1 / s03f49 / p4 | Cyclist | 8111 | E6 chinh | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=3) |
| Q08 | lo1 / s03f49 / p7 | Cyclist | 8114 | E8 nhe | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=3) |
| Q09 | lo1 / s05f39 / p5 | Car | 8181 | E8 nhe | [CVAT](http://localhost:8080/tasks/68/jobs/76?frame=5) |
| Q10 | lo2 / s01f05 / p6 | Car | 6749 | E8 nhe | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=0) |
| Q11 | lo2 / s01f05 / p24 | Car | 6767 | OK  | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=0) |
| Q12 | lo2 / s01f44 / p21 | Car | 6788 | E3 chinh | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=1) |
| Q13 | lo2 / s02f22 / p5 | Car | 6806 | OK  | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=2) |
| Q14 | lo2 / s03f33 / p5 | Car | 6825 | OK  | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=3) |
| Q15 | lo2 / s04f12 / p18 | Car | 6850 | OK  | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=4) |
| Q16 | lo2 / s05f28 / p18 | Cyclist | 6872 | E8 nhe | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=5) |
| Q17 | lo2 / s05f28 / p30 | Car | 6884 | OK  | [CVAT](http://localhost:8080/tasks/60/jobs/68?frame=5) |
| Q18 | lo3 / s01f33 / p9 | Cyclist | 6897 | E8 nhe | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=0) |
| Q19 | lo3 / s01f33 / p16 | Car | 6904 | E4 chinh | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=0) |
| Q20 | lo3 / s03f45 / p4 | Cyclist | 6949 | E6 chinh | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=2) |
| Q21 | lo3 / s03f45 / p12 | Car | 6957 | E6 chinh | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=2) |
| Q22 | lo3 / s04f59 / p10 | Car | 6996 | OK  | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=3) |
| Q23 | lo3 / s05f12 / p6 | Car | 7010 | E8 nhe | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=4) |
| Q24 | lo3 / s05f12 / p20 | Car | 7024 | OK  | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=4) |
| Q25 | lo3 / s05f24 / p5 | Car | 7042 | OK  | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=5) |
| Q26 | lo3 / s05f24 / p7 | Car | 7044 | OK  | [CVAT](http://localhost:8080/tasks/61/jobs/69?frame=5) |
| Q27 | lo4 / s02f06 / p1 | Car | 8220 | E6 chinh | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=0) |
| Q28 | lo4 / s02f06 / p24 | Car | 8243 | E6 chinh | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=0) |
| Q29 | lo4 / s03f52 / p20 | Car | 8298 | E6 chinh | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=2) |
| Q30 | lo4 / s03f52 / p21 | Car | 8299 | E1 nang | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=2) |
| Q31 | lo4 / s03f52 / p22 | Car | 8300 | E8 nhe | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=2) |
| Q32 | lo4 / s03f52 / p31 | Car | 8309 | OK  | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=2) |
| Q33 | lo4 / s03f52 / p32 | Car | 8310 | E6 chinh | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=2) |
| Q34 | lo4 / s04f07 / p14 | Cyclist | 8333 | E6 chinh | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=3) |
| Q35 | lo4 / s05f09 / p15 | Car | 8378 | E8 nhe | [CVAT](http://localhost:8080/tasks/69/jobs/77?frame=5) |
| Q36 | lo5 / s01f18 / p1 | Car | 8388 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=0) |
| Q37 | lo5 / s01f40 / p1 | Cyclist | 8419 | OK  | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=1) |
| Q38 | lo5 / s01f40 / p28 | Cyclist | 8446 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=1) |
| Q39 | lo5 / s01f40 / p32 | Cyclist | 8450 | E8 nhe | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=1) |
| Q40 | lo5 / s01f40 / p37 | Car | 8455 | OK  | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=1) |
| Q41 | lo5 / s02f33 / p3 | Car | 8459 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=2) |
| Q42 | lo5 / s02f33 / p18 | Pedestrian | 8474 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=2) |
| Q43 | lo5 / s04f13 / p1 | Cyclist | 8486 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=3) |
| Q44 | lo5 / s04f58 / p15 | Cyclist | 8528 | E8 nhe | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=4) |
| Q45 | lo5 / s04f58 / p19 | Car | 8532 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=4) |
| Q46 | lo5 / s05f19 / p19 | Car | 8554 | E6 chinh | [CVAT](http://localhost:8080/tasks/70/jobs/78?frame=5) |
| Q47 | lo6 / s01f43 / p6 | Car | 7814 | OK  | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q48 | lo6 / s01f43 / p15 | Cyclist | 7823 | E6 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q49 | lo6 / s01f43 / p21 | Car | 7829 | E4 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q50 | lo6 / s01f43 / p22 | Cyclist | 7830 | E8 nhe | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q51 | lo6 / s01f43 / p28 | Cyclist | 7836 | E6 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q52 | lo6 / s01f43 / p31 | Cyclist | 7839 | E8 nhe | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=0) |
| Q53 | lo6 / s01f56 / p6 | Cyclist | 7850 | E6 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=1) |
| Q54 | lo6 / s02f34 / p1 | Car | 7885 | E8 nhe | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=2) |
| Q55 | lo6 / s02f34 / p14 | Car | 7898 | E6 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=2) |
| Q56 | lo6 / s02f34 / p16 | Car | 7900 | OK  | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=2) |
| Q57 | lo6 / s04f47 / p1 | Car | 7954 | E2 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=4) |
| Q58 | lo6 / s04f47 / p12 | Car | 7965 | E6 chinh | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=4) |
| Q59 | lo6 / s05f41 / p1 | Car | 7974 | OK  | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=5) |
| Q60 | lo6 / s05f41 / p13 | Car | 7986 | E8 nhe | [CVAT](http://localhost:8080/tasks/67/jobs/75?frame=5) |

Audit đã dùng 32/40 lượt, còn 8. QC60 tách riêng. Xem [quyết định T1–T6 nhóm đã chốt](decision.md) và [phiếu lỗi](model_defect_report.md). Chưa có đáp án Coach hoặc phản biện. Không coi nhãn đã sạch khi vẫn còn phát hiện QC chưa sửa.
