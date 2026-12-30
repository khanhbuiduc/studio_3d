---
name: studio-animation
description: Dựng chuyển động bằng bộ xương Blender, sửa tiếp xúc và biểu cảm trong Studio 3D.
---

# Chuyển động và diễn xuất

Đọc assets/animations/poses.json và engine/blender/library.py trước khi sửa động tác. Phân biệt yaw của JSON là độ với tham số xương là radian. Tọa độ at và to điều khiển vị trí gốc, mood nằm trong khoảng -1 đến 1.

- Khi chạy, đối chiếu hướng chân chống với hướng tịnh tiến. So gót chân ở hai khung liên tiếp, điều chỉnh quãng đường hoặc tần số stride nếu trượt.
- Để ôm, chặn vị trí hai thân, xoay mặt vào nhau, đặt cánh tay ở hai độ cao. Xem cả góc chính và góc bên để phát hiện tay xuyên ngực. Preset hug chỉ điều khiển xương.
- Đổi tư thế ở điểm cắt bằng hai shot. Nếu cần chuyển động liên tục trong cùng shot, thêm keyframe chuyển tiếp trên bản sao .blend hoặc mở rộng animate, không để hai tư thế nhảy đột ngột.
- Kiểm tra Blink, lông mày và miệng ở cận cảnh. Bộ dựng JSON không phân tích âm vị, không gọi biểu cảm tĩnh là khớp môi.

Dùng `./studio scene ten-tap --no-voice` để tạo tệp chỉnh tay. Ghi lại số khung và tên xương của lỗi, sửa nguồn sinh cảnh nếu cần tái tạo nhiều lần.
