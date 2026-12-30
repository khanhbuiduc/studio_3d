# Người cuối cùng bạn ôm

Phim dọc 110 giây, 1080 × 1920, H.264, 30 fps, âm thanh stereo AAC 48 kHz. Nhân vật được dựng trong Blender ở 15 hình/giây. Chữ, tuyết, mưa và hiệu ứng phép thuật được xử lý ở 30 hình/giây. Giọng kể Hải Đăng của VieNeu-TTS dùng cho cả lời dẫn và câu gọi mẹ. Phụ đề chạy từ theo ước lượng thời lượng cụm, chưa căn từng âm tiết. Lời thoại không có đồng bộ khẩu hình chi tiết.

## Xem và chỉnh sửa

- **render/Nguoi-cuoi-cung-ban-om-V3.mp4** là bản đầy đủ có chữ. Tệp **Loi-ke.srt** dùng để biên tập, tránh bật thêm phụ đề khi xem MP4 đã có chữ.
- **parts/01.mp4** đến **parts/07.mp4** là bảy phần có tiếng. **Kich-ban.md** có thời điểm, lời và hành động.
- **scene/Part-01.blend** đến **scene/Part-07.blend** là các cảnh Blender. Mỗi cảnh giữ số khung toàn phim. Nhấn phím cách để xem hoạt hình. Cảnh Clean.blend dùng để trộn hình mẹ với căn phòng và thành phố. Âm thanh và hiệu ứng hậu kỳ nằm ngoài Blender.
- **audio/score.wav** là bản phối cả phim. Tệp WAV mang tên số giây là lời gốc, ba tệp count là ba tiếng đếm. Hai lượt đếm dùng ba tệp này thay cho hai câu gốc.
- **review/verification.json** lưu số khung và thời lượng khi kiểm tra bằng FFprobe. Tệp ảnh trong review chỉ để duyệt cảnh.

## Dựng lại

Chạy từ thư mục V3 bằng Bash trên máy này. Các lệnh xuất lại ghi đè bản cùng tên. Lưu bản sao nếu đã sửa tay. Các đường dẫn VieNeu và FFmpeg đặt trong env.sh.

1. Mở môi trường bằng `source env.sh`. Giữ nguyên bộ WAV để dựng lại đúng bản phối. Khi đổi lời, chỉnh story.txt và chạy `"$PY" src/voice.py`, `"$PY" src/count.py`.
2. Chạy `"$PY" src/sound.py` và `"$PY" src/export.py` để dựng âm thanh, kịch bản và phụ đề.
3. Dùng `bash src/run.sh 1 2 3 4 5 6 7` để tạo lại cảnh từ mã và render. Lệnh này thay thế bản Blender đã biên tập tay. Nếu chỉ thiếu ảnh, dùng `bash src/resume.sh 1 2 3 4 5 6 7`. Sau đó dùng `bash src/clean.sh` cho lớp nền. Lệnh clean tiếp tục từ ảnh còn thiếu, hãy dùng thư mục clean mới nếu đã đổi máy quay phần 7.
4. Chạy `"$PY" src/film.py 1 2 3 4 5 6 7` để xuất bảy phần. Có thể truyền số của một phần riêng. Sau đó chạy `bash src/join.sh` và `"$PY" src/check.py`. Bản ghép sử dụng đường tiếng liên tục của cả phim để tránh ngắt âm ở sáu điểm nối.

## Cấu trúc mã

src/build.sh ghép các khối Python theo thứ tự trước khi mở Blender. Sửa cảnh ở common.py, chuyển động và máy quay ở runanim.py, trang phục ở setup.py, body.py và access.py. movie.py là tệp tạo tự động. Chuyển động có thể sửa bằng Pose Mode trên Rig trong mỗi cảnh. V3 vẫn dùng mốc diễn xuất cố định trong mã. Đổi story.txt chỉ đổi lời.

## Kiểm tra và phục hồi

Từ thư mục V3, dùng các lệnh sau. Kết quả chi tiết nằm trong review/audit.json. Kiểm tra MP4 yêu cầu FFprobe nằm cạnh FFmpeg như cấu hình của máy.

- `bash check.sh` kiểm tra tệp phim, thời lượng, số khung, độ phân giải, tệp âm thanh, tệp Blender và cấu trúc ảnh JPEG. Tệp Blender được kiểm tra hiện diện và kích thước.
- `bash check.sh --pixels --decode` đọc từng ảnh JPEG và giải mã toàn bộ hình, tiếng của bảy đoạn cùng hai phim đã ghép. Việc kiểm tra này có thể mất hơn một phút trên CPU.
- `bash check.sh --pixels --repair-frames` chỉ dựng lại các ảnh thiếu hoặc lỗi từ tệp Blender. Ảnh hỏng được sao lưu ở review/repair-*. Các ảnh đã sửa cần ghép lại bằng src/film.py cho những phần liên quan, sau đó chạy src/join.sh và src/mobile.sh.
- `bash check.sh --outputs-only` bỏ qua bộ ảnh trung gian khi kiểm tra thư mục làm việc chỉ còn các đầu ra, âm thanh và cảnh.
- `source env.sh` rồi `"$PY" src/test_repair.py` kiểm thử phục hồi bằng bản sao cô lập, không sửa ảnh đang dùng.

Tệp V3-studio.zip là gói nguồn và âm thanh. Tệp này không chứa phim xuất, 1.650 ảnh gốc và 135 ảnh nền. Để dựng lại từ gói nguồn đã giải nén, tạo các thư mục frames, parts, review, clean nếu chưa có, rồi chạy src/resume.sh, src/clean.sh, src/film.py, src/join.sh và src/mobile.sh theo hướng dẫn trên.

Trên bản giải nén mới, chạy `bash rebuild.sh` để thực hiện toàn bộ chuỗi từ các tệp Blender có sẵn. Lệnh cũng dùng lại ảnh còn tồn tại ở đầu mỗi phần. Nếu thay đổi tệp Blender, hãy đưa các ảnh cũ của phần tương ứng sang thư mục dự phòng trước khi dựng.
