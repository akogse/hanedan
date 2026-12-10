"""Tek tablo videosu için maske: yalnız HIZLI değişen yerler (akan su, şelale, ateş, bulut).
Yapay zekâ videolarında bütün sahne yavaşça 'yüzer' (dalgalanma); bu yavaş kayma kare-kare farkta küçük kalır,
akan su ise her karede değişir. Kare-kare ortalama fark eşiği bu ikisini ayırır.
kullanım: python3 araclar/tablo_maske.py video.mp4 maske.png [--esik 6]"""
import sys, numpy as np, cv2
from PIL import Image
a = sys.argv[1:]; ESIK = 6.0
if '--esik' in a: i = a.index('--esik'); ESIK = float(a[i + 1]); del a[i:i + 2]
vid, out = a
c = cv2.VideoCapture(vid); fps = c.get(5) or 24; F = []; i = 0
adim = max(1, round(fps / 12))
while True:
    ok, im = c.read()
    if not ok: break
    if i % adim == 0: F.append(cv2.cvtColor(cv2.resize(im, (1024, 683)), cv2.COLOR_BGR2GRAY).astype(np.float32))
    i += 1
A = np.array(F)
d = cv2.GaussianBlur(np.abs(np.diff(A, axis=0)).mean(0), (0, 0), 3)
st = A.std(0)
temiz = float(np.median(st)) < 0.3  # yüzmeyen video: durağan yerler birebir sabit -> yavaş sis/duman/bayrak da alınır
m = ((d > ESIK) | (temiz & (cv2.GaussianBlur(st, (0, 0), 2) > 0.8))).astype(np.uint8) * 255
m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, l, s, _ = cv2.connectedComponentsWithStats(m)
k = np.zeros_like(m)
for j in range(1, n):
    if s[j, 4] > (300 if temiz else 1500): k[l == j] = 255
k = cv2.morphologyEx(k, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
k = cv2.dilate(k, np.ones((5, 5), np.uint8))
al = cv2.GaussianBlur(k, (0, 0), 4)
img = np.dstack([np.full(k.shape + (3,), 255, np.uint8), al])
Image.fromarray(img, 'RGBA').save(out)
print(f'{out}: {"temiz (yüzme yok)" if temiz else "yüzen video: yalnız hızlı akış"}; hızlı hareket alanı %{(k > 0).mean() * 100:.1f}')
