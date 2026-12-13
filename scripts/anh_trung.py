#!/usr/bin/env python3
"""Tìm ảnh trùng giữa các ảnh minh họa của một video. Quy tắc kênh: mỗi ảnh chỉ xuất hiện MỘT lần.
"Trùng" gồm: cùng file, cùng nội dung (MD5, dHash), một ảnh là bản cắt/phóng của ảnh kia, hoặc hai ảnh
chứa chung một hình gốc (ví dụ cùng splash art nằm trong hai poster khác nhau).

usage: python3 anh_trung.py anh1.png anh2.png ...      (hoặc: python3 anh_trung.py thu_muc_anh/)
       thoát mã 1 nếu có cặp trùng.
Dùng trong code: from anh_trung import tim_trung; loi, canh = tim_trung([(nhan, duong_dan, crop_hoac_None), ...])"""
import hashlib, itertools, os, sys
import numpy as np

def _doc(path, crop=None):
    import cv2
    im = cv2.imdecode(np.fromfile(path, np.uint8), cv2.IMREAD_GRAYSCALE)
    if im is None: raise ValueError(f'khong doc duoc anh {path}')
    if crop:
        x0, y0, x1, y1 = [int(v) for v in crop]
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(im.shape[1], x1), min(im.shape[0], y1)
        if x1 > x0 and y1 > y0: im = im[y0:y1, x0:x1]
    return im

def _dhash(g):
    import cv2
    s = cv2.resize(g, (17, 16), interpolation=cv2.INTER_AREA).astype(np.int16)
    return (s[:, :-1] < s[:, 1:]).ravel()

def _thu_nho(g, cap=900):
    import cv2
    k = cap / max(g.shape)
    return cv2.resize(g, None, fx=k, fy=k, interpolation=cv2.INTER_AREA) if k < 1 else g

def _chung_hinh(ga, gb, fa, fb, bf):
    """So 2 ảnh bằng điểm đặc trưng SIFT + RANSAC. Trả về (số điểm khớp, NCC vùng chung, tỉ lệ diện tích vùng chung)."""
    import cv2
    (ka, da), (kb, db) = fa, fb
    if da is None or db is None or len(ka) < 8 or len(kb) < 8: return 0, 0.0, 0.0
    m = [x for x, y in (p for p in bf.knnMatch(da, db, k=2) if len(p) == 2) if x.distance < 0.7 * y.distance]
    if len(m) < 12: return len(m), 0.0, 0.0
    pa = np.float32([ka[x.queryIdx].pt for x in m]); pb = np.float32([kb[x.trainIdx].pt for x in m])
    M, mask = cv2.estimateAffinePartial2D(pa, pb, method=cv2.RANSAC, ransacReprojThreshold=6)
    if M is None or mask is None: return 0, 0.0, 0.0
    inl = int(mask.sum())
    if inl < 12: return inl, 0.0, 0.0
    W = cv2.warpAffine(ga, M, (gb.shape[1], gb.shape[0]))
    vm = cv2.warpAffine(np.full(ga.shape, 255, np.uint8), M, (gb.shape[1], gb.shape[0])) > 0
    hm = np.zeros(gb.shape, np.uint8); cv2.fillConvexPoly(hm, cv2.convexHull(pb[mask.ravel() > 0].astype(np.int32)), 1)
    sel = vm & (hm > 0)
    if sel.sum() < 400: return inl, 0.0, 0.0
    x = cv2.GaussianBlur(W, (5, 5), 0)[sel].astype(np.float64); y = cv2.GaussianBlur(gb, (5, 5), 0)[sel].astype(np.float64)
    ncc = float(((x - x.mean()) * (y - y.mean())).mean() / (x.std() * y.std() + 1e-6))
    return inl, ncc, float(sel.sum() / min(ga.size, gb.size))

def tim_trung(items):
    """items: [(nhan, duong_dan, crop|None)]. Trả về (loi, canh_bao): hai danh sách câu mô tả."""
    loi, canh = [], []
    seen = {}
    for nh, p, cr in items:
        ap = os.path.abspath(p)
        if ap in seen: loi.append(f'{seen[ap]} va {nh} dung CUNG MOT FILE anh ({os.path.basename(p)}), ke ca khi crop khac nhau')
        else: seen[ap] = nh
    try:
        import cv2
    except Exception:
        canh.append('khong co opencv (cv2): chi kiem duoc trung file, chua kiem duoc anh cat/chung hinh goc'); return loi, canh
    data = []
    for nh, p, cr in items:
        try:
            g = _doc(p, cr); data.append((nh, os.path.abspath(p), hashlib.md5(g.tobytes()).hexdigest(), _dhash(g), _thu_nho(g)))
        except Exception as e: loi.append(f'{nh}: {e}')
    sift = cv2.SIFT_create(2000) if hasattr(cv2, 'SIFT_create') else None
    if sift is None: canh.append('opencv khong co SIFT: chua kiem duoc anh cat/chung hinh goc (cai opencv-python-headless >= 4.4)')
    feat = {d[0]: sift.detectAndCompute(d[4], None) for d in data} if sift else {}
    bf = cv2.BFMatcher()
    for a, b in itertools.combinations(data, 2):
        if a[1] == b[1]: continue                                   # da bao o tren (cung file)
        ten = f'{a[0]} ({os.path.basename(a[1])}) va {b[0]} ({os.path.basename(b[1])})'
        if a[2] == b[2]: loi.append(f'{ten}: giong het nhau'); continue
        d = int((a[3] != b[3]).sum())
        if d <= 30: loi.append(f'{ten}: gan nhu giong het (dHash {d}/256)'); continue
        if not sift: continue
        inl, ncc, frac = _chung_hinh(a[4], b[4], feat[a[0]], feat[b[0]], bf)
        if inl >= 30 and ((ncc >= 0.85 and frac >= 0.15) or (ncc >= 0.55 and frac >= 0.30)):
            loi.append(f'{ten}: CHUNG MOT HINH GOC (ban cat, ban phong to, hoac cung splash/anh trong poster khac; {inl} diem khop, vung chung {frac:.0%}, NCC {ncc:.2f})')
        elif inl >= 30 and ncc >= 0.45 and frac >= 0.08:
            canh.append(f'{ten}: co the chung hinh goc ({inl} diem khop, vung chung {frac:.0%}, NCC {ncc:.2f}), xem lai bang mat')
    return loi, canh

if __name__ == '__main__':
    args = sys.argv[1:]
    if not args: sys.exit(__doc__)
    fs = []
    for a in args:
        if os.path.isdir(a): fs += sorted(os.path.join(a, f) for f in os.listdir(a) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp')))
        else: fs.append(a)
    loi, canh = tim_trung([(os.path.basename(f), f, None) for f in fs])
    for m in loi: print('  TRUNG', m)
    for m in canh: print('  CANH ', m)
    print(f'{len(fs)} anh: ' + (f'{len(loi)} cap trung' if loi else 'khong co cap trung'))
    sys.exit(1 if loi else 0)
