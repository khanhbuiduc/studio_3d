# Đơn hàng trễ mười năm

**Bản duyệt kịch bản 94 giây.** V4 đang ở giai đoạn tiền kỳ. Mở render/Duyet-kich-ban.html trong trình duyệt, bấm vào cảnh để nghe, chọn Lặp cảnh để tập trung vào một đoạn. Không cần mạng hay dịch vụ đọc giọng khi nghe. Nếu xem trên điện thoại, dùng render/Doc-thu-V4.mp4. Phim này trình bày thẻ chữ và bản phối thử.

## Biên tập

Mở Doc-thu-V4.blend bằng Blender 5.3. Giữ nguyên vị trí thư mục render. Ba kênh dưới cùng chứa nhạc, hiệu ứng và thoại. Các kênh trên là nền và thẻ chữ. Nhấn phím cách để phát từ đầu. Có 27 dấu mốc cảnh. Khi chuyển sang làm hình, giữ lại ba kênh tiếng và tạo một bản sao dự án riêng.

- Kich-ban-V4.md là bản đọc đầy đủ kèm chỉ dẫn diễn xuất và đạo cụ.
- render/Canh-quay.csv liệt kê 27 cảnh, số khung tính từ 1, gồm cả khung đầu lẫn khung cuối.
- render/V4.srt là phụ đề thời gian dự kiến. Mốc được chia theo số từ của mỗi câu.
- render/Doc-thu-V4.wav là bản phối thử. Thoai.wav, Nhac.wav và Hieu-ung.wav có cùng điểm bắt đầu, 48 kHz, mono.
- Vai Nam nhỏ dùng giọng nữ Trúc Ly đọc lời ghi trên giấy. Đây là giọng giữ chỗ để duyệt nhịp.

## Cách cập nhật

Mỗi dòng story.tsv có năm cột phân cách bằng ký tự | gồm giây bắt đầu, vai, lời nói, hành động, âm thanh. Tệp đang sử dụng cấu trúc bảy phần riêng của tập này. Khi thay thời gian, cập nhật các mốc phần, hiệu ứng và tổng thời lượng trong src/prepare.py, src/timeline.py và src/player.html tương ứng. Không thay đổi tên vai khi chưa thêm giọng vào src/read.py.

Chạy từ V4 trên máy hiện tại. Lưu một bản sao riêng của các chỉnh sửa thủ công trước khi chạy vì các tệp cùng tên sẽ được tạo lại.

- `bash run.sh voice` cập nhật các câu đã đổi bằng VieNeu-TTS rồi tạo lại bản duyệt.
- `bash run.sh` giữ nguyên lời đã thu, dựng lại các bản duyệt và tệp Blender.
- `node src/test-player.js` kiểm tra chọn cảnh, tìm vị trí, tốc độ và lặp bằng mô phỏng. Kiểm tra này không đo giao diện trên trình duyệt thực.

Chạy bash setup.sh ở gốc kho. env.sh nạp cấu hình chung từ config. Mã dùng Node, Blender, FFmpeg, Lato, Python có scipy, numpy, soundfile và Pillow.
