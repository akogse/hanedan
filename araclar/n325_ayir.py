# N325: gelen avlu resmini (avlu_normal/gece/kis/firtina.png, 1536x1024 RGBA) oyunun iki katmanina ayirir: avlu_arka[_hava].webp (zemin + arka sur) ve avlu_on[_hava].webp (on sur + iki giris diregi).
# Yalniz resmin kendi pikselleri kullanilir (boyama yok): on katman = on sur bandi maskesi (sablon.py ile AYNI hat), arka katman = geri kalan. Iki katman ust uste konunca resmin aynisi cikar.
# python -X utf8 -E araclar/n325_ayir.py <resim.png> <cikti_dizin> <normal|gece|kis|firtina> [--kutu 14,28] [--direk x1,x2,...]   (--direk: on surdaki kucuk direklerin tuval x'i; basliklari sur ustunu astigi icin maskeye eklenir)
# python -X utf8 -E araclar/n325_ayir.py --sablon <resim.png>   gecici deneme resmi (sablonun duz renkleri, saydam zemin); OYUNA KONMAZ
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
W, H = 1536, 1024; S = .76; OX, OY = 262, 14; HS = 80   # kale pikseli -> tuval; HS = sur yuksekligi (kale pikseli)
T = lambda p: (p[0] * S + OX, p[1] * S + OY)
def hat():
    P = [np.array(p, float) for p in [(-50, 880), (560, 1285), (1375, 880), (790, 535)]]
    def ch(p, c):
        o = []
        for i in range(len(p)): x, y = p[i], p[(i + 1) % len(p)]; o += [x + (y - x) * c, y - (y - x) * c]
        return o
    r = ch(P, .16)
    for _ in range(4): r = ch(r, .25)
    q = []
    for i in range(len(r)):
        x, y = r[i], r[(i + 1) % len(r)]; n = max(1, int(np.hypot(*(y - x)) // 6)); q += [x + (y - x) * t / n for t in range(n)]
    return q
on_mu = lambda p: p[1] > 880
acik = lambda p: 118 < p[0] < 282 and p[1] > 930
def direkler():
    q = sorted([p for p in hat() if acik(p)], key=lambda p: p[0]); return [T(q[0]), T(q[-1])]
def on_maske(direk=(), kutu=(14, 28)):
    # kutu = giris diregi yari genisligi ve sur ustunu asan boyu (sablon 13, 26); buyuk tutulursa direk cevresindeki ZEMIN pikselleri kalenin koprusunu orter
    M = Image.new('L', (W, H), 0); d = ImageDraw.Draw(M); q = hat()
    for i in range(len(q)):
        p, n = q[i], q[(i + 1) % len(q)]
        if acik(p) or acik(n) or not on_mu(p): continue
        a, b = T(p), T(n); d.polygon([(a[0], a[1] + 45), (b[0], b[1] + 45), (b[0], b[1] - HS * S - 5), (a[0], a[1] - HS * S - 5)], fill=255)
    for x, y in direkler(): d.rectangle((x - kutu[0], y - HS * S - kutu[1], x + kutu[0], y + 30), fill=255)
    for x in direk:
        ys = [T(p)[1] for p in q if on_mu(p) and abs(T(p)[0] - x) < 6]
        if ys: d.rectangle((x - 20, max(ys) - HS * S - 40, x + 20, max(ys)), fill=255)
    return M
def sablon(yol):
    I = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(I); q = hat(); d.polygon([T(p) for p in q], fill=(150, 150, 150, 255))
    for on in (False, True):
        for i in range(len(q)):
            p, n = q[i], q[(i + 1) % len(q)]
            if acik(p) or acik(n) or on_mu(p) != on: continue
            d.polygon([T(p), T(n), T((n[0], n[1] - HS)), T((p[0], p[1] - HS))], fill=(60, 120, 235, 255) if on else (40, 70, 150, 255)); d.line([T((p[0], p[1] - HS)), T((n[0], n[1] - HS))], fill=(200, 225, 255, 255), width=5)
    for x, y in direkler(): d.rectangle((x - 13, y - HS * S - 26, x + 13, y + 6), fill=(255, 150, 20, 255))
    I.save(yol)
def ayir(yol, cik, hava, direk=(), kutu=(14, 28)):
    I = Image.open(yol)
    if I.size != (W, H) or I.mode != 'RGBA': print('BULGU: 1536x1024 RGBA degil', I.size, I.mode); return 1
    a = np.asarray(I).copy(); al = a[..., 3].astype(float); m = np.asarray(on_maske(direk, kutu).filter(ImageFilter.GaussianBlur(1))) / 255.0; bul = []
    if al[:8].max() > 8 or al[-8:].max() > 8 or al[:, :8].max() > 8 or al[:, -8:].max() > 8: bul.append('kenar saydam degil (zemin rengi kalmis ya da sur tuvalden tasiyor)')
    ref = Image.new('L', (W, H), 0); ImageDraw.Draw(ref).polygon([T(p) for p in hat()], fill=255); r = np.asarray(ref) > 0
    if (al[r] > 128).mean() < .97: bul.append('avlu zemini sablonu doldurmuyor: %%%.0f' % (100 * (al[r] > 128).mean()))
    ys, xs = np.nonzero(al > 40); print('opak kutu', xs.min(), ys.min(), xs.max(), ys.max(), '(sablon 310 401 1225 941)', 'BB', [round(v, 3) for v in ((xs.min() - OX) / 912, (ys.min() - OY) / 912, (xs.max() - OX) / 912, (ys.max() - OY) / 912)])
    for n, mm in (('arka', 1 - m), ('on', m)):
        # arka katman on sur maskesinin altinda da dolu kalir (dikis/sacak olmasin): yalniz on katman kesilir
        o = a.copy(); o[..., 3] = (al if n == 'arka' else al * mm).round().astype(np.uint8); Image.fromarray(o).save(os.path.join(cik, 'avlu_%s%s.webp' % (n, '' if hava == 'normal' else '_' + hava)), 'WEBP', quality=90, method=4)
    for b in bul: print('BULGU', b)
    return 1 if bul else 0
if __name__ == '__main__':
    a = sys.argv[1:]
    if a[0] == '--sablon': sablon(a[1]); sys.exit(0)
    dr = []; ku = (14, 28)
    if '--kutu' in a: i = a.index('--kutu'); ku = tuple(float(x) for x in a[i + 1].split(',')); del a[i:i + 2]
    if '--direk' in a: i = a.index('--direk'); dr = [float(x) for x in a[i + 1].split(',')]; del a[i:i + 2]
    sys.exit(ayir(a[0], a[1], a[2], dr, ku))
