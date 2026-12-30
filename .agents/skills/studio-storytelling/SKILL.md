---
name: studio-storytelling
description: Viết hoặc sửa kịch bản phim dọc Studio 3D, chuyển ý tưởng thành các cảnh có thể dựng và lời kể đo được thời lượng.
---

# Kịch bản phim ngắn

## Chọn định dạng

Đọc projects/README.md và projects/welcome/story.json khi cần dựng tự động. Với tập mới dùng `./studio new ten-tap` rồi chỉnh story.json. Nếu người dùng chỉ muốn ý tưởng hoặc văn bản, không cần tạo tệp dựng. V4/story.tsv dùng cho bản đọc, có năm cột ngăn bằng dấu |, không thể đưa thẳng vào studio render.

## Nhịp kể

Mở bằng một hình ảnh khiến người xem muốn hiểu chuyện đang xảy ra. Ghi rõ điều nhân vật muốn, điều cản trở và một hành động ở kết phim làm thay đổi ý nghĩa hình ảnh đầu. Với quy luật giả tưởng, kiểm tra ngoại lệ trước khi đặt cú bất ngờ. Đọc lại chỉ phần hành động xem khán giả có hiểu tình huống nếu tắt tiếng.

Mỗi shot trong bộ dựng có một dòng text. Tách câu dài theo cụm nghĩa, chỉ định voice khi muốn đọc, ghi chú diễn xuất ở tệp riêng. Dùng giây thực của lời đọc cộng khoảng ngừng làm căn cứ chọn frames. Chạy `./studio validate ten-tap`, so tổng thời lượng với mục tiêu và báo điểm cần chỉnh nếu vượt.
