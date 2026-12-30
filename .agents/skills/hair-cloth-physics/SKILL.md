---
name: hair-cloth-physics
description: Điều chỉnh độ trễ, biên độ gió và độ rủ trong quy trình Studio 3D V5.
---

# Chuyển động tóc và váy

Trong view.cpp tăng biên độ theo khoảng cách đến gốc bằng sat. Giữ chân tóc và cạp váy cố định. Kiểm tra cả chu kỳ tại giây 44 đến 47, nhất là vùng khuỷu tay. Công thức dao động không giải va chạm, giảm biên độ nếu các lớp cắt nhau.

Nguồn ở V5/scripts. Khi thay đổi hình học hoặc bộ dựng, chạy bash V5/run.sh prepare rồi kiểm tra bằng bash V5/run.sh test. Sao lưu chỉnh sửa thủ công trong tệp Blender trước khi tái tạo.
