---
name: studio-video-editing
description: Render, ghép video, kiểm tra phụ đề, thời lượng và phục hồi ảnh lỗi bằng Blender và FFmpeg trong Studio 3D.
---

# Dựng và kiểm tra phim

Với dự án JSON, chạy `./studio validate ten-tap`, sau đó `./studio render ten-tap`. Khi dựng thử hình dùng --no-voice. Nhớ lưu đường dẫn .work in bởi CLI. Nếu làm trên V1–V4, dùng lệnh riêng trong README gốc. Không dùng mốc thời gian của V3 để đo tập mới.

Xem các khung hai bên mỗi điểm cắt. Chữ phải còn rõ và không che mắt, miệng hoặc đạo cụ. Dùng `source config/env.sh` rồi `ffprobe -v error -show_entries stream=duration,nb_frames,width,height -of compact FILE.mp4`. Bộ dựng JSON xuất 30 fps nên số khung đích là tổng frames nhân 30 chia fps. Phân biệt khung chuyển động gốc với khung lặp.

Khi V3 bị ngắt, kiểm tra `bash V3/check.sh --pixels`. Chỉ dùng --repair-frames cho ảnh hỏng, không dùng để cập nhật các ảnh còn hợp lệ nhưng đã thay diễn xuất. Ghép lại đoạn thay đổi, nối bằng đường tiếng liên tục và kiểm tra lại bằng --decode. Ghi rõ lỗi hình hoặc tiếng còn tồn tại.
