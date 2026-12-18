# edit-mlbb: video kể chuyện Mobile Legends: Bang Bang

Dựng video Shorts dọc 1080×1920 kể chuyện/phân tích về **Mobile Legends: Bang Bang (MLBB)** nền video gameplay MLBB: giọng đọc, ảnh minh họa bật lên đúng đoạn, tiêu đề cố định, thẻ chương mục, phụ đề tô sáng từng từ, nhạc nền tự giảm khi có lời. Dựng bằng Python + ffmpeg. Thư mục này cũng là một Claude skill (`SKILL.md`, tên `video-ke-chuyen-mlbb`).

Tách ra từ [edit-video-nhanh](https://github.com/leduccongminhmedia-prog/edit-video-nhanh) (bản 08e8dc0, đã gồm các bản sửa ngày 13/12/2026), bỏ toàn bộ ảnh và video nền CFL / Free Fire / CF Trung Quốc, thay bằng 2 video nền MLBB.

```bash
pip install -r requirements.txt            # numpy, opencv-python-headless, Pillow; cần ffmpeg có libass
cp -r templates myproj                      # sửa myproj/script.txt và myproj/project.json, ảnh để trong myproj/anh/
bash scripts/build.sh myproj giong.mp3 1.1  # nhạc nền mặc định: assets/nhac_nen/nhac_nen.mp3
python3 scripts/compose.py myproj/project.json test 0 3 6   # xem thử (sau khi đã căn câu)
```

| File | Việc |
|---|---|
| scripts/align.py | căn từng câu theo khoảng lặng của giọng đọc (ngưỡng tự thích nghi) |
| scripts/subs.py | phụ đề ASS một dòng, tô sáng từng từ |
| scripts/compose.py | dựng khung hình: nền mờ, video gameplay, thẻ ảnh, tiêu đề, thẻ chương, rồi mã hóa kèm phụ đề và âm thanh |
| scripts/mix.py | trộn giọng, nhạc nền có ducking, tiếng vút/đập |
| scripts/build.sh | chạy cả quy trình, in ước tính và thời gian dựng |
| scripts/kiem_tra.py | kiểm tra ffmpeg, thư viện, font, ảnh, video nền trước khi dựng (`python3 scripts/kiem_tra.py myproj`) |
| scripts/chon_video_nen.py | chọn ngẫu nhiên video nền trong `assets/video_nen/` khi `"video": "random"` |
| scripts/ve_the_thong_tin.py | vẽ thẻ thông tin khi không có ảnh thật |
| scripts/anh_trung.py | tìm ảnh trùng (cùng file, bản cắt, cùng hình gốc); `kiem_tra.py` dừng dựng nếu trùng |
| scripts/xu_ly_anh.py | cắt watermark, làm mờ tên người chơi, tô vàng chữ cần nhấn, đặt ảnh dẹt lên nền 16:9 |
| scripts/kiem_khung.py | sau khi dựng: một khung mỗi câu (`render/kiem_khung.jpg`) và bảng câu → ảnh, số câu có ảnh |

## Quy ước của kênh
- Lời thoại gửi duyệt trước, có đồng ý mới tạo giọng. Giọng ElevenLabs **Nhật Phong**; chữ viết tắt (MLBB, MPL...) viết nguyên, không phiên âm.
- Nhiều ảnh: gần như mỗi câu một ảnh riêng, sát đúng ý câu đó; câu nào không có ảnh khớp mới để gameplay.
- Không trùng ảnh (kể cả bản cắt từ cùng ảnh gốc), không watermark, làm mờ tên người chơi thường.
- Bàn giao kèm danh sách câu → ảnh và số câu có ảnh trên tổng.
- Phụ đề khớp đúng lời giọng đọc; số ngăn nghìn bằng dấu chấm (7.600).
- Video so sánh chỉ so sánh hai game (người chơi, lối chơi).

## Giao diện mặc định
Vàng đen + glitch chuyển cảnh + 2.5D. Muốn kiểu khác: `"style": "esport"` (xem `templates/project_esport.json`), tắt hiệu ứng bằng `"glitch": false`, `"d3": false`.

## Nền sau ảnh
Mặc định nền phía sau ảnh minh họa là gameplay ít mờ (`bg_small` 340, `bg_blur` 0.35, `bg_dim` 0.62) và vẫn chạy khi ảnh hiện (`pause_footage_on_shots: false`), để người xem luôn thấy đây là MLBB.

## Video nền
`assets/video_nen/nen_01_mlbb_new.mp4` (~64 giây) và `nen_02_mlbb_vov.mp4` (~70 giây): quay màn hình MLBB trên giả lập 1280×720, đã cắt viền đen và thanh phím số dưới đáy, thu về 1272×608 (vừa khung 1080×608 khi phủ kín), 30fps, bỏ tiếng, crf 32 (~9-10 MB mỗi file). `nen_03_mlbb_fanny.mp4` (~66 giây): bản 720p đã cắt viền đen trên dưới, bỏ các đoạn menu cài đặt, bàn phím chat và bảng điểm, thu về 1186×608, 30fps, bỏ tiếng, crf 32 (~8 MB). Thêm video mới theo cùng cách để `"video": "random"` chọn được.
