---
name: studio-cinematography
description: Thiết kế bố cục 9:16, đường máy, trục nhìn và nhịp cắt phim hoạt hình Studio 3D.
---

# Góc máy phim dọc

Tham khảo projects/welcome/story.json. Mỗi shot có camera và target theo trục XYZ, trường to cấp shot là vị trí máy cuối, to trong actors là điểm đến nhân vật. Máy mặc định 36 mm. Tọa độ trong JSON luôn là cục bộ, engine/rendering/shot.py tự dời từng bối cảnh theo trục X.

Vẽ trục nối hai nhân vật và duy trì hướng nhìn ở góc đối đáp. Tìm điểm nhấn của lời kể, đặt cận mặt ở lúc phản ứng thay vì lúc khán giả đang cần thấy hành động tay. Tránh đường máy đi xuyên target, cửa, tường hoặc đạo cụ. Giữ chủ thể quan trọng xa vị trí chữ ở 76% chiều cao. Kiểm tra đầu, giữa và cuối đường máy ở chiều rộng 270 hoặc 540.

Nếu phải thay tiêu cự hoặc lấy nét theo thời gian, chỉnh camera Blender trên bản riêng. Dựng lại từ JSON không đọc các chỉnh sửa tay. Bàn giao danh sách các cú cắt, điểm nhìn và thay đổi cần thiết trong JSON hoặc tệp .blend.
