# N335: kule kaidesi (yuva plakasi) haritalardaki BOYALI plakadan kesilir. Piksel uretilmez/boyanmaz: yalniz alfa maskesi (olculen dis hat) hesaplanir.
# python -X utf8 -E araclar/n335_kaide.py [onizleme.png]   -> assets/kaide[_hava].webp (hepsi ayni tuval: 288x176, plaka genisligi 264 px)
import os, sys, numpy as np, cv2
from PIL import Image
AS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets')
# ad: (resim, yuva dunya x, y)
KAYNAK = {'kaide': ('tablo_stage10_tam_t', 1488, 337), 'kaide_gece': ('tablo_stage1_donus_e', None, 0), 'kaide_kis': ('tablo_stage10_donus_t', None, 1),
          'kaide_firtina': ('tablo_stage2_donus_e', None, 1), 'kaide_mor': ('tablo_stage16_tam_e', None, 4)}
# kirpimda (380x260) plakanin sol, sag, ust, alt siniri ve tas yuksekligi (px, gozle)
HAT = {'kaide': (67, 319, 78, 209, 14), 'kaide_gece': (95, 300, 82, 200, 14), 'kaide_kis': (79, 320, 90, 223, 17), 'kaide_firtina': (86, 301, 80, 200, 14), 'kaide_mor': (89, 296, 82, 208, 16)}
TW, TH, GEN = 288, 176, 264
def spot(img, k):
    import re
    s = open(os.path.join(AS, '..', 'kaynak', 'oyun.js'), encoding='utf8').read(); ad = 'harita_' + re.sub(r'^tablo_|_[et]$', '', img)
    b = s[s.index('\n  ' + ad + ': {'):]; b = b[b.index('\n    spots: ['):]; return [tuple(map(int, p)) for p in re.findall(r'b\((-?\d+), (-?\d+)\)', b[:b.index('],')])][k]
def kes(ad, img, x, y):
    if x is None: x, y = spot(img, y)
    I = Image.open(os.path.join(AS, img + '.webp')).convert('RGB'); s = I.width / 3678.75; cx, cy = (x + 687.375) * s, (y + 22 + 698.25) * s
    c = np.asarray(I.crop((int(cx - 190), int(cy - 130), int(cx + 190), int(cy + 130))))[..., ::-1].copy(); h, w = c.shape[:2]
    # dis hat = ust elips + tas yuksekligi kadar asagi kaymis ayni elips (govde). Kaba olcu gozle (HAT), ince ayar +-4 px: dis hat boyunca kenar gucu
    g = cv2.GaussianBlur(c, (3, 3), 0).astype(np.float32); G = np.sqrt(sum(cv2.Sobel(g[..., i], 5, 1, 0) ** 2 + cv2.Sobel(g[..., i], 5, 0, 1) ** 2 for i in range(3)))
    t = np.linspace(0, 2 * np.pi, 180, endpoint=False); X0, X1, Y0, Y1, H = HAT[ad]; en = (-1,)
    def hat(x0, x1, y0, y1, H):
        cx, A, B = (x0 + x1) / 2, (x1 - x0) / 2, (y1 - y0 - H) / 2; return cx + A * np.cos(t), y0 + B + B * np.sin(t) + np.where(np.sin(t) > 0, H, 0)
    import itertools
    for d in itertools.product(range(-4, 5, 2), range(-4, 5, 2), range(-4, 5, 2), range(-4, 5, 2), (-3, 0, 3)):
        q = (X0 + d[0], X1 + d[1], Y0 + d[2], Y1 + d[3], H + d[4]); X, Y = hat(*q); v = G[np.clip(Y, 0, h - 1).astype(int), np.clip(X, 0, w - 1).astype(int)].mean()
        if v > en[0]: en = (v, *q)
    X, Y = hat(*en[1:]); P = np.stack([X, Y], 1); M = np.zeros((h * 8, w * 8), np.uint8); cv2.fillPoly(M, [np.round(cv2.convexHull(np.float32(P)) * 8 + 4).astype(np.int32)], 255)
    M = cv2.erode(M, cv2.getStructuringElement(2, (17, 17))); M = cv2.resize(M, (w, h), interpolation=cv2.INTER_AREA)   # 1 px ice: cimen kenari kalmasin
    bx, by, bw, bh = cv2.boundingRect((M > 128).astype(np.uint8)); return c[..., ::-1], M, (bx, by, bw, bh), en
if __name__ == '__main__':
    oz = []
    for ad, (img, x, y) in KAYNAK.items():
        c, M, (bx, by, bw, bh), en = kes(ad, img, x, y); k = GEN / bw; im = Image.fromarray(np.dstack([c, M]).astype(np.uint8), 'RGBA')
        p = np.asarray(im).astype(np.float32); p[..., :3] *= p[..., 3:] / 255   # on carpimli olcekleme: kenarda renk sizmaz
        A = np.float32([[k, 0, TW / 2 - (bx + bw / 2) * k], [0, k, TH / 2 - (by + bh / 2) * k]]); r = np.clip(cv2.warpAffine(p, A, (TW, TH), flags=cv2.INTER_CUBIC), 0, 255); al = r[..., 3:]
        r[..., :3] = np.where(al > 0, r[..., :3] * 255 / np.maximum(al, 1), 0); o = Image.fromarray(np.clip(r, 0, 255).astype(np.uint8), 'RGBA'); o.save(os.path.join(AS, ad + '.webp'), quality=92, method=6, exact=False)
        print(ad, img, 'kaynak plaka', bw, 'x', bh, 'olcek %.2f' % k, 'hat', en[1:], os.path.getsize(os.path.join(AS, ad + '.webp')), 'bayt'); oz.append((o, Image.fromarray(c)))
    if len(sys.argv) > 1:
        w = Image.new('RGB', (len(oz) * 590, 1200))
        for i, (o, c) in enumerate(oz):
            w.paste(c.resize((570, 390)), (i * 590, 0))
            for j, z in enumerate(((92, 70, 38), (150, 160, 185))):
                b = Image.new('RGB', o.size, z); b.paste(o, (0, 0), o); w.paste(b.resize((576, 352), 3), (i * 590, 410 + j * 370))
        w.save(sys.argv[1])
