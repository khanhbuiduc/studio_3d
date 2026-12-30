---
name: procedural-modeling
description: Dựng bề mặt và nếp váy từ hàm tham số trong quy trình Studio 3D V5.
---

# Lưới tham số

Sửa grid, skirt hoặc tube trong sculpt.py. Dải vải kề nhau phải dùng chung giá trị t ở biên và cùng số mẫu góc để tránh hé nền. Giữ thứ tự part, col, n, k trước dữ liệu XYZ float32. Kiểm tra đường viền ở giây 29.

Nguồn ở V5/scripts. Khi thay đổi hình học hoặc bộ dựng, chạy bash V5/run.sh prepare rồi kiểm tra bằng bash V5/run.sh test. Sao lưu chỉnh sửa thủ công trong tệp Blender trước khi tái tạo.
