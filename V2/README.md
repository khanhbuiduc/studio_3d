# Về kịp đón Tết · V2

Mở **render/Ve-kip-don-Tet-V2.mp4** để xem bản phối dọc 1080 × 1920, 30 fps, 15 giây. Mở **scene/Studio-V2.blend** để chỉnh hoạt hình. Giữ thư mục audio cạnh scene để Blender tìm thấy mix.wav. Bản dựng trung gian Home-V2.blend được tạo từ Python.

## Dựng cảnh
| Khung | Góc máy | Diễn biến |
|---|---|---|
| 1–94 | track | Máy lùi theo bước chạy của An |
| 95–131 | reverse | Mẹ mở rộng vòng tay |
| 132–235 | wide | An ôm mẹ, cất tiếng gọi |
| 236–301 | mother | Mẹ khép mắt |
| 302–450 | close | An ngừng khóc, mỉm cười |

Trong Blender, phím cách phát lại. Dùng nút Overlays để xem các đối tượng điều khiển khi cần. Chọn Rig trong Outliner, chuyển sang Pose Mode. Hai tay dùng Arm.L, Arm.R và Elbow.L, Elbow.R. Head điều khiển đầu. Các bộ phận giữ hình dạng khối cứng. Mắt, lông mày, môi và giọt nước mắt có keyframe riêng. Chuyển động môi dựa trên biên độ của audio/1.wav. Đây là hiệu ứng đóng mở miệng, chưa phân biệt âm vị.

Bản phim dùng Workbench, cấu hình ánh sáng paint, bóng tiếp xúc mô phỏng và chỉnh màu hậu kỳ. Bộ đèn Area trong Studio-V2.blend dành cho thử nghiệm Cycles. Chữ và hiệu ứng sáng được ghép ngoài Blender. Không cần Cycles để xuất phim.

## Chạy trên máy hiện tại
Từ thư mục V2, chạy một trong các lệnh dưới đây. Các lệnh tạo lại tệp cùng tên. Sao lưu bản sửa tay trước khi dùng build.

- `bash run.sh build` tạo lại cảnh từ Python, render rồi ghép phim và tạo tệp Studio-V2.blend.
- `bash run.sh blend` render từ Studio-V2.blend đã chỉnh và ghép phim.
- `bash run.sh finish` chỉ ghép lại 450 ảnh JPEG có sẵn cùng âm thanh và phụ đề.
- Khi thay lời trong story.json, dùng `bash run.sh voice` rồi `bash run.sh build`. Giọng mặc định Hải Đăng. Có thể đặt biến VIENEU_HOME và FFMPEG nếu đổi thư mục cài đặt.

Cần Blender 5.3, môi trường Python của VieNeu-TTS có NumPy, soundfile và Pillow, font Lato Heavy, FFmpeg có libx264. Giọng đã tạo sẵn nên chỉ cần mô hình VieNeu nếu thu lại lời.

## Phạm vi tái sử dụng
story.json chọn thứ tự góc máy, khung cắt, thời điểm phát lời, giọng và cụm phụ đề. Trường motion mô tả hành động. Đường chạy, ôm, nhịp thở và nụ cười của hai diễn viên được phối theo thời gian trong src/build.py và src/motion.py. Đây là khuôn phim 15 giây với hai diễn viên. Khi đổi hành động hoặc thời lượng cần chỉnh các hàm này. Màu chữ chạy ước lượng theo số từ. Giữ mỗi cụm ngắn gọn và tránh để lời vượt quá 15 giây.
