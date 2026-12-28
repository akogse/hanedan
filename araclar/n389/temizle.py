# 28 Ara: 31'in 5. plakasi bayraktan ayrilir (asil resimden, bayrak bozulmadan), 1'in ustunde kalan yol izi cayirla kapatilir. Kaynak: git 0d (HEAD surumu arguman)
import cv2, numpy as np, subprocess, sys, os
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A = K + '/assets/'; Q = [cv2.IMWRITE_WEBP_QUALITY, 90]
F = 'tablo_stage15_donus_boyali.webp'; h = cv2.imdecode(np.frombuffer(subprocess.run(['git', '-C', K, 'show', sys.argv[1] + ':assets/' + F], capture_output=True, check=True).stdout, np.uint8), 1).astype(np.float32)
def el(c, e, s, ac=0): m = np.zeros(h.shape[:2], np.uint8); cv2.ellipse(m, c, e, ac, 0, 360, 255, -1); return (cv2.GaussianBlur(m, (0, 0), s) / 255.)[..., None]
c, dx, dy = (881, 801), 72, -58; g = cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_BGR2GRAY).astype(np.float32); hed = h[770:830, 1010:1040].reshape(-1, 3).mean(0) * .5 + h[690:725, 930:1000].reshape(-1, 3).mean(0) * .5
en = None
for y in range(420, 1700, 16):
    for x in range(700, 2700, 16):
        p = h[y - 70:y + 70, x - 124:x + 124]; q = g[y - 70:y + 70, x - 124:x + 124]
        f = np.abs(p.reshape(-1, 3).mean(0) - hed).sum() + 2.2 * abs(q.std() - 11) + 40 * (q > 95).mean() + np.abs(cv2.resize(q, (4, 2), interpolation=3) - q.mean()).max()
        if en is None or f < en[0]: en = (f, x, y)
print(en); _, x, y = en; r = np.roll(h, (c[1] - y, c[0] - x), (0, 1)); r += hed - h[y - 70:y + 70, x - 124:x + 124].reshape(-1, 3).mean(0)
m = el(c, (117, 64), 1.6); n = h * (1 - m) + np.clip(r, 0, 255) * m
m2 = el((c[0] + dx, c[1] + dy), (114, 61), 1.6); n = n * (1 - m2) + np.roll(h, (dy, dx), (0, 1)) * m2; cv2.imwrite(A + F, n.round().astype(np.uint8), Q); cv2.imwrite('/tmp/h/k1.jpg', cv2.resize(n[600:1050, 600:1300].astype(np.uint8), None, fx=1.5, fy=1.5))
a, b = (cv2.imread(A + f'tablo_stage1_tam_e_{k}.webp') for k in 'ab'); w = a.shape[1]; t = np.concatenate([a, b], 1)
def klon(a, hedef, eks, kaynak, ac=0):
    R = max(eks) + 12; m = np.zeros((2 * R, 2 * R), np.uint8); cv2.ellipse(m, (R, R), eks, ac, 0, 360, 255, -1); x, y = kaynak; return cv2.seamlessClone(a[y - R:y + R, x - R:x + R].copy(), a, m, hedef, cv2.NORMAL_CLONE)
t = klon(t, (2300, 1192), (118, 40), (3300, 1500), -38); t = klon(t, (2382, 1050), (40, 78), (3300, 1500), 8)
cv2.imwrite(A + 'tablo_stage1_tam_e_a.webp', t[:, :w], Q); cv2.imwrite(A + 'tablo_stage1_tam_e_b.webp', t[:, w:], Q); cv2.imwrite('/tmp/h/k2.jpg', t[850:1300, 2000:2800])
