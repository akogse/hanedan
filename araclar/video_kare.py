"""N88-i: ChatGPT videosunu sayfaya çevirir (ffmpeg gerekmez; OpenCV).
Kullanim: python araclar/video_kare.py video.mp4 cikti.webp KARE_SAYISI siyah|magenta [--en 512]
siyah   : saydamlık yok (oyunda ADD karışımı) - A3/A4 ve benzeri ışık efektleri
magenta : magenta zemin anahtarlanır (saydam), kenarda pembe hale bırakmaz
Çıktı: kareler yatay ızgarada + cikti.json (frameWidth, frameHeight, frames)."""
import sys, json, math
import cv2, numpy as np
from PIL import Image

vid, cik, N, mod = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
en = int(sys.argv[sys.argv.index('--en') + 1]) if '--en' in sys.argv else 512
assert mod in ('siyah', 'magenta')
cap = cv2.VideoCapture(vid)
tum = []
while True:
    ok, f = cap.read()
    if not ok: break
    tum.append(f)
assert len(tum) >= N, f'videoda {len(tum)} kare var, {N} istendi'
kareler = []
for i in (round(k * (len(tum) - 1) / max(1, N - 1)) for k in range(N)):
    f = tum[i]
    h = round(f.shape[0] * en / f.shape[1])
    f = cv2.resize(f, (en, h), interpolation=cv2.INTER_AREA)
    rgb = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32)
    if mod == 'magenta':
        r, g, b = rgb[..., 0], rgb[..., 1], rgb[..., 2]
        baskin = np.clip((np.minimum(r, b) - g) / 255.0, 0, 1)
        a = 1.0 - np.clip((baskin - 0.08) / 0.62, 0, 1)
        tasma = np.clip(np.minimum(r, b) - g, 0, None)
        rgb[..., 0] = r - tasma * (a < 0.999)
        rgb[..., 2] = b - tasma * (a < 0.999)
        alfa = (a * 255).astype(np.uint8)
    else:
        # sıkıştırma gürültüsü ADD'de gri pus yapmasın
        rgb = np.where(rgb.max(axis=2, keepdims=True) < 10, 0, rgb)
        alfa = np.full(rgb.shape[:2], 255, np.uint8)
    kareler.append(Image.fromarray(np.dstack([np.clip(rgb, 0, 255).astype(np.uint8), alfa])))
w, h = kareler[0].size
sut = max(1, min(N, 4096 // w))
sayfa = Image.new('RGBA', (w * sut, h * math.ceil(N / sut)), (0, 0, 0, 0 if mod == 'magenta' else 255))
for k, im in enumerate(kareler):
    sayfa.paste(im, ((k % sut) * w, (k // sut) * h))
sayfa.save(cik, 'WEBP', quality=90, method=6)
json.dump({'frameWidth': w, 'frameHeight': h, 'frames': N}, open(cik.rsplit('.', 1)[0] + '.json', 'w'))
print(cik, sayfa.size, N, 'kare')
