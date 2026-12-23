# N266: duzeltme paketi 2 GENEL: TABLO verisinden (spots/paths/castle) B+ (0,8) + E genisletme ile kalan yuvalar icin en kucuk duzeltme onerisi (dunya birimi).
# Kurallar: B+ modeli madde 1 (3 ekran) + madde 3 (kale alt HUD); yakin_mi (N249 SERT dikey + plaka elipsi); yola >=72 px-esdeger (ve <=125); G8h (dunya); yuva sayisi >= 9; kale kutusu ve yasak kutular disinda.
# python -X utf8 -E araclar/duzeltme2_genel.py <anahtar> [--yasak "x0,y0,x1,y1;..." (1536 px)] [--cikti klasor]
import sys, os, re, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
from PIL import Image
import e_paketi_uret as E, bplus_model as M, duzeltme_olc as DO, harita_paket_f78 as H
KOK = E.KOK
def yollar(t):
    m = re.search(r'paths: \[(.*?)\],\n    (?:alan|spots|castle|ankraj)', t, re.S); out = []
    for p in re.findall(r'\[((?:b\(-?[\d.]+, ?-?[\d.]+\),? ?)+)\]', m.group(1)) if m else []:
        out.append([(float(x), float(y)) for x, y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)', p)])
    return out
def geom(tb, Wi):
    k = E.RE_ / tb['sw']; Gx = -tb['ex'] * k; Gy = -160 * k - tb['ey'] * k; Gw = E.RE_ + 2 * tb['ex'] * k; s = Wi / Gw
    return k, Gx, Gy, Gw, s
def yoldist(p, ys): return min(float(np.min(np.hypot(y[:, 0] - p[0], y[:, 1] - p[1]))) for y in ys)
def sik(c):
    c = np.array(c, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); t = np.arange(0, L[-1], 12.0); return np.stack([np.interp(t, L, c[:, 0]), np.interp(t, L, c[:, 1])], 1)
def degerlendir(T, key, spots, castle, gx):
    r = M.tum(T, 'harita_' + key, spots=spots, castle=castle, gx=gx); bad = sorted({i for v in r.values() for i in v['bad']}); m3 = max(v['m3px'] for v in r.values()); return r, bad, m3
def calistir(key, yasak_px=(), gx=None, cikti=None, maske=None, castle_ov=None, kale_cak=None, zorunlu=(), ad_ek='', spots_ov=None):
    T = E.tablo(); tb = T['harita_' + key]; v = M.veri(T, 'harita_' + key); spots = list(spots_ov) if spots_ov else list(v['spots']); castle = castle_ov or v['castle']
    ad = key; gx = gx if gx is not None else json.load(open(os.path.join(KOK, 'notlar/inceleme/e_paketi', ad, 'genislesme.json'), encoding='utf-8'))['yan_dunya_birimi']
    src = os.path.join(KOK, 'assets', tb['img'] + '.webp'); I = Image.open(src).convert('RGB'); Wi = I.size[0] // 2; k, Gx, Gy, Gw, s = geom(tb, Wi)
    P = lambda p: ((p[0] - Gx) * s, (p[1] - Gy) * s)
    yol = [sik(c) for c in yollar(tb['t'])]; px = 1 / s   # 1 px = px birim
    yasak = [(Gx + x0 / s, Gy + y0 / s, Gx + x1 / s, Gy + y1 / s) for x0, y0, x1, y1 in yasak_px]
    kb = (castle[0] - 260, castle[1] - 240, castle[0] + 260, castle[1] + 200) if castle else None
    r0, bad0, m30 = degerlendir(T, key, spots, castle, gx)
    cur = list(spots); log = []; silinen = []
    MK = None
    if maske:
        MK = np.asarray(Image.open(maske).convert('RGBA'))[:, :, 3] > 128; Hm, Wm = MK.shape; k_, Gx_, Gy_, Gw_, _ = geom(tb, Wi); Gh_ = (tb['sh'] + 2 * tb['ey']) * k_
    def maskede(c):
        if MK is None: return False
        cx = (c[0] - Gx_) / Gw_ * Wm; cy = (c[1] - Gy_) / Gh_ * Hm; yy, xx = np.ogrid[:Hm, :Wm]; e = ((xx - cx) / (135 / Gw_ * Wm)) ** 2 + ((yy - cy) / (70 / Gh_ * Hm)) ** 2 <= 1
        return bool(e.any() and MK[e].mean() > 0.05)
    def uygun(c, digerler):
        if maskede(c): return False
        if kale_cak and kale_cak(c): return False
        if not (115 <= c[0] <= E.RE_ - 115 + (0 if tb['ex'] == 0 else 288 * 0)): return False
        if kb and kb[0] <= c[0] <= kb[2] and kb[1] <= c[1] <= kb[3]: return False
        if any(a[0] <= c[0] <= a[2] and a[1] <= c[1] <= a[3] for a in yasak): return False
        d = yoldist(c, yol)
        if not (72 * px <= d <= 125 * px): return False
        return not any(H.yakin_mi(c[0], c[1], q[0], q[1]) for q in digerler)
    guard = 0
    for i0 in zorunlu:
        o = cur[i0 - 1]; dig = [q for j, q in enumerate(cur) if j != i0 - 1]; en = None
        for d in range(0, 700, 20):
            for dx in (0, -60, 60, -120, 120, -200, 200, -300, 300, -450, 450):
                for dy in ((d, -d) if d else (0,)):
                    c = (o[0] + dx, o[1] + dy)
                    if uygun(c, dig): en = c; break
                if en: break
            if en: break
        log.append(dict(no=i0, eski=[round(o[0]), round(o[1])], yeni=[round(en[0]), round(en[1])] if en else None, neden='kale kutusu'))
        if en: cur[i0 - 1] = en
    def tasi(i, ymin_izin):
        o = cur[i - 1]; dig = [q for j, q in enumerate(cur) if j != i - 1]
        for d in range(0, 900, 20):
            for dx in (0, -60, 60, -120, 120, -200, 200, -300, 300, -450, 450):
                c = (o[0] + dx, max(o[1] + d, ymin_izin) if d == 0 else max(o[1] + d, ymin_izin))
                if uygun(c, dig): return c
        return None
    while guard < 14:
        guard += 1; r, bad, m3 = degerlendir(T, key, cur, castle, gx)
        if not bad and m3 <= 0.5: break
        if bad:
            i = bad[0]; o = cur[i - 1]; en = None
            for d in range(20, 700, 20):
                for dx in (0, -60, 60, -120, 120, -200, 200, -300, 300):
                    for dy in (d, -d):
                        c = (o[0] + dx, o[1] + dy); dig = [q for j, q in enumerate(cur) if j != i - 1]
                        if not uygun(c, dig): continue
                        t = cur[:i - 1] + [c] + cur[i:]; rr, bb, mm = degerlendir(T, key, t, castle, gx)
                        if i not in bb and len(bb) <= len(bad) - 1 and mm <= m3 + 0.01: en = c; break
                    if en: break
                if en: break
            if en: cur[i - 1] = en; log.append(dict(no=i, eski=[round(o[0]), round(o[1])], yeni=[round(en[0]), round(en[1])]))
            elif len(cur) > 9: cur.pop(i - 1); log.append(dict(no=i, eski=[round(o[0]), round(o[1])], yeni=None))
            else: log.append(dict(no=i, eski=[round(o[0]), round(o[1])], yeni='YER YOK (9 alt sinir)')); break
        else:   # madde 3: kale alt HUD'a giriyor: en ust plakalarin y alt sinirini yukselt
            zmin = min(v['z0'] for v in r.values()); gerek = m3 / (zmin * 1.0) + 30
            ymin_izin = min(q[1] for q in cur) + gerek; degisti = False
            for i, q in sorted(enumerate(cur, 1), key=lambda t: t[1][1]):
                if q[1] >= ymin_izin: break
                c = tasi(i, ymin_izin)
                if c: log.append(dict(no=i, eski=[round(q[0]), round(q[1])], yeni=[round(c[0]), round(c[1])])); cur[i - 1] = c; degisti = True
                elif len(cur) > 9: log.append(dict(no=i, eski=[round(q[0]), round(q[1])], yeni=None)); cur.pop(i - 1); degisti = True; break
            if not degisti: break
    r1, bad1, m31 = degerlendir(T, key, cur, castle, gx)
    # G8h
    kbp = (kb[0], kb[1], kb[2], kb[3]) if kb else None; yol_d = {i: [tuple(p) for p in c] for i, c in enumerate([np.array(c) for c in yollar(tb['t'])])}
    # DO.g8h world; dunya px olcegi 0.5333 ('K') bu fonksiyonda kullanilmaz
    ys = {str(i): [tuple(p) for p in c] for i, c in enumerate(yollar(tb['t']))}
    g0 = DO.g8h(spots, ys, kbp, yasak); g1 = DO.g8h(cur, ys, kbp, yasak)
    allp = np.concatenate(yol); cov = lambda pl: sum(1 for q in allp if any(math.hypot(q[0] - p[0], q[1] - p[1]) <= 125 * px for p in pl)) / len(allp)
    out = dict(harita=ad, yuva_mevcut=len(spots), yuva_yeni=len(cur), mevcut=dict(bad={s: v['bad'] for s, v in r0.items()}, m3={s: v['m3px'] for s, v in r0.items()}), yeni=dict(bad={s: v['bad'] for s, v in r1.items()}, m3={s: v['m3px'] for s, v in r1.items()}),
               hareket=log, g8h_bos_aday=dict(mevcut=len(g0), yeni=len(g1)), kapsama=dict(mevcut=round(cov(spots), 3), yeni=round(cov(cur), 3)), yuvalar_yeni_dunya=[[round(a), round(b)] for a, b in cur], gx=gx)
    if cikti:
        os.makedirs(cikti, exist_ok=True); im = cv2.cvtColor(np.asarray(I.resize((Wi, I.size[1] // 2))), cv2.COLOR_RGB2BGR)
        for l in log:
            a = P(l['eski']); a = (int(a[0]), int(a[1]))
            cv2.line(im, (a[0] - 40, a[1] - 24), (a[0] + 40, a[1] + 24), (0, 0, 255), 7); cv2.line(im, (a[0] - 40, a[1] + 24), (a[0] + 40, a[1] - 24), (0, 0, 255), 7)
            if isinstance(l['yeni'], list):
                b = P(l['yeni']); b = (int(b[0]), int(b[1])); cv2.ellipse(im, b, (52, 28), 0, 0, 360, (0, 255, 0), 5); cv2.arrowedLine(im, a, b, (0, 215, 255), 3, tipLength=0.04)
        for pth in yol: cv2.polylines(im, [np.array([P(p) for p in pth], np.int32)], False, (255, 0, 255), 1)
        cv2.imwrite(os.path.join(cikti, ad + '_duzeltme_isaretli.png'), im); cv2.imwrite(os.path.join(cikti, ad + '_duzeltme_isaretli.jpg'), cv2.resize(im, (1300, int(1300 * im.shape[0] / im.shape[1]))), [cv2.IMWRITE_JPEG_QUALITY, 72])
        json.dump(out, open(os.path.join(cikti, 'oneri.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return out
if __name__ == '__main__':
    key = sys.argv[1]; ya = []
    if '--yasak' in sys.argv: ya = [tuple(float(v) for v in b.split(',')) for b in sys.argv[sys.argv.index('--yasak') + 1].split(';') if b]
    cik = os.path.join(KOK, 'notlar', 'inceleme', 'duzeltme_paketi_2', key)
    mk = sys.argv[sys.argv.index('--maske') + 1] if '--maske' in sys.argv else None
    o = calistir(key, ya, cikti=cik, maske=mk); print(json.dumps({k: o[k] for k in o if k != 'yuvalar_yeni_dunya'}, ensure_ascii=False))
