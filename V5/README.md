# Aurelia · Born From Code

[Phim 60 giây](final/Aurelia-Born-From-Code.mp4) · [Bản thử 10 giây](previews/Aurelia-10s.mp4) · [Blender](character/Aurelia.blend) · [Nhạc Orbit](audio/Orbit.flac)

![Aurelia](final/cover.jpg)

## Dựng lại trên Ubuntu x86-64

Từ gốc kho, cài g++ và fonts-dejavu-core nếu thiếu. Chạy bash setup.sh --core để chuẩn bị Python, Blender và FFmpeg. Không cần mô hình giọng nói. Dùng bản sao nếu đã chỉnh tay vì prepare ghi lại mô hình, nhạc và ảnh. Các lệnh dựng ghi đè video cùng tên.

```bash
bash V5/run.sh prepare
bash V5/run.sh test
for i in {1..8}; do bash V5/run.sh "$i" || break; done
bash V5/run.sh master
```

Dùng bash V5/run.sh all để chạy liền mạch. Khi chỉnh nhân vật hoặc view.cpp, chạy lại prepare trước các cảnh liên quan. Khi chỉ chỉnh máy quay trong movie.py, dựng lại cảnh tương ứng và master. Kiểm tra ảnh contact.jpg ở các điểm cắt. Cần đủ 8 đoạn, đúng tên, tốc độ 30 fps, khung 1920 × 1080, âm thanh stereo. Bộ dựng dùng 4 tiến trình Linux và thư mục tạm .work/v5, tránh chạy đồng thời hai lần prepare.

## Các cảnh

| Giây | Tệp trong segments | Thay đổi |
|---|---|---|
| 0–5 | 01-Genesis.mp4 | Quét mô hình từ chân lên |
| 5–13 | 02-Silhouette.mp4 | Lưới váy xếp nếp |
| 13–21 | 03-Porcelain.mp4 | Vật liệu và màu trang phục |
| 21–28 | 04-Copper.mp4 | Tóc đồng |
| 28–36 | 05-Filigree.mp4 | Thêu sao, dây vàng |
| 36–43 | 06-Awakening.mp4 | Khôi phục màu mắt từ lớp tối |
| 43–49 | 07-Kinetics.mp4 | Chuyển động và lớp màu minh hoạ |
| 49–60 | 08-Aurelia.mp4 | Sân khấu hoàng hôn |

## Nguồn

- scripts/sculpt.py tạo hình học tham số trong Blender và xuất cùng dữ liệu đỉnh cho scripts/view.cpp. Tệp blend chứa hình học tĩnh. Chỉnh tay trong Blender sẽ không tự đi vào phim.
- scripts/view.cpp chiếu tam giác trên CPU, tô sáng theo pháp tuyến và biến đổi từng nhóm đỉnh. Tóc, váy và tay chuyển động theo hàm thời gian. Các đường khớp và màu trên váy là hiệu ứng minh hoạ. Cảnh này chưa dùng bộ xương Blender hay mô phỏng va chạm.
- scripts/movie.py điều khiển góc nhìn, lớp mã Python rút gọn để minh hoạ, hạt sáng, nhịp cắt và tiêu đề. Bản thử ghép 5 trích đoạn, mỗi đoạn 2 giây.
- scripts/score.py tổng hợp nhạc điện tử và tiếng quét từ dao động, nhiễu và bộ lọc ở 48 kHz. scripts/master.py sao chép luồng hình và mã hoá âm thanh một lần từ FLAC.
