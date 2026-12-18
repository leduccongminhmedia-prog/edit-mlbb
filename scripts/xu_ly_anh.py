#!/usr/bin/env python3
"""Sửa nhanh ảnh minh họa trước khi đưa vào shots. Mỗi lệnh đọc ảnh vào, ghi ảnh ra (có thể ghi đè).

  cat      vao.png ra.png x0 y0 x1 y1              cắt (bỏ watermark, logo, chữ thừa như "File:.png")
  lam_mo   vao.png ra.png x0 y0 x1 y1 [...]        làm mờ kiểu ô vuông (tên người chơi, ID, mặt người thường)
  to_vang  vao.png ra.png x0 y0 x1 y1 [...]        tô nền vàng trong suốt lên chữ cần nhấn (ảnh chụp bài báo, bảng wiki)
  vien     vao.png ra.png [rong=1200] [cao=675]    đặt ảnh dẹt (một dòng bảng giá, một câu chữ) lên nền tối tỉ lệ 16:9
  dich     vao.png ra.png "lời dịch" [rong=1100]    thêm khung DỊCH tiếng Việt dưới ảnh chữ nước ngoài (bài báo, thông báo, bảng)

Mỗi bộ 4 số là một vùng [x0 y0 x1 y1] tính bằng pixel của ảnh vào. Xem kích thước ảnh: python3 -c "from PIL import Image;print(Image.open('a.png').size)"."""
import sys
from PIL import Image, ImageDraw

def vung(a):
    if not a or len(a) % 4: sys.exit('can bo 4 so x0 y0 x1 y1 cho moi vung')
    return [tuple(int(v) for v in a[i:i + 4]) for i in range(0, len(a), 4)]

def _font(size):
    from PIL import ImageFont
    import os
    for f in (os.path.join(os.path.dirname(__file__), '..', 'assets', 'fonts', 'Inter-Black.otf'), '/usr/share/fonts/opentype/inter/Inter-Bold.otf'):
        if os.path.exists(f): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def _wrap(d, text, font, w):
    lines, cur = [], ''
    for word in text.split():
        t = (cur + ' ' + word).strip()
        if d.textlength(t, font=font) <= w or not cur: cur = t
        else: lines.append(cur); cur = word
    if cur: lines.append(cur)
    return lines

def dich(im, text, W=1100, size=44):
    """Ảnh gốc ở trên (giữ nguyên chữ gốc), khung tối viền vàng có nhãn DỊCH và lời dịch tiếng Việt ở dưới."""
    s = min(W / im.width, 2.2); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS)
    if im.width < W:
        bg = Image.new('RGB', (W, im.height), im.getpixel((2, 2))); bg.paste(im, ((W - im.width) // 2, 0)); im = bg
    f, fl = _font(size), _font(30); d = ImageDraw.Draw(im)
    pad = 34; lines = _wrap(d, text, f, W - 2 * pad); lh = int(size * 1.32)
    ch = 30 + 22 + len(lines) * lh + pad
    out = Image.new('RGB', (W, im.height + ch), (16, 16, 22)); out.paste(im, (0, 0)); d = ImageDraw.Draw(out)
    y0 = im.height; d.rectangle((0, y0, W - 1, y0 + ch - 1), outline=(255, 214, 60), width=5)
    d.rounded_rectangle((pad, y0 + 22, pad + d.textlength('DỊCH', font=fl) + 28, y0 + 22 + 42), radius=8, fill=(255, 214, 60))
    d.text((pad + 14, y0 + 26), 'DỊCH', font=fl, fill=(20, 20, 20))
    y = y0 + 22 + 42 + 14
    for ln in lines: d.text((pad, y), ln, font=f, fill=(245, 245, 245)); y += lh
    return out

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
    elif lenh == 'dich':
        im = dich(im, a[3], int(a[4]) if len(a) > 4 else 1100)
    else: sys.exit(f'lenh khong biet: {lenh}\n' + __doc__)
    im.save(ra); print(ra, im.size)

if __name__ == '__main__': main(sys.argv[1:])
