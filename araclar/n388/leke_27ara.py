# 27 Ara: plaka tasindiktan sonra kalan lekeler (1. bolum tepe solu, 5t ucuncu plaka yani, 31. bolum eski plaka yeri) komsu cayirla kapatilir (renk gecisi cozumlu klon).
import cv2, numpy as np
A = __file__.rsplit('/araclar', 1)[0] + '/assets/'; Q = [cv2.IMWRITE_WEBP_QUALITY, 90]
def klon(a, hedef, eks, kaynak, ac=0):
    r = max(eks) + 12; m = np.zeros((2 * r, 2 * r), np.uint8); cv2.ellipse(m, (r, r), eks, ac, 0, 360, 255, -1)
    x, y = kaynak; p = a[y - r:y + r, x - r:x + r].copy(); return cv2.seamlessClone(p, a, m, hedef, cv2.NORMAL_CLONE)
a, b = (cv2.imread(A + f'tablo_stage1_tam_e_{k}.webp') for k in 'ab'); w = a.shape[1]; t = np.concatenate([a, b], 1)
t = klon(t, (2404, 1000), (92, 118), (3300, 1180)); t = klon(t, (2220, 985), (150, 48), (3300, 1500))
cv2.imwrite(A + 'tablo_stage1_tam_e_a.webp', t[:, :w], Q); cv2.imwrite(A + 'tablo_stage1_tam_e_b.webp', t[:, w:], Q)
k = cv2.imread(A + 'tablo_stage15_donus_boyali.webp'); k = klon(k, (1792, 1185), (132, 88), (2090, 420)); cv2.imwrite(A + 'tablo_stage15_donus_boyali.webp', k, Q)
s = cv2.imread(A + 'tablo_stage5_tam_e.webp'); s = klon(s, (2655, 850), (58, 62), (1491, 1405)); cv2.imwrite(A + 'tablo_stage5_tam_e.webp', s, Q)
