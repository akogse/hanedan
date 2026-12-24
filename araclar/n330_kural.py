# N330 madde 9 on denemesi (resim px olcumleri): plaka elipsi yola >=30 px bosluk, kule siluet kopru/kapi alanini ortmez, plaka halkaya >=20 px.
import math, numpy as np
S = 2 / 3; KF = (0.115, 0.915); TW, TH = 200, 260; RW = 27
W2 = lambda x, y: (x * S, (y + 240) * S)
def segd(p, a, b):
    ab = (b[0] - a[0], b[1] - a[1]); L = ab[0] ** 2 + ab[1] ** 2; t = 0 if L == 0 else max(0, min(1, ((p[0] - a[0]) * ab[0] + (p[1] - a[1]) * ab[1]) / L)); return math.hypot(p[0] - a[0] - t * ab[0], p[1] - a[1] - t * ab[1])
def ihlal_bir(x, y, paths, F, G, halka_px, gap=30):
    import cv2
    YP = [[W2(*q) for q in p] for p in paths]; cx, cy = W2(x, y + 22); g = 1e9
    for a in range(0, 360, 10):
        e = (cx + 47 * math.cos(math.radians(a)), cy + 30 * math.sin(math.radians(a)))
        for p in YP:
            for u, v in zip(p, p[1:]): g = min(g, segd(e, u, v) - RW)
    m = []
    if g < gap: m.append('yola %.0f px' % g)
    Fp = W2(*F); kx0, ky0, kx1, ky1 = Fp[0] - 0.05 * G * S, Fp[1] - 0.30 * G * S, Fp[0] + 0.25 * G * S, Fp[1] + 0.02 * G * S
    tx0, ty0, tx1, ty1 = cx - TW / 2 * S * 0.7, cy - TH * S, cx + TW / 2 * S, cy
    if tx0 < kx1 and tx1 > kx0 and ty0 < ky1 and ty1 > ky0: m.append('kule kopru/kapi alanini ortuyor')
    if halka_px:
        H = np.array(halka_px, np.float32).reshape(-1, 1, 2); d = cv2.pointPolygonTest(H, (float(cx), float(cy)), True)
        if d >= -(20 + 47): m.append('halkaya %s %.0f px' % ('IC' if d >= 0 else 'yakin', -d))
    return m
