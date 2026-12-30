# Tài nguyên Studio 3D

Chạy `./studio assets` từ gốc để xem mã có thể dùng trong story.json. Tệp library.json ghi tên, đường dẫn, số đối tượng và loại tài nguyên. Mỗi tệp .blend ở đây là thư viện Collection dùng qua **File → Append → Collection** trong Blender, hoặc thêm cả thư mục assets làm Asset Library. Chọn Append để tạo bản sao độc lập. Các bộ sưu tập này không chứa phim, máy quay hay timeline riêng.

| Nhóm | Mã |
|---|---|
| Nhân vật | an, nam, mother, courier, doctor, memory |
| Ngoại cảnh | city, beach, park, rain |
| Nội cảnh | home, kitchen, bedroom, shop, door, class, bath, ward, corridor |
| Cảnh chèn | calendar |
| Động tác | idle, run, hug, reach, cheer, hold, sit, wave, wipe |
| Nhạc | home, remember |
| Tiếng động | tick, coin, heartbeat, step, doorbell, magic |

Các động tác là thông số điều khiển bộ xương ở animations/poses.json, đơn vị radian. Không tự dò va chạm. Cần đặt vị trí hai nhân vật khi ôm, thêm ghế cho tư thế ngồi, kiểm tra độ cao tay và mắt. Phông rain và calendar cần ghép thêm hạt mưa hoặc chữ ngày tháng khi dùng cho tập mới. Các hiệu ứng hậu kỳ riêng của V3 ở V3/src/film.py.

Nhân vật và bối cảnh trích từ V3, đã bỏ keyframe gốc. Chạy `source config/env.sh` rồi `blender -b --factory-startup -noaudio --python-exit-code 1 -P tools/library.py` để trích lại nếu sửa V3. Lệnh ghi lại tệp thư viện, hãy lưu phiên bản sửa tay trước đó. Âm thanh tổng hợp nội bộ ở 48 kHz, mono. Chạy `"$PY" tools/soundbank.py` để tạo lại các mẫu âm thanh. Font Lato dùng giấy phép riêng trong fonts.
