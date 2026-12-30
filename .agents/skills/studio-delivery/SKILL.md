---
name: studio-delivery
description: Bàn giao phiên bản Studio 3D theo AGENTS.md khi người dùng yêu cầu đồng bộ hoặc hoàn thành giai đoạn. Không dùng để tự cấp quyền truy cập.
---

# Bàn giao Studio 3D

Đọc AGENTS.md hiện tại để xác định phạm vi và quyền đồng bộ. Tách kiểm tra cục bộ, Git và Drive. Không coi tệp tạm trong .work là bản phát hành. Chuyển bản đã duyệt vào đường dẫn dự án ổn định và xác minh nó mở được.

Trên Git, xem diff, kiểm tra MP4 hoặc ZIP đã được LFS quản lý. Không đưa mô hình, đường dẫn Drive, mã truy cập, cache hay thay đổi không liên quan vào commit. Đối chiếu HEAD với nhánh đích sau push.

Trên Drive, lấy thư mục bằng cấu hình cục bộ. Liệt kê đích trước khi tạo hoặc tải. So đường dẫn, tên, kích thước và mã băm với bản máy. Nếu tên trùng nhưng nội dung khác, chỉ thay khi đã có chỉ dẫn rõ ràng, nếu không giữ cả hai bằng tên phiên bản khác. Khi công cụ từ chối tệp quá lớn, giữ bản gốc và phân biệt rõ mọi bản nén thêm. Xác minh lại sau mỗi lần ghi, tránh tải lại khi kết quả chưa rõ. Nếu thiếu quyền, dừng riêng bước đó và báo tệp chờ.
