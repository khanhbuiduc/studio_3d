# Studio 3D

Dự án phim hoạt hình dọc dùng Blender, Python và VieNeu-TTS. Dùng Git LFS khi tải kho để nhận đủ phim và các gói ZIP.

```bash
git lfs install
git clone https://github.com/khanhbuiduc/studio_3d.git
cd studio_3d
git lfs pull
```

Mở [Studio.html](Studio.html) trên máy sau khi tải để xem và chuyển giữa các phần.

| Phiên bản | Nội dung |
|---|---|
| V1 | Về kịp đón Tết, bản thử 15 giây ở thư mục gốc |
| [V2](V2/README.md) | Bản Full HD với bộ xương nhân vật |
| [V3](V3/README.md) | Người cuối cùng bạn ôm, 7 phần, 110 giây |
| [V4](V4/README.md) | Đơn hàng trễ mười năm, kịch bản và bản đọc thử 94 giây |

Ảnh trung gian và thư mục kiểm tra được tạo lại khi dựng. Các tệp env.sh sử dụng đường dẫn cài đặt trên máy dựng ban đầu.

## V1 · Về kịp đón Tết

Phim thử nghiệm 15 giây, 576 × 1024, 30 hình/giây. Mở `render/Ve-kip-don-Tet.mp4` để xem bản phối. Mở `scene/Home.blend` để chỉnh cảnh và chuyển động. Trong Blender, chọn góc nhìn camera và chế độ Solid với màu Object. Âm thanh, chỉnh màu và chữ được ghép riêng sau khi render.

| Khung hình | Nội dung |
|---|---|
| 1–120 | An chạy vào phòng |
| 121–285 | Hai mẹ con ôm nhau |
| 286–450 | Máy tiến gần giọt nước mắt |

## Dựng lại trên máy này

Chạy từ thư mục studio 3d. Các lệnh dưới đây ghi lại các tệp cùng tên. Lưu bản sao riêng nếu đã sửa tay.

```bash
V="$HOME/Documents/money-faming/VieNeu-TTS"
# Tuỳ chọn tạo lại lời kể
PYTHONPATH="$V/src" HF_HUB_OFFLINE=1 "$V/.venv/bin/python" src/voice.py
# Dựng lại từ mã nguồn với Blender 5.3 và render toàn bộ
bash src/render.sh
# Ghép nhạc, lời và chữ bằng Pillow, NumPy, SoundFile và FFmpeg
"$V/.venv/bin/python" src/finish.py
```

Nếu sửa trực tiếp tệp Blender, thay lệnh bash src/render.sh bằng `blender -b scene/Home.blend -o "$PWD/frames/" -F PNG -a`. Có thể đặt biến FFMPEG để chọn chương trình mã hóa khác.

Lời thoại ở src/voice.py. Khi thay lời cần cập nhật nội dung và mốc phụ đề ở src/finish.py. Giọng đọc Hải Đăng được dùng cho cả lời kể và lời nhân vật. Chuyển động dùng keyframe trực tiếp trên các nhóm đối tượng. Chưa có đồng bộ khẩu hình.
