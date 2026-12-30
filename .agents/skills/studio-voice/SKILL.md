---
name: studio-voice
description: Tạo hoặc thay câu thoại tiếng Việt bằng preset VieNeu-TTS Studio 3D, kiểm tra tốc độ, phát âm và tính nhất quán giọng.
---

# Lồng tiếng Việt

Dùng `./studio doctor` kiểm tra mô hình. Nếu chỉ cài --core, cần bash setup.sh để thêm TTS. Không chuyển qua môi trường VieNeu ở dự án khác. Chạy `./studio speak 'Con về rồi!' .work/cau-thu.wav --voice 'Hải Đăng'` với tên tệp mới. Tham khảo ánh xạ năm vai ở V4/src/read.py. Giữ một preset xuyên suốt mỗi vai trừ khi có lý do đổi.

Đo câu đã sinh, nghe lại tên riêng, số, từ ngoại lai và khoảng nghỉ. Mô hình có thể cho thời lượng khác giữa các lần đọc. Tính số khung tối thiểu bằng làm tròn lên của thời lượng nhân fps, thêm khoảng thở trước khi cắt. Nếu lời bị dài, chọn lại cách nói hoặc tăng khung và kiểm tra tổng thời lượng. Không cắt mất âm cuối để vừa nhịp.

Khi cần âm thanh cố định, giữ WAV của lần đọc đã duyệt cùng kịch bản. JSON hiện sinh lại giọng mỗi lần render. Không đưa mẫu giọng cá nhân hoặc thông tin đăng nhập vào Git.
