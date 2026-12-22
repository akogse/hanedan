"""N176-a: tablo/harita gorsellerini ekranda gosterildigi en buyuk boyuta (notlar/inceleme/doku_olcek.json, r) kucultup webp'e kodlayarak
boyut + PSNR/SSIM (orijinale geri buyutulmus karsilastirma) + 1:1 kirpik olcer. Kullanim: python araclar/harita_kucult_olcum.py [kalite=80] [yaz klasoru]"""
import json, os, sys, io
import numpy as np
from PIL import Image
from scipy.ndimage import uniform_filter
sys.stdout.reconfigure(encoding='utf-8')
Q = int(sys.argv[1]) if len(sys.argv) > 1 else 80
YAZ = sys.argv[2] if len(sys.argv) > 2 else None
def psnr(a, b):
    m = np.mean((a - b) ** 2); return 99.0 if m < 1e-9 else 10 * np.log10(255.0 ** 2 / m)
def ssim(a, b, w=8):
    a, b = a.mean(2), b.mean(2); ma, mb = uniform_filter(a, w), uniform_filter(b, w)
    saa = uniform_filter(a * a, w) - ma ** 2; sbb = uniform_filter(b * b, w) - mb ** 2; sab = uniform_filter(a * b, w) - ma * mb
    c1, c2 = (0.01 * 255) ** 2, (0.03 * 255) ** 2
    return float((((2 * ma * mb + c1) * (2 * sab + c2)) / ((ma ** 2 + mb ** 2 + c1) * (saa + sbb + c2))).mean())
T = json.load(open('notlar/inceleme/doku_olcek.json', encoding='utf-8'))
top = [0, 0, 0, 0]; sat = []
for k, v in sorted(T.items()):
    if not v['dosya'].endswith('.webp') or not k.startswith('tablo_'): continue
    im = Image.open(v['dosya']).convert('RGB'); W, H = im.size
    r = min(1.0, max(0.5, np.ceil(v['r'] * 20) / 20 + 0.05))  # olculen en buyuk olcek + 1 adim pay (0,05)
    w2, h2 = round(W * r), round(H * r)
    kucuk = im.resize((w2, h2), Image.LANCZOS); b = io.BytesIO(); kucuk.save(b, 'WEBP', quality=Q, method=6)
    geri = Image.open(io.BytesIO(b.getvalue())).convert('RGB').resize((W, H), Image.LANCZOS)
    # karsilastirma ekran boyutunda: asil ekran boyutuna (w2) indirgenmis ile kodlanmis olan
    ref = im.resize((w2, h2), Image.LANCZOS); a = np.asarray(ref, np.float32); c = np.asarray(Image.open(io.BytesIO(b.getvalue())).convert('RGB'), np.float32)
    p, s = psnr(a, c), ssim(a, c); eski = os.path.getsize(v['dosya'])
    sat.append((k, W, w2, eski, len(b.getvalue()), p, s)); top[0] += eski; top[1] += len(b.getvalue()); top[2] += p < 32 or s < 0.975
    if YAZ:
        os.makedirs(YAZ, exist_ok=True); y, x = h2 // 2 - 128, w2 // 2 - 128
        Image.fromarray(np.concatenate([a[y:y + 256, x:x + 256], c[y:y + 256, x:x + 256]], 1).astype(np.uint8)).save(os.path.join(YAZ, k + '_1_1.png'))
for x in sat: print('%-22s %d->%d  %5d KB -> %5d KB  PSNR %.1f SSIM %.4f' % (x[0], x[1], x[2], x[3] / 1024, x[4] / 1024, x[5], x[6]))
print('TOPLAM q%d: %d dosya  %.1f MB -> %.1f MB (kazanc %.1f MB)  esik alti: %d' % (Q, len(sat), top[0] / 1048576, top[1] / 1048576, (top[0] - top[1]) / 1048576, top[2]))
