"""N156: Kizil Ay kule/kale siluetini referans gorselle karsilastirir (bitmis dosyalar uzerinden, oyun birimi koordinatinda).
Kule: ayak noktasi (xt ox,oy) ve gorunur genislik (xt w) ile ayni duzleme konur; tam siluet ortusmesi ve taban dairesi bandi ortusmesi.
Kale: 1200x1200 tuval ayni; ortusme + KOPRU_AYAK / KALE_KAPI noktalarinin altindaki piksel.
Kullanim: python -E -P araclar/kule_siluet.py [--esik 0.92]"""
import json, os, re, sys
import numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OY = open(os.path.join(KOK, 'kaynak/oyun.js'), encoding='utf-8').read()
XT = {m.group(1): (float(m.group(2)), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'^\s*(kule_[a-z]+_\d): \{ w: ([\d.]+), ox: ([\d.]+), oy: ([\d.]+) \}', OY, re.M)}
ESIK = float(sys.argv[sys.argv.index('--esik') + 1]) if '--esik' in sys.argv else 0.92
R = 2  # piksel / birim
N = 700

def maske(yol, w, ox, oy):
    a = np.array(Image.open(yol).convert('RGBA'))
    H, W = a.shape[:2]
    k = w / W * R  # kaynak px -> tuval px
    im = Image.fromarray(((a[..., 3] > 40) * 255).astype(np.uint8)).resize((max(1, round(W * k)), max(1, round(H * k))), Image.BILINEAR)
    c = np.zeros((N, N), bool)
    x0 = int(round(N / 2 - ox * W * k)); y0 = int(round(N * 0.8 - oy * H * k))
    m = np.array(im) > 127
    ys0, xs0 = max(0, y0), max(0, x0)
    ye, xe = min(N, y0 + m.shape[0]), min(N, x0 + m.shape[1])
    c[ys0:ye, xs0:xe] = m[ys0 - y0:ye - y0, xs0 - x0:xe - x0]
    return c

def iou(a, b): return (a & b).sum() / max(1, (a | b).sum())
sonuc = {}; kotu = 0
for t in ['gozcu', 'kisla', 'ejder', 'ayaz', 'balista', 'firtina']:
    for n in (1, 2, 3):
        ad = f'kule_{t}_{n}'
        w, ox, oy = XT[ad]
        j = json.load(open(os.path.join(KOK, 'assets/kozmetik', ad + '_kizilay.json')))
        a = maske(os.path.join(KOK, 'assets', ad + '.webp'), w, ox, oy)
        b = maske(os.path.join(KOK, 'assets/kozmetik', ad + '_kizilay.webp'), j['w'], j['ox'], j['oy'])
        ys = np.nonzero(a.any(1))[0]; yb = ys.max()
        genis = int(a[max(ys.min(), yb - int(0.3 * a[yb - 40:yb + 1].sum(1).max())):yb + 1].sum(1).max())
        band = slice(yb - int(0.3 * genis), yb + 1)
        full, taban = iou(a, b), iou(a[band], b[band])
        # taban dairesi genisligi (alttaki %30 bant, en genis satir) birim
        gw = lambda m: m[band].sum(1).max() / R
        sonuc[ad] = (round(full, 3), round(taban, 3), round(gw(a), 1), round(gw(b), 1))
        ok = taban >= ESIK
        kotu += not ok
        print(f'{ad:16s} siluet {full:.3f}  taban-bandi {taban:.3f}  taban genisligi ref {gw(a):6.1f} yeni {gw(b):6.1f}  {"" if ok else "ESIK ALTI(taban)"}{"" if full >= ESIK else " (tam siluet < esik)"}')
# kale
ref = np.array(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))[..., 3] > 40
yeni = np.array(Image.open(os.path.join(KOK, 'assets/kozmetik/kale_kizilay.webp')).convert('RGBA'))
print(f'kale siluet {iou(ref, yeni[..., 3] > 40):.3f}  boyut {yeni.shape[1]}x{yeni.shape[0]} (ref {ref.shape[1]}x{ref.shape[0]})')
for ad, (fx, fy) in {'KOPRU_AYAK': (0.115, 0.915), 'KALE_KAPI': (0.3, 0.77)}.items():
    px = (int(fx * 1200), int(fy * 1200))
    print(f'  {ad} ({fx},{fy}) altinda ref alfa={int(ref[px[1], px[0]])} yeni alfa={int(yeni[px[1], px[0], 3] > 40)}')
sys.exit(1 if kotu else 0)
