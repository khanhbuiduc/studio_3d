---
name: studio-sound-design
description: Chọn hoặc tổng hợp hiệu ứng, nhạc nền và phối tiếng cho phim Studio 3D. Dùng kỹ năng voice cho tạo thoại mới.
---

# Thiết kế âm thanh

Đọc assets/README.md và engine/editing/compose.py. Thư viện dùng WAV mono 48 kHz. Đặt music một lần ở cấp phim, đặt effects dạng cặp [giây từ đầu shot, tên hiệu ứng]. Không chuyển mốc giây toàn phim trực tiếp sang offset của từng shot.

Căn tiếng chân theo khung chạm sàn và tiếng vật rơi theo khung va chạm. Giữ khoảng lặng ở cú đổi cảm xúc nếu lời đủ sức dẫn. Hiệu ứng dài có thể kéo qua cảnh kế tiếp. Khi cần tắt nhạc cục bộ hoặc giảm nhạc dưới thoại, tạo đường gain theo thời gian trong bản phối riêng vì JSON cơ bản chỉ lặp một bản nhạc.

Thêm mẫu gốc bằng tools/soundbank.py hoặc tệp có quyền tái sử dụng trong assets/sfx và assets/music. Nghe riêng lời và bản phối trên loa nhỏ. So chiều dài mix.wav với tổng frames/fps, kiểm tra mẫu hữu hạn, không bị cắt đỉnh. Khi giao bản phối nhiều lớp, giữ cùng điểm bắt đầu như V4/render/Thoai.wav, Nhac.wav và Hieu-ung.wav.
