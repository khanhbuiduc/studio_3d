# Dựng một đoạn ngắn

Chạy ở thư mục gốc sau khi cài đặt. Đặt tên mới bằng chữ cái không dấu, số, gạch nối hoặc gạch dưới.

```bash
./studio new tap-01
./studio assets
# Sửa projects/tap-01/story.json
./studio validate tap-01
./studio scene tap-01 --no-voice
./studio render tap-01
```

Mỗi lần chạy tạo thư mục mới trong .work và in đường dẫn. Mở scene.blend để chỉnh bằng tay. Thoại, nhạc và phụ đề được ghép ở bước xuất MP4, không nằm trong tệp 3D. Giữ kết quả muốn phát hành ở projects/tap-01, vì .work không đồng bộ Git. Dựng từ JSON luôn tạo cảnh mới. Không áp dụng thay đổi bằng tay trong tệp Blender của lần chạy trước.

## Định dạng

Xem [ví dụ đủ hai cảnh](welcome/story.json). Mỗi mục trong shots là một lần cắt. fps chọn 15 hoặc 30, chiều rộng width chọn 270, 540, 720 hoặc 1080. Tỷ lệ 9:16. Bản MP4 luôn 30 fps, lặp khung khi hoạt hình 15 fps. Thời lượng bằng tổng frames chia fps.

- set là mã bối cảnh. camera, to và target dùng tọa độ [X,Y,Z]. Máy đi từ camera đến to và luôn nhìn vào target. Trục Z hướng lên. Nhân vật mặc định quay về phía Y âm.
- actors là danh sách đối tượng. Dùng id, motion, at và tùy chọn to để di chuyển. yaw tính theo độ, mood từ -1 buồn tới 1 vui. Có thể dùng cùng nhân vật nhiều lần.
- text là một dòng chữ ngắn, hiển thị suốt cảnh. Nếu có voice, trường text cũng là câu được đọc bằng giọng có tên tương ứng. Dùng --no-voice để thử hình khi cài --core. Giọng dài hơn thời lượng cảnh sẽ dừng trước khi render. Tăng frames hoặc rút ngắn câu.
- music là mã nhạc nền lặp, có thể bỏ. effects chứa các cặp [giây tính từ đầu cảnh, mã tiếng động]. Âm thanh dài quá cuối phim sẽ bị cắt.
- Chạy thử ở 270 hoặc 540 trước. Nếu cần giao tiếp sát, thay đổi tư thế giữa cảnh hay hoạt hình môi, tiếp tục chỉnh Blender hoặc mã Python. Bộ dựng này hỗ trợ một tư thế chính và một đường di chuyển cho mỗi nhân vật trong mỗi cảnh.
