---
name: anime-shading
description: Cân màu da, vải và ánh viền theo pháp tuyến trong quy trình Studio 3D V5.
---

# Chất liệu anime

Giữ chỉ số colors trong sculpt.py khớp palette trong view.cpp. Mặt và vải dùng light, riêng tròng mắt giữ màu gốc. Đổi dải lum trước khi tăng rim. So vùng sáng ở giây 25 và 56, giữ chi tiết trên áo trắng.

Nguồn ở V5/scripts. Khi thay đổi hình học hoặc bộ dựng, chạy bash V5/run.sh prepare rồi kiểm tra bằng bash V5/run.sh test. Sao lưu chỉnh sửa thủ công trong tệp Blender trước khi tái tạo.
