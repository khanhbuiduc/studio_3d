---
name: studio-character-design
description: Thiết kế, tái sử dụng và biến thể nhân vật hoạt hình khối cho bộ xương Studio 3D. Dùng khi yêu cầu xoay quanh tạo hình hoặc tính nhất quán.
---

# Thiết kế nhân vật

## Chọn nhân vật

Đọc assets/library.json, chọn category characters. Dùng File → Append → Collection hoặc hàm append trong engine/blender/library.py. Nhân vật gốc quay về Y âm. Giữ các thuộc tính studio_id, face_part và tên Blink để biểu cảm còn hoạt động. Bộ xương có Spine, Head và các cặp Arm, Elbow, Leg với hậu tố .L và .R.

## Làm biến thể

Tạo bản sao cục bộ trong projects của tập. Giữ một đặc điểm dễ nhận ra ở kích thước điện thoại như lọn tóc, màu tay áo hoặc phụ kiện. Khi đổi dáng, kiểm tra điểm đặt khuỷu tay và gót chân. Các hình khối được gắn theo xương nên không áp dụng biến dạng mềm lên toàn nhân vật.

Muốn đưa vào thư viện, lưu collection mới trong assets/characters, thêm mã mới vào assets/library.json kèm tên collection và số object thật. Không ghi đè nhân vật gốc trừ khi người dùng yêu cầu. Kiểm tra góc chính diện, nghiêng và ba phần tư, rồi chạy tests/library_blender.py theo README. tools/library.py trích lại các mẫu V3, có thể ghi đè biến thể nếu dùng cùng mã.
