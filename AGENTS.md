# Quy tắc làm việc với Studio 3D

Thư mục gốc của kho này là `studio 3d/`. Lưu mọi tệp dự án trong kho. Có thể điều chỉnh bố cục thư mục khi cần.

## Google Drive

- Lấy thư mục đích bằng `git config --local --get studio.driveFolder`. Chỉ lưu liên kết trong cấu hình Git cục bộ, không đưa vào kho công khai. Trước khi tải, kiểm tra đường dẫn và nội dung để tránh tạo bản trùng.
- Mỗi khi xuất xong và kiểm tra một video, kể cả từng phân đoạn và bản ghép hoàn chỉnh, đồng bộ tệp đó lên Google Drive.
- Giữ đường dẫn tương đối theo phiên bản trong thư mục Drive của dự án. Kiểm tra tệp trên Drive sau khi tải lên. Giữ nguyên quyền chia sẻ.
- Nếu chưa có kết nối hoặc chưa xác định được thư mục đích, giữ bản trên máy và báo rõ các video chưa đồng bộ. Tiếp tục đồng bộ Git độc lập.

## GitHub

- Ngay sau khi hoàn thành mỗi giai đoạn, kiểm tra thay đổi, commit và push lên nhánh làm việc của `origin` tại https://github.com/khanhbuiduc/studio_3d.git. Không chờ đến cuối dự án. Áp dụng cả khi hoàn thành một phân đoạn riêng.
- Chỉ đưa vào commit các tệp thuộc giai đoạn đó. Tôn trọng `.gitignore` và `.gitattributes`. Không đưa thông tin đăng nhập, khóa hoặc token vào kho.
- Xác minh mã commit trên nhánh đích khớp với commit vừa push. Nếu không có thay đổi, kiểm tra trạng thái đồng bộ thay vì tạo commit rỗng.
- Nếu push thất bại, giữ commit trên máy và báo rõ phần chưa đồng bộ. Không dùng force push để xử lý xung đột.
