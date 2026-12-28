# 28 Ara: 31'in ana yolu kapi agzina dogru daralir (ust kenar 18 px iner): yol surun ayagina carpiyordu. Bir kez kosulur.
import cv2, numpy as np
F = __file__.rsplit('/araclar', 1)[0] + '/assets/tablo_stage15_donus_boyali.webp'; a = cv2.imread(F); X0, Y0, W, H = 1750, 900, 600, 200
p = a[Y0:Y0 + H, X0:X0 + W]; y, x = np.mgrid[0:H, 0:W].astype(np.float32); s = lambda t: np.clip(t, 0, 1) ** 2 * (3 - 2 * np.clip(t, 0, 1))
d = 20 * s((x - 170) / 170) * s((470 - x) / 60) * s((y - 12) / 80) * s((172 - y) / 60); a[Y0:Y0 + H, X0:X0 + W] = cv2.remap(p, x, y - d, cv2.INTER_LINEAR)
cv2.imwrite(F, a, [cv2.IMWRITE_WEBP_QUALITY, 92])
