#!/usr/bin/env python3
"""Kiểm khung hình sau khi dựng: lấy một khung giữa mỗi câu, ghép thành một tấm để xem bằng mắt,
và in bảng câu nào dùng ảnh nào (hay gameplay), kèm số câu có ảnh trên tổng.

usage: python3 kiem_khung.py <thu_muc_du_an>
ra:    <du_an>/render/kiem_khung.jpg (10 cột, mỗi ô một câu, số câu ghi ở góc) và <du_an>/render/bang_anh.txt
Xem kiem_khung.jpg trước khi gửi: ảnh có đúng câu không, có watermark không, có ảnh nào lặp không, chữ có lỗi font không."""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

D = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
P = json.load(open(os.path.join(D, 'project.json'), encoding='utf-8-sig'))
pj = lambda x: x if os.path.isabs(x) else os.path.join(D, x)
AL = json.load(open(pj(P.get('align', 'align.json')), encoding='utf-8-sig'))['sentences']
OUT = pj(P.get('workdir', 'render')); VID = pj(P.get('output', 'output.mp4'))
TL = json.load(open(os.path.join(OUT, 'timeline.json'), encoding='utf-8'))
if not os.path.isfile(VID): sys.exit(f'kiem_khung.py: chua co video {VID}')
shots = TL.get('shots')
if shots is None: sys.exit('kiem_khung.py: timeline.json cu, chay lai compose.py project.json timeline')
try:
    from fontpath import find_font; F = ImageFont.truetype(find_font(), 40)
except Exception: F = ImageFont.load_default()
tw, th, cols = 270, 480, 10; tiles = []; dong = []; co_anh = 0; dung = {}
for k, s in enumerate(AL):
    t = (s['start'] + s['end']) / 2
    img = next((x['img'] for x in shots if x['a'] <= t < x['e']), None)
    if img: co_anh += 1; dung.setdefault(img, []).append(k)
    dong.append(f"cau {k:>2}: {os.path.basename(img) if img else 'gameplay'}  |  {s['text']}")
    f = os.path.join(OUT, f'kk_{k:02d}.jpg')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.2f}', '-i', VID, '-frames:v', '1', f], check=True)
    im = Image.open(f).convert('RGB').resize((tw, th)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, 64, 48), fill=(0, 0, 0)); d.text((8, 2), str(k), font=F, fill=(255, 214, 60) if img else (200, 200, 200))
    tiles.append(im); os.remove(f)
rows = (len(tiles) + cols - 1) // cols
sheet = Image.new('RGB', (tw * cols, th * rows))
for i, im in enumerate(tiles): sheet.paste(im, ((i % cols) * tw, (i // cols) * th))
sheet.save(os.path.join(OUT, 'kiem_khung.jpg'), quality=85)
tong = f'{co_anh}/{len(AL)} cau co anh'
lap = {i: ks for i, ks in dung.items() if len(ks) > 1}
open(os.path.join(OUT, 'bang_anh.txt'), 'w', encoding='utf-8').write('\n'.join(dong + ['', tong]) + '\n')
print('\n'.join(dong)); print(tong)
for i, ks in lap.items(): print(f'  CANH: {os.path.basename(i)} hien o nhieu cau {ks}: anh nen sat y MOT cau')
print('Xem bang mat:', os.path.join(OUT, 'kiem_khung.jpg'))
