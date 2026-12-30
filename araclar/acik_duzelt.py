"""Cag 1 dunya haritasindaki acik yesil yuvarlaklar, haritanin kendi cimeniyle yumusatilir (30 Ara). Bir kez calisti."""
import cv2, numpy as np
from PIL import Image
p = 'assets/harita_cag1.webp'
im = np.asarray(Image.open(p).convert('RGB')).copy(); K = 2.4
D = [(245, 605), (432, 470), (643, 600), (834, 428), (672, 260), (902, 212), (1124, 308), (1340, 490)]
rng = np.random.default_rng(3); H, W = 130, 150
S = [(1010, 655), (1130, 650), (1240, 655), (1075, 640)]
for n, (cx, cy) in enumerate(D):
    cx, cy = int(cx * K), int(cy * K); h, w = int(H * K / 2), int(W * K / 2)
    sx, sy = (int(v * K) for v in S[n % 4])
    src = im[sy - h:sy + h, sx - w:sx + w].astype(np.float32); dst = im[cy - h:cy + h, cx - w:cx + w].astype(np.float32)
    if n % 2: src = src[:, ::-1]
    yy, xx = np.mgrid[-h:h, -w:w]; r = np.hypot(xx / (58 * K), yy / (50 * K))
    g = cv2.GaussianBlur(rng.normal(size=r.shape).astype(np.float32), (0, 0), 14); r = r + g / g.std() * 0.05
    a = np.clip((1.04 - r) / 0.16, 0, 1)[..., None]
    halka = (r > 1.12) & (r < 1.4); L = dst[halka]; m = np.median(L[(L[:, 1] > L[:, 2] * 1.25)], 0) if halka.any() else src.mean((0, 1))
    src = np.clip(src * (0.5 + 0.5 * (m * 1.12) / src.mean((0, 1))), 0, 255)
    im[cy - h:cy + h, cx - w:cx + w] = (dst * (1 - a) + src * a).astype(np.uint8)
Image.fromarray(im).save(p, quality=92, method=6)
