---
name: music-sync
description: Đồng bộ nhịp, chuyển cảnh và hiệu ứng âm thanh trong quy trình Studio 3D V5.
---

# Nhạc và nhịp dựng

Ở 120 BPM mỗi nhịp bằng 15 hình. Khi đổi cuts trong movie.py cập nhật mốc air trong score.py và thời lượng trong master.py. Giữ 48 kHz, đối chiếu 1600 mẫu mỗi hình. Ghép từ Orbit.flac một lần để bỏ khoảng đệm AAC.

Nguồn ở V5/scripts. Khi thay đổi hình học hoặc bộ dựng, chạy bash V5/run.sh prepare rồi kiểm tra bằng bash V5/run.sh test. Sao lưu chỉnh sửa thủ công trong tệp Blender trước khi tái tạo.
