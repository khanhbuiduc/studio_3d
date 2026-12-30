---
name: character-rigging
description: Đặt trục vai, cổ và nhóm chuyển động V5 trong quy trình Studio 3D V5.
---

# Điều khiển nhân vật

Đối chiếu part ở sculpt.py với p trong view.cpp. Thân 0, váy 1, đầu 2, mắt 3, tay 4 và 5, tóc dài 6. Cổ xoay quanh z 5.62, vai quanh z 5.24. Khi đổi tỷ lệ hãy sửa cả điểm xoay và đường minh hoạ trong movie.py. Đây là chuyển động theo nhóm đỉnh, chưa có armature cho bản Blender.

Nguồn ở V5/scripts. Khi thay đổi hình học hoặc bộ dựng, chạy bash V5/run.sh prepare rồi kiểm tra bằng bash V5/run.sh test. Sao lưu chỉnh sửa thủ công trong tệp Blender trước khi tái tạo.
