# Điều khiển Studio 3D qua Telegram trên macOS

Mã chạy trong thư mục riêng của LaunchAgent ở `~/Library/Application Support/MacMiniTelegramBot`. Thư mục con `Studio` chứa bản chạy Studio 3D được cài bằng Bash tại đúng vị trí. Dùng Python 3.9 trở lên cho bot, Codex CLI đã đăng nhập trên Mac, rclone từ Homebrew và tài khoản Telegram đã ghép qua `bot.py pair`. Cấu hình tên bot trong `bot.py` theo tài khoản triển khai. Token lấy từ Keychain với service `macmini_bot`. Tạo plist bằng `prepare_launch_agent.py` trong thư mục chạy.

- Nhắn “Làm phim Nam về nhà” để tạo kịch bản bằng Codex và dựng phim, hoặc dùng `/idea ten-phim nội dung` để duyệt trước khi gọi `/render ten-phim`. Dùng `/studio` để xem lệnh. Các bản dựng V1–V4 bằng `/build` cần xác nhận một lần.
- Mỗi lần dựng xong, bot kiểm tra MP4 có hình và tiếng, tải bản gốc lên Drive, đối chiếu SHA-256 và gửi liên kết vào chat riêng. `/links 4` tra cứu Drive, `/result 4` gửi lại bản Telegram. Hàng đợi SQLite thử lại khi kết nối lỗi. `/watch` chỉ xem lại phim có sẵn.
- Đặt ID thư mục Drive mà rclone được phép ghi trong tệp `drive-folder` cạnh bot. Dùng remote `studio` với phạm vi `drive.file` trong `drive.conf` mã hóa, mật khẩu cấu hình ở Keychain service `studio-telegram-rclone`. Giữ cấu hình và dữ liệu cá nhân ngoài Git.
- `/quota` báo số liệu phiên và tuần từ Codex app-server. Khi máy thức và bot chạy, kiểm tra mỗi 5 phút và báo khi còn tối đa 5% theo từng kỳ.
- Chạy `python3 -B -m unittest discover -s telegram` từ gốc kho để thử hàng đợi, quyền truy cập, tải lại và cảnh báo.
