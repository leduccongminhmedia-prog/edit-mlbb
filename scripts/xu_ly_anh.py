#!/usr/bin/env python3
"""Sửa nhanh ảnh minh họa trước khi đưa vào shots. Mỗi lệnh đọc ảnh vào, ghi ảnh ra (có thể ghi đè).

  cat      vao.png ra.png x0 y0 x1 y1              cắt (bỏ watermark, logo, chữ thừa như "File:.png")
  lam_mo   vao.png ra.png x0 y0 x1 y1 [...]        làm mờ kiểu ô vuông (tên người chơi, ID, mặt người thường)
  to_vang  vao.png ra.png x0 y0 x1 y1 [...]        tô nền vàng trong suốt lên chữ cần nhấn (ảnh chụp bài báo, bảng wiki)
  vien     vao.png ra.png [rong=1200] [cao=675]    đặt ảnh dẹt (một dòng bảng giá, một câu chữ) lên nền tối tỉ lệ 16:9

Mỗi bộ 4 số là một vùng [x0 y0 x1 y1] tính bằng pixel của ảnh vào. Xem kích thước ảnh: python3 -c "from PIL import Image;print(Image.open('a.png').size)"."""
import sys
from PIL import Image, ImageDraw

def vung(a):
    if not a or len(a) % 4: sys.exit('can bo 4 so x0 y0 x1 y1 cho moi vung')
    return [tuple(int(v) for v in a[i:i + 4]) for i in range(0, len(a), 4)]

def main(a):
    if len(a) < 3: sys.exit(__doc__)
    lenh, vao, ra = a[0], a[1], a[2]; im = Image.open(vao).convert('RGB')
    if lenh == 'cat':
        x0, y0, x1, y1 = vung(a[3:7])[0]; im = im.crop((max(0, x0), max(0, y0), min(im.width, x1), min(im.height, y1)))
    elif lenh == 'lam_mo':
        for x0, y0, x1, y1 in vung(a[3:]):
            r = im.crop((x0, y0, x1, y1)); k = max(4, min(r.size) // 3)
            im.paste(r.resize((max(1, r.width // k), max(1, r.height // k)), Image.BILINEAR).resize(r.size, Image.NEAREST), (x0, y0))
    elif lenh == 'to_vang':
        lop = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lop)
        for x0, y0, x1, y1 in vung(a[3:]): d.rounded_rectangle((x0, y0, x1, y1), radius=6, fill=(255, 214, 0, 110), outline=(255, 214, 0, 255), width=4)
        im = Image.alpha_composite(im.convert('RGBA'), lop).convert('RGB')
    elif lenh == 'vien':
        W = int(a[3]) if len(a) > 3 else 1200; H = int(a[4]) if len(a) > 4 else 675
        s = min((W - 80) / im.width, (H - 80) / im.height, 3.0); im2 = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
        bg = Image.new('RGB', (W, H), (18, 18, 22)); bg.paste(im2, ((W - im2.width) // 2, (H - im2.height) // 2)); im = bg
    else: sys.exit(f'lenh khong biet: {lenh}\n' + __doc__)
    im.save(ra); print(ra, im.size)

if __name__ == '__main__': main(sys.argv[1:])
