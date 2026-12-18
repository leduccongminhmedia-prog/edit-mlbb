---
name: video-ke-chuyen-mlbb
description: Dựng video Shorts dọc 1080x1920 kể chuyện / phân tích một chủ đề Mobile Legends: Bang Bang (MLBB) bằng giọng đọc, nền là video gameplay MLBB (tắt tiếng), chèn ảnh minh họa đúng đoạn, tiêu đề cố định, thẻ chương mục, phụ đề tô sáng từng từ và nhạc nền tự giảm khi có lời.
---

# Video kể chuyện MLBB dọc nền gameplay

Dùng khi cần dựng video dọc về **Mobile Legends: Bang Bang** dạng "vì sao…", "chuyện gì đã xảy ra với…", "top…", "hero bị xóa", "so sánh…", với các đầu vào sau:

* một video gameplay MLBB ngang (âm thanh gốc sẽ bị tắt), mặc định lấy ngẫu nhiên trong `assets/video_nen/`;

* một file giọng đọc (mp3);

* một file nhạc nền (mặc định `assets/nhac_nen/nhac_nen.mp3`);

* nhiều ảnh minh họa, gần như mỗi câu một ảnh (ảnh hero, skin, bảng wiki, patch notes, MPL/M-series, đoạn bài báo, bình luận).

## Yêu cầu cố định của người dùng (luôn áp dụng)

* **Duyệt lời thoại trước khi tạo giọng**: viết xong lời thoại thì gửi người dùng duyệt. Chỉ tạo giọng sau khi người dùng đồng ý. Tạo giọng tốn credit của người dùng.

* **Giọng đọc**: ElevenLabs, giọng **Nhật Phong** (lấy `voice_id` bằng công cụ liệt kê giọng, không đoán). ElevenLabs đọc đúng chữ viết tắt (MLBB, MPL, VNG, ONIC…), nên viết nguyên chữ viết tắt, **không** phiên âm. Người dùng có thể đính kèm file mp3 thẳng trong cuộc trò chuyện.

* **Nhiều ảnh, ảnh sát lời** (người dùng nhắc 13/12/2026: "dùng nhiều ảnh lên, ảnh phải liên quan sát tới ý của lời"; video 79 giây mà 5–6 ảnh là quá ít):

  * Mục tiêu **gần như mỗi câu một ảnh riêng**, ảnh khớp đúng ý của chính câu đang đọc (câu nói giá thì hiện bảng giá, câu nói tên cũ thì hiện đoạn chữ có tên cũ). Mốc tham khảo: video Dori 19 câu có 14 câu có ảnh.

  * Mỗi ảnh đứng đúng một câu (`start` = `end` = số câu đó). Không kéo một ảnh qua nhiều câu.

  * Chỉ để gameplay ở câu **thật sự** không tìm được ảnh khớp (câu hỏi tu từ, câu nói chung chung). Không lấy ảnh "na ná" cho đủ số.

* **Không trùng ảnh**: mỗi ảnh chỉ xuất hiện **một lần**. Tính là trùng cả khi: hai bản cắt từ cùng một ảnh gốc, cùng splash art nằm trong hai poster khác nhau, ảnh màn hình chọn tướng và ảnh mô hình trong game cùng một cảnh. `kiem_tra.py` tự **dừng** khi thấy trùng (xem `scripts/anh_trung.py`); vẫn phải xem lại bằng mắt.

* **Phụ đề phải khớp giọng đọc**: chữ trong `script.txt` phải đúng với lời giọng thật đọc. Sau khi có giọng, nghe/đối chiếu lại; câu nào giọng đọc khác kịch bản thì sửa `script.txt` theo giọng rồi mới căn câu.

* **Số có dấu chấm ngăn nghìn**: viết 7.600, 12.000, 2.000.000 (không viết 7600 hay 7,600).

* **Không watermark**: ảnh có logo, watermark của trang khác thì cắt bằng `crop` hoặc xóa (inpaint) trước khi dùng; không cắt được thì bỏ ảnh đó.

* **Video so sánh** (ví dụ MLBB với Liên Quân): chỉ so sánh hai game (người chơi, lối chơi, hero, giải đấu…), không đưa chuyện không liên quan.

* **Phong cách mặc định vàng đen + glitch + 2.5D** (xem bên dưới).

## Bố cục khung hình

* Trên cùng là **tiêu đề cố định** (`title`), có thể tô màu nhấn một phần. Tiêu đề dài tự xuống 2 dòng.

* Ngay dưới tiêu đề là **thẻ chương mục** (`chips`), ví dụ "PHẦN 1: …". Thẻ bật lên ở câu mở đầu của mỗi phần (giọng đọc không đọc tên phần) và giữ nguyên đến thẻ sau. Thẻ có chữ rỗng thì ẩn thẻ.

* Giữa khung là **video gameplay** 1080×608, có viền màu nhấn.

  * Video **tạm dừng khi ảnh minh họa che lên** (`pause_footage_on_shots`, mặc định bật), nên video nền ngắn hơn giọng đọc vẫn thường đủ dùng.

  * Nếu vẫn hết, video được **biến tấu khi lặp**: lượt sau zoom cận và bắt đầu từ một đoạn khác (đổi bằng `loop_variants`: danh sách `{"zoom": 1.18, "start": 0.5}`, `start` là tỉ lệ độ dài video).

* Đến đoạn có ảnh, **ảnh minh họa** (`shots`) bật lên thành thẻ bo góc thay cho video, rồi đứng yên.

* **Nền** là chính video gameplay làm mờ, tối đi.

* **Phụ đề** nằm dưới video: một dòng tối đa 5 từ, tô vàng từng từ khi đọc tới.

* Dưới đáy có **thanh tiến độ**.

* **Âm thanh:** giọng đọc, nhạc nền tự giảm khi có lời, tiếng vút mỗi lần đổi ảnh, tiếng đập mỗi lần đổi chương.

## Chế độ tự chủ (khi người dùng chỉ nói "làm video" hoặc "tự nghĩ chủ đề")

Làm lần lượt, không hỏi lại những gì tự quyết được:

1. **Đọc repo/skill này.** Nếu môi trường cần xin quyền thư mục máy người dùng thì xin một lần ngay từ đầu.

2. **Tra tin MLBB mới nhất** (WebSearch, WebFetch; trang nào WebFetch bị chặn thì mở bằng trình duyệt). Nguồn nên xem:

   * chính thức: trang tin và patch notes của Moonton / Mobile Legends, fanpage và kênh MLBB Việt Nam;

   * hero, skin, lịch sử chỉnh sửa hero: MLBB Fandom wiki (trang Patch Notes, trang từng hero);

   * esports: Liquipedia (MPL các nước, MSC, M-series), ONE Esports;

   * báo game tiếng Việt (GameK, Game4V, ONE Esports VN…) và tiếng Anh/Indonesia (ONE Esports, Dunia Games…).

   Các mảng chủ đề: chuyện của Moonton (chủ sở hữu, thương vụ), cập nhật lớn, hero mới, hero làm lại hoặc bị xóa, skin/sự kiện, MPL và M-series, drama cộng đồng, so sánh MLBB với game khác. Chỉ dùng ngày tháng, con số có trong nguồn; ghi lại link.

3. **Đưa 3–5 ý tưởng chủ đề**, mỗi ý một dòng kèm nguồn. Người dùng bảo "tự nghĩ" thì tự chọn một ý rồi làm luôn, nói rõ đã chọn ý nào.

4. **Viết lời thoại** (quy tắc ở bước 1 bên dưới) và **gửi người dùng duyệt**. Sau khi người dùng đồng ý mới tạo giọng ElevenLabs Nhật Phong, hoặc dùng file mp3 người dùng gửi. Không đoán tốc độ đọc, đo lại từ file thật.

5. **Ảnh**: theo quy tắc ở bước 2 bên dưới (gần như mỗi câu một ảnh riêng sát ý, không trùng, không watermark). Làm bảng câu → ảnh trước khi tìm: ghi từng câu, ý chính của câu, rồi ảnh cần tìm. Được phép vẽ thẻ thông tin (`scripts/ve_the_thong_tin.py`) chỉ khi không có ảnh thật; thẻ chỉ ghi đúng nội dung có trong nguồn.

6. **Nền**: dùng video người dùng gửi (thêm vào `assets/video_nen/`), không có thì `"video": "random"`.

7. **Dựng, xem `render/kiem_khung.jpg` (một khung mỗi câu), rồi gửi video** kèm danh sách từng câu dùng ảnh nào (hoặc gameplay) và số câu có ảnh trên tổng, ví dụ "14/19 câu có ảnh" (in sẵn trong `render/bang_anh.txt`).
   Việc đẩy lên GitHub do người dùng tự làm.

## Phong cách mặc định (PHẢI dùng nếu người dùng không nói khác)

Giao diện chuẩn của kênh là **vàng đen + glitch chuyển cảnh + 2.5D**: tiêu đề trắng/vàng, thẻ chương vàng bo tròn, khung gameplay viền vàng bo góc, ảnh lật 3D khi vào, chớp trắng/tách màu RGB mỗi lần chuyển cảnh, chữ tiêu đề nổi khối, hạt sáng trôi chậm. Dùng `templates/project.json` (đã bật sẵn `"glitch": true, "d3": true`, `accent` vàng 255,214,60), **không** thêm `style`, `font`, `bg_tint`, `panel_style`, `chip_style`, `polish`.
Chỉ đổi sang phong cách khác khi người dùng yêu cầu rõ: `"style": "esport"` (đỏ-thép, xem bên dưới), hoặc tắt hiệu ứng bằng `"glitch": false` / `"d3": false`. Đừng tự chọn esport chỉ vì có sẵn file mẫu.

## Quy trình

1. **Lời thoại**

   * Nếu phải tự viết: tra nguồn trước, mỗi ý phải có nguồn hoặc lấy từ ảnh người dùng gửi.

   * Câu đầu là hook khoảng 3 giây.

   * Bố cục rõ ràng: hook, câu hỏi, các phần nội dung, chốt lại, rồi kêu gọi bình luận.

   * **Không đọc tên phần trong lời thoại**: không viết các câu kiểu "Phần 1, …", "Nguyên nhân thứ nhất…". Tên phần chỉ hiện thành thẻ chương mục (`chips`). Đặt `"at"` của mỗi thẻ vào câu mở đầu nội dung của phần đó. Khi gửi lời thoại cho người dùng duyệt, ghi riêng bên dưới: tên từng thẻ và câu mà thẻ bật lên.

   * Viết số bằng chữ số, hàng nghìn ngăn bằng dấu chấm (2021, 7.600, 100 triệu, M6), không viết thành chữ. Ước lượng khoảng 3,8 từ mỗi giây ở tốc độ ×1.1. Bước căn câu tự quy đổi chữ số ra số âm tiết đọc thật (12.600 = "mười hai nghìn sáu trăm").

   * Tên hero, skin, đội tuyển, chữ viết tắt giữ nguyên như trong game (Alucard, Kagura, MPL ID, ONIC), không phiên âm.

   * Không chèn câu rào đón kiểu "chưa có số liệu…" nếu người dùng không muốn.

   * Lưu vào `script.txt`, mỗi câu một dòng. Gửi lời thoại cho người dùng dạng văn bản thường, mỗi câu một dòng.

2. **Ảnh minh họa**

   * **Gần như mỗi câu một ảnh riêng, sát ý câu đó.** Lập bảng: câu số k → ý chính → ảnh. Mỗi shot đặt `"start": k, "end": k`. Câu nào không có ảnh khớp thật thì để gameplay, và ghi lý do trong bảng.

   * **Không dùng trùng ảnh** (kể cả bản cắt, bản phóng to, cùng splash trong poster khác). `kiem_tra.py` gọi `scripts/anh_trung.py` và **dừng dựng** nếu có cặp trùng. Kiểm riêng một thư mục ảnh: `python3 scripts/anh_trung.py myproj/anh/`.

   * **Không watermark**: cắt bằng `scripts/xu_ly_anh.py cat` hoặc khóa `crop` \[x0, y0, x1, y1\]; không cắt được thì bỏ ảnh.

   * **Làm mờ tên người chơi thường** (tên trong trận, ID, khung chat): `python3 scripts/xu_ly_anh.py lam_mo vao.png ra.png x0 y0 x1 y1`. Tên tuyển thủ, đội tuyển, hero thì giữ.

   * **Cách lấy ảnh đã dùng được** (shell thường bị chặn tải ảnh từ Fandom, esports.gg..., nên chụp bằng trình duyệt):

     * **Bảng wiki** (MLBB Fandom): bảng số thứ tự hero (#133, #134...), ô giá (BP / kim cương), bảng nội tại và từng chiêu (tên chiêu, mô tả, hồi chiêu). Chụp vùng bảng (`browser_take_screenshot` với `region` và `scale` 2–4). Thanh menu dính trên cùng hay che bảng: cuộn tới rồi chụp theo vùng. Cắt bỏ chữ đỏ "File:....png" của ảnh thiếu. Bảng dẹt (một dòng) thì `xu_ly_anh.py vien` cho dễ nhìn.

     * **Đoạn bài báo tô vàng**: câu nói một sự kiện (tên cũ, máy chủ thử nghiệm, ngày ra mắt) thì chụp đúng đoạn văn trong bài báo có câu đó, tô vàng cụm chữ khớp lời đọc bằng `xu_ly_anh.py to_vang`.

     * **Ảnh chính thức Moonton**: ảnh giới thiệu hero (Info Disclosure, poster mùa, ảnh ra mắt "Available 12/16") trên wiki mục Gallery hoặc trang tin chính thức. Mở `https://mobile-legends.fandom.com/wiki/Special:FilePath/<Tên file>` trong trình duyệt để ra ảnh gốc rồi chụp phần tử ảnh.

     * **Ảnh trong game**: màn hình chọn tướng (vai trò, 4 ô chiêu), ảnh chiêu trong trận từ bài phân tích (cắt bỏ logo trang), mô hình hero, skin.

     * Ảnh chỉ có chữ thì cắt sát và để chữ to; thẻ ảnh phóng tối đa 2.2 lần nên ảnh nhỏ quá sẽ mờ.

   * Ảnh của một dự án để trong thư mục dự án (ví dụ `myproj/anh/`), đặt tên theo câu: `07_so_134.png`, `14_gia.png`. Ảnh dùng lại nhiều lần thì xếp vào `assets/anh/` (xem `assets/anh/README.md`).

3. **project.json** (khung mẫu ở `templates/`)

   * `video`: video gameplay. Tùy chọn `video_offset` (giây bắt đầu).

     * Người dùng gửi video nền mới thì dùng video đó, đồng thời thêm nó vào `assets/video_nen/` (mã hóa lại: bỏ tiếng, cắt viền đen và thanh phím giả lập nếu có, cao 608, crf 32, dưới 100 MB) để lần sau còn dùng.

     * Người dùng không gửi video mới thì đặt `"video": "random"`: `build.sh` gọi `scripts/chon_video_nen.py` để chọn ngẫu nhiên một video trong `assets/video_nen/`. Muốn xem thử trước khi dựng thì chạy `python3 scripts/chon_video_nen.py project.json` trước; thêm `--doi` để đổi sang video khác.

   * **Phong cách phụ, chỉ dùng khi người dùng yêu cầu** (`templates/project_esport.json`): `"style": "esport"` bật giao diện esports (nền thép tối, nhấn đỏ, thẻ chương hình bình hành trượt vào, khung góc HUD, nhãn LIVE và đồng hồ trên khung gameplay, thanh tiến độ có vạch chương). Chỉnh màu bằng `accent`, `bg_tint`, `bg_dim`, `card_border`, `chip_text`, `title_stroke`; phụ đề bằng `sub_hi`, `sub_spoken`, `sub_upcoming`, `sub_outline`, `sub_font_name` (kèm `font`: file Inter-Black.otf có sẵn, đủ dấu tiếng Việt). Các kiểu nhỏ lẻ: `panel_style` (`bars`|`rounded`), `chip_style` (`box`|`pill`).

   * **Hiệu ứng**: `"glitch"` (mặc định bật) thêm chớp trắng, tách màu RGB, nhiễu dải và rung mỗi lần đổi ảnh/chương/quay về gameplay. `"d3"` (mặc định bật) là 2.5D: ảnh và khung gameplay lật theo trục Y khi vào, chữ tiêu đề nổi khối, nền thị sai và hạt sáng.

   * `fit`: `"cover"` (mặc định) hoặc `"contain"`. `crop_video`: `"auto"` (mặc định, tự cắt viền đen), `"off"`, hoặc `"x:y:w:h"`.

   * `sub_y`: vị trí dọc của phụ đề; không khai thì tự đặt dưới khung video. `threads`: số luồng dựng (mặc định tối đa 4).

   * `title`: chuỗi, hoặc danh sách `[chữ, "w"|"a"|[r,g,b]]` ("a" là màu nhấn `accent`).

   * `chips`: `{"at": mốc, "text": "..."}`.

   * `shots`: `{"img": "anh/x.png", "start": k, "end": k, "crop": [...]?}`, mỗi câu một shot. Không có `end` thì ảnh hiện hết câu bắt đầu. Kéo `end` sang câu sau chỉ khi câu sau nói tiếp đúng nội dung ảnh (`kiem_tra.py` sẽ cảnh báo).

   * **Mốc thời gian** có ba dạng:

     * số câu `k`: tính từ đầu câu k, hoặc đến hết câu k nếu dùng cho `end`;

     * `[k, "từ khóa"]`: lúc giọng đọc **bắt đầu** từ khóa đó trong câu k;

     * `{"t": giây}`: số giây cụ thể.

   * **Thẻ ảnh hiện ngắn, nhường chỗ cho gameplay**: `templates/project.json` đặt `"shot_max": 5.0` — mỗi thẻ ảnh hiện tối đa 5 giây (đủ đọc hết khung DỊCH) rồi trả lại khung gameplay đang chạy cho hết câu. Muốn riêng một ảnh hiện lâu/ngắn hơn thì thêm `"max": <giây>` vào shot đó. Nền mờ phía sau giữ mặc định giống edit-video-nhanh (không cần `bg_small`/`bg_blur`; hai khóa này vẫn dùng được nếu muốn nền rõ hơn).
   * **Sub tiếng Việt cho ảnh chụp bài báo tiếng Anh**: `python3 scripts/xu_ly_anh.py dich anh/05_x.png anh_vi/05_x.png "lời dịch tiếng Việt"` tạo bản có khung DỊCH bên dưới. Trong project.json dùng `"img": "anh_vi/05_x.png", "goc": "anh/05_x.png"` để `kiem_tra` so ảnh trùng trên ảnh gốc.

   * Các khóa phụ: `accent` (màu nhấn), `music_gain` (mặc định 0.2), `tail` (giây thêm sau câu cuối), `panel_cy`, `card_box`, `title_y`, `chip_y` (vị trí).

4. **Xem thử**

   * Căn câu trước: chạy `align.py` hoặc chạy `build.sh` một lần.

   * Chạy `python3 scripts/compose.py project.json test 0 3 8 14`. Lệnh này tạo `render/contact.jpg` gồm khung hình giữa các câu đã chọn (không có phụ đề).

   * Kiểm tra: ảnh có đúng câu không, thẻ chương có đè lên ảnh không, chữ có bị lỗi font (ô vuông) không, ảnh có còn watermark không.

5. **Dựng**: `scripts/build.sh <thư mục dự án> giong.mp3 1.1 nhac.mp3`

   * Lệnh này tăng tốc giọng (atempo, giữ cao độ), căn câu theo khoảng lặng, tạo phụ đề ASS, trộn âm thanh, rồi dựng và ghép phụ đề trong một lần mã hóa.

   * Trước khi dựng, `build.sh` chạy `scripts/kiem_tra.py` và in **ước tính thời gian dựng**; lúc dựng có đếm ngược thời gian còn lại. Thời gian dựng khoảng 1,7 lần độ dài video trên máy 2 nhân.

   * Giọng ElevenLabs đã có nhịp tự nhiên thì có thể để tốc độ `1.0`; chỉ tăng khi người dùng muốn nhanh hơn.

   * Video ra 30fps.

   * Dựng xong, `build.sh` tự chạy `scripts/kiem_khung.py`: lấy một khung giữa mỗi câu, ghép thành `render/kiem_khung.jpg` (số câu ở góc, số vàng là câu có ảnh) và in bảng câu → ảnh vào `render/bang_anh.txt`. **Mở `kiem_khung.jpg` xem từng ô trước khi gửi**: ảnh đúng câu, không watermark, không ảnh nào lặp, chữ không lỗi.

6. **Bàn giao**

   * Gửi video kèm: thời lượng; **danh sách từng câu dùng ảnh nào (hoặc gameplay) và số câu có ảnh trên tổng** (lấy từ `render/bang_anh.txt`, viết lại dễ đọc); câu nào để gameplay thì nói vì sao; video gameplay có bị lặp không (khi lặp, lúc dựng sẽ in dòng `footage ran out`).

   * Ghi chú rằng thời điểm đổi ảnh được căn theo khoảng lặng, có thể lệch khoảng nửa giây.

   * Nếu được hỏi nguồn, gửi link nguồn theo từng phần của lời thoại.

## Tài nguyên có sẵn (`assets/`)

* `assets/video_nen/`: video gameplay MLBB làm nền (đã bỏ tiếng, cắt viền đen và thanh phím số của giả lập, 1272×608, 30fps):

  * `nen_01_mlbb_new.mp4` (khoảng 64 giây);

  * `nen_02_mlbb_vov.mp4` (khoảng 70 giây);

  * `nen_03_mlbb_fanny.mp4` (khoảng 66 giây, 1186×608, đã cắt viền đen và bỏ các đoạn menu cài đặt, bàn phím chat, bảng điểm).

  Mặc định chọn ngẫu nhiên bằng `"video": "random"`; khi người dùng gửi video mới thì dùng video đó và thêm vào thư mục này.

* `assets/anh/`: chỗ để ảnh MLBB dùng lại nhiều lần (đang trống).

* `assets/nhac_nen/nhac_nen.mp3`: nhạc nền mặc định. Truyền vào tham số thứ tư của `build.sh` (không truyền thì `build.sh` tự dùng file này).

* `assets/fonts/`: Anton (mặc định) và Inter Black (giao diện esport), giấy phép OFL.

## Lưu ý

* Thời gian từng từ là ước lượng theo khoảng lặng, không dùng nhận dạng giọng nói. Điểm cắt câu rơi vào các khoảng nghỉ dài, nên giọng đọc cần ngắt rõ giữa các câu.

* Font Anton có tiếng Việt nhưng thiếu một số ký hiệu (▸, ✓, ★). Dùng chữ hoặc dấu hai chấm thay thế.

* Ảnh nhỏ được phóng tối đa 2.2 lần. Ảnh quá nhỏ sẽ mờ, nên tìm ảnh gốc lớn hơn.

## Yêu cầu

Python 3 với numpy, opencv-python-headless (cần bản có SIFT, ≥ 4.4), Pillow; ffmpeg có libass; font Anton (kèm sẵn ở `assets/fonts/Anton-Regular.ttf` qua `fontpath.py`, đổi bằng khóa `font`).
