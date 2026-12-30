# Mô hình ngoại tuyến

manifest.json khóa phiên bản và SHA-256 của các tệp ONNX CPU. setup.sh dùng tools/fetch_models.py để đặt chúng trong cache/hub. Thư mục cache không được đưa vào Git. Không tải lên kho các trọng số hay giọng riêng. Để tạo lời, chạy từ thư mục gốc với `source config/env.sh` trước khi dùng `"$PY"`. Cấu hình này tắt tải tự động trong lúc dựng và giới hạn việc tìm mô hình vào kho cục bộ.
