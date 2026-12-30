# Studio 3D

Phim dọc bằng Blender 5.3 và Python, giọng tiếng Việt chạy trên CPU. Mở [Studio.html](Studio.html) bằng trình duyệt trên máy sau khi tải đủ video.

## Cài mới

Mục tiêu là Ubuntu 24.04 x86-64 có Bash, Git, curl, chứng chỉ HTTPS, Python 3.12 và thư viện đồ họa Mesa/OpenGL. Trên Windows có thể thử Ubuntu qua WSL2. Đã thử trên macOS Apple Silicon. Chưa kiểm thử Windows gốc. Nên để trống 12 GB cho ứng dụng, mô hình, Git LFS và bản dựng. Cần mạng khi cài lần đầu. Không cần cài riêng VieNeu, Blender hay FFmpeg.

```bash
git clone https://github.com/khanhbuiduc/studio_3d.git
cd studio_3d
bash setup.sh
```

### macOS Apple Silicon

Dùng Terminal trên Mac có Xcode Command Line Tools và Homebrew. Trong thư mục kho, chạy các lệnh sau.

```bash
brew install uv git-lfs ffmpeg
bash setup.sh
bash verify.sh
./studio render welcome
open Studio.html
```

Blender 5.3.0 arm64 được cài riêng ở `.runtime/Blender.app`. Chạy trong phiên đăng nhập có quyền dùng Metal. Video thử nằm ở `.work/welcome-*/preview.mp4`. Trang Studio.html mở thư viện phim đi kèm.

### Ubuntu

Khi máy thiếu gói nền, cài bằng trình quản lý gói của hệ điều hành trước khi chạy. Trên Ubuntu 24.04 có thể dùng `sudo apt install git curl ca-certificates python3 libgl1 libegl1 libgl1-mesa-dri libx11-6 libxi6 libxrender1 libxfixes3 libxkbcommon0 libsm6 libxrandr2 libxxf86vm1 libwayland-client0 libpulse0`. Script không tự chạy sudo.

- `bash setup.sh --core` cài bộ dựng dùng lời có sẵn, bỏ qua mô hình TTS.
- `bash setup.sh --skip-media` không chạy Git LFS pull. Để tránh tải phim ngay từ đầu, dùng `GIT_LFS_SKIP_SMUDGE=1 git clone ...`. Khi cần phim, chạy lại setup.sh không có cờ này.
- `bash setup.sh --system-blender` bỏ qua tải Blender khi máy đã có Blender 5.3 trong PATH. Bản nội bộ nếu đã có vẫn được ưu tiên.
- Khi gặp gián đoạn, chạy lại setup.sh. Các gói đã cài và tệp mô hình còn nguyên được dùng lại. Khởi tạo môi trường mới khi đổi vị trí thư mục, không sao chép .venv sang máy khác.

## Thử giọng Việt ngoại tuyến

```bash
source config/env.sh
"$PY" tools/doctor.py
"$PY" engine/tts/speak.py 'Mẹ ơi, con về rồi!' .work/loi-chao.wav --voice 'Hải Đăng'
```

## Các tập

| Phiên bản | Nội dung | Dựng từ thư mục gốc |
|---|---|---|
| V1 | Về kịp đón Tết, thử 15 giây | `bash run.sh build` |
| [V2](V2/README.md) | Bản Full HD với bộ xương | `bash V2/run.sh build` |
| [V3](V3/README.md) | Người cuối cùng bạn ôm, 7 phần, 110 giây | `bash V3/rebuild.sh` |
| [V4](V4/README.md) | Đơn hàng trễ mười năm, bản đọc 94 giây | `bash V4/run.sh` |

Các lệnh dựng từng tập có thể ghi lại kết quả cùng tên. Sao lưu thay đổi tay trước khi dựng. Chạy `bash V3/check.sh --outputs-only` để kiểm tra bản phát hành có sẵn mà không dựng lại. Các ZIP phiên bản cũ là ảnh chụp tại thời điểm sản xuất, hãy dùng mã nguồn hiện tại của kho cho cài đặt mới.

## Thành phần và dữ liệu

Bộ cài đặt công cụ ở .runtime, thư viện Python ở .venv và trọng số ở models/cache. Ba thư mục này không đưa lên Git. Lần đầu setup tải [Blender](https://download.blender.org/release/Blender5.3/), [uv](https://pypi.org/project/uv/), [FFmpeg và FFprobe](https://www.npmjs.com/package/@remotion/compositor-linux-x64-gnu), [Git LFS](https://github.com/git-lfs/git-lfs) nếu thiếu, [VieNeu](https://pypi.org/project/vieneu/3.8.3/), [VieNeu Turbo](https://huggingface.co/pnnbao-ump/VieNeu-TTS-v3-Turbo) và [MOSS](https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX). Mỗi thành phần giữ giấy phép riêng. Font Lato đi kèm giấy phép OFL trong assets/fonts.

Không có khóa dịch vụ trong kho. Quyền GitHub, Google Drive và ứng dụng chạy kỹ năng AI thuộc người dùng từng máy. Dựng phim cục bộ không cần tài khoản Drive hoặc API AI trả phí.

## Thử một cảnh mới

![Về nhà](projects/welcome/preview.jpg)

[Video mẫu 5,2 giây](projects/welcome/preview.mp4) · [Hướng dẫn JSON](projects/README.md) · [Thư viện](assets/README.md)

```bash
./studio assets
./studio validate welcome
./studio render welcome
# Nếu dùng setup.sh --core
./studio render welcome --no-voice
```

Chạy kiểm thử với `source config/env.sh`, `"$PY" tests/test_project.py` và `blender -b --factory-startup -noaudio --python-exit-code 1 -P tests/library_blender.py`.

## Kỹ năng AI cho Codex

Mở gốc kho trong Codex. Các kỹ năng nằm trong [.agents/skills](.agents/skills), có lối tắt `skills/`. Chúng là hướng dẫn và quy trình cho trợ lý AI. Không kèm mô hình ngôn ngữ cục bộ. Nếu máy chưa nhận kỹ năng, mở lại dự án và yêu cầu trợ lý đọc SKILL.md tương ứng. Các lệnh dựng không phụ thuộc Codex.

| Kỹ năng | Dùng khi |
|---|---|
| [studio-storytelling](.agents/skills/studio-storytelling/SKILL.md) | Viết lời, chia cảnh và kiểm tra nhịp kể |
| [studio-character-design](.agents/skills/studio-character-design/SKILL.md) | Tạo hình, làm biến thể và giữ nhận diện nhân vật |
| [studio-animation](.agents/skills/studio-animation/SKILL.md) | Tạo động tác, nét mặt, chỉnh tiếp xúc |
| [studio-cinematography](.agents/skills/studio-cinematography/SKILL.md) | Đặt camera, kiểm tra bố cục dọc |
| [studio-voice](.agents/skills/studio-voice/SKILL.md) | Đọc lời bằng giọng Việt, căn thời lượng |
| [studio-sound-design](.agents/skills/studio-sound-design/SKILL.md) | Nhạc, hiệu ứng, cân bằng âm thanh |
| [studio-video-editing](.agents/skills/studio-video-editing/SKILL.md) | Dựng, phụ đề, kiểm tra và sửa khung lỗi |
| [studio-delivery](.agents/skills/studio-delivery/SKILL.md) | Kiểm tra bản giao và đồng bộ theo quyền đã cấp |

Thử yêu cầu sau trong Codex

> Dùng $studio-storytelling và $studio-animation tạo dự án moi-01, viết ba cảnh về Nam đi tìm chiếc khăn của mẹ, dựng thử có lời tiếng Việt. Dùng nhân vật và bối cảnh có sẵn.

## Kiểm tra sau khi cài

Dùng `./studio doctor --core --check-hashes` để đối chiếu SHA-256 của video và ZIP với Git LFS. Tệp dựng lại tại chỗ có thể khác bản Git. Lệnh chỉ báo chênh lệch.

Chạy `bash verify.sh` để kiểm tra bộ dựng, thư viện và ví dụ, không ghi đè phim có sẵn. Dùng `bash verify.sh --core --skip-media` nếu chỉ cài phần lõi. Nếu cài với --skip-media rồi muốn tải phim, chạy lại setup.sh không có tùy chọn này. Để dùng Git LFS nội bộ từ terminal, chạy `source config/env.sh` sau khi vào thư mục dự án.

Đồng bộ Drive và Git là quy trình của trợ lý theo AGENTS.md khi có quyền truy cập, không phải tác vụ nền. Trên máy mới, đặt đích riêng với `git config --local studio.driveFolder 'URL_THƯ_MỤC_CỦA_BẠN'`. Không đưa thông tin xác thực vào mã nguồn.
