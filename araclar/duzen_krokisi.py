# N191 (G8/G9): s12 dönüş düzeni = İNCELEYENİN VERDİĞİ noktalar (Catmull-Rom); araç yalnız ölçer, yuvaları kurala göre ince ayarlar (snap) ve kroki çizer.
# Kullanım: python -E araclar/duzen_krokisi.py [--yaz]   Çıktı: notlar/inceleme/paket11/11c1c/{kroki_s12d_v2.png, duzen_s12d_v2.json}, yol/yuva ölçüm dosyası ../h için --bot yazar.
# TABLO'ya YAZMAZ. Dünya birimi; ekran genişliği W=1920 (inceleyen).
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY, yuva_yarar as Y, harita_denetim as HD
from PIL import Image, ImageDraw
KOK = HD.KOK; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1c')
W = 1920.0; ALAN = (-60, 990); KALE_G = 440; ANKRAJ = (1880, 700); YOL_EN = 60.0; GIRIS = 380.0
A, B = (880, 470), (1160, 760)
UST = [(360, -60), (420, 180), (620, 360), A]
SOL = [(-60, 330), (250, 300), (560, 420), A]
ALT = [(-60, 930), (300, 960), (700, 900), (980, 820), B]
AB = [(1000, 560), B]                      # A'dan B'ye (A sonrası)
S = [(1320, 620), (1430, 470), (1560, 520), (1620, 760), (1700, 860), (1800, 720), ANKRAJ]   # B sonrası
KOLLAR = {'ust': UST + AB + S, 'sol': SOL + AB + S, 'alt': ALT + S}
BIRLESME = {'ust': A, 'sol': A, 'alt': B}
HEDEF = [  # (ad, yaklaşık yer): inceleyenin tarifi; en yakın GEÇERLİ yere oturtulur, oturmazsa düşer
 ('A ust-sag', (1000, 380)), ('A ic kose sol-ust', (720, 250)), ('A-B ic taraf', (950, 690)),
 ('A-B boyu sag', (1130, 540)), ('A-B boyu sol', (860, 600)),
 ('B ic kose', (1050, 690)), ('B alti', (1200, 900)),
 ('S ic 1', (1300, 480)), ('S ic 2', (1440, 620)), ('S ic 3', (1730, 640)), ('S ic 4', (1540, 380)),
 ('son yaklasma 1', (1560, 900)), ('son yaklasma 2', (1830, 900)), ('alt kol ortasi', (500, 790)),
]
def uzun(c): return float(sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c, c[1:])))
def yollar(): return {k: [tuple(p) for p in TY.catmull(v)] for k, v in KOLLAR.items()}

def kesisim(yol):
    """kendi/arası kesişim ve düğüm: kolların birleşme öncesi parçaları birbirini ve kuyruğu kesmemeli; her kol kendini kesmemeli"""
    def seg(c): return list(zip(c, c[1:]))
    def ccw(a, b, c): return (c[1] - a[1]) * (b[0] - a[0]) - (b[1] - a[1]) * (c[0] - a[0])
    def kes(p, q):
        a, b = p; c, d = q
        if min(math.dist(a, A), math.dist(a, B)) < 60: return False   # birleşme noktası komşuluğu: kollar orada zaten birleşir
        return ccw(a, c, d) * ccw(b, c, d) < 0 and ccw(a, b, c) * ccw(a, b, d) < 0
    bul = []
    on = {}
    for k, c in yol.items():
        m = BIRLESME[k]; i = min(range(len(c)), key=lambda i: math.hypot(c[i][0] - m[0], c[i][1] - m[1])); on[k] = (c[:i + 1], c[i + 1:])
    for k, c in yol.items():   # kendini kesme
        s = seg(c)
        for i in range(len(s)):
            for j in range(i + 8, len(s)):
                if kes(s[i], s[j]): bul.append(f'{k} kendini keser ({round(s[i][0][0])},{round(s[i][0][1])})')
    ks = list(yol)
    for x in range(3):
        for y in range(x + 1, 3):
            a, b = ks[x], ks[y]
            for p in seg(on[a][0]):
                for q in seg(on[b][0]):
                    if kes(p, q): bul.append(f'{a} x {b} on parca keser ({round(p[0][0])},{round(p[0][1])})')
            for p in seg(on[a][0][:-10]):     # a'nın ön parçası b'nin kuyruğunu keser mi (birleşme noktası hariç)
                for q in seg(on[b][1]):
                    if kes(p, q): bul.append(f'{a}(on) x {b}(kuyruk) keser ({round(p[0][0])},{round(p[0][1])})')
    return sorted(set(bul))

def min_yaricap(c, ara=60):
    """en sıkı kavis yarıçapı (3 nokta, ara birim): yol genişliğinin >=2 katı olmalı"""
    pts = [c[i] for i in range(0, len(c), max(1, int(ara // 6)))]; en = (1e9, None)
    for a, b, d in zip(pts, pts[1:], pts[2:]):
        ab, bc, ca = math.dist(a, b), math.dist(b, d), math.dist(d, a); ar = abs((b[0] - a[0]) * (d[1] - a[1]) - (b[1] - a[1]) * (d[0] - a[0])) / 2
        r = ab * bc * ca / (4 * ar) if ar > 1e-6 else 1e9
        if r < en[0]: en = (r, (round(b[0]), round(b[1])))
    return en

def yerlestir(yol, kale_kutu):
    cl = {}
    for c in yol.values():
        for x, y in c: cl.setdefault(Y._hucre(x, y), (x, y))
    cl = list(cl.values()); sec = []; rapor = []
    gir = []
    for c in yol.values():
        acc = 0
        for a, b in zip(c, c[1:]):
            acc += math.dist(a, b)
            if acc > GIRIS: break
            gir.append(b)
    ort = sum(uzun(c) for c in yol.values()) / len(yol); esik = 0.08 * ort / Y.HUCRE
    def gdis(x, y, R): return all((x - p[0]) ** 2 + ((y - p[1]) * Y.HAT) ** 2 > R ** 2 for p in gir)
    def yd(x, y): return min(math.hypot(px - x, (py - y) * Y.HAT) for px, py in cl)
    def cov(x, y): return len({Y._hucre(px, py) for px, py in cl if (px - x) ** 2 + ((py - y) * Y.HAT) ** 2 <= 300 ** 2})
    def gecerli(x, y):
        if kale_kutu[0] - 125 <= x <= kale_kutu[2] + 125 and kale_kutu[1] - 60 <= y <= kale_kutu[3] + 60: return False
        if not gdis(x, y, 345): return False
        d = yd(x, y)
        if d < 120 or d > 320: return False
        if cov(x, y) < esik: return False
        if arazi_cakisir((x, y)): return False
        return all(((x - qx) / 250.0) ** 2 + ((y - qy) / 126.0) ** 2 >= 1 for qx, qy in sec)
    for ad, (tx, ty) in HEDEF:
        best = None
        for x in range(int(tx) - 220, int(tx) + 221, 10):
            for y in range(int(ty) - 220, int(ty) + 221, 10):
                if y < 100 or y > 950 or x < 100: continue
                d = math.hypot(x - tx, y - ty)
                if d <= 150 and (best is None or d < best[0]) and gecerli(x, y): best = (d, x, y)
        if best: sec.append((best[1], best[2])); rapor.append((ad, (best[1], best[2]), round(best[0])))
        else: rapor.append((ad, None, None))
    return sec, rapor

def kroki(yol, spots, kb, ad):
    S_ = 0.7; Wd, Hd = int(2304 * S_), int((ALAN[1] - ALAN[0] + 40) * S_); im = Image.new('RGB', (Wd, Hd), (60, 66, 62)); d = ImageDraw.Draw(im)
    P = lambda x, y: (x * S_, (y - ALAN[0] + 20) * S_)
    a, b = P(0, 0), P(W, 960); d.rectangle((a[0], a[1], b[0], b[1]), outline=(0, 200, 0), width=2)
    for c in yol.values():
        for x, y in c: q = P(x, y); d.ellipse((q[0] - 15, q[1] - 15, q[0] + 15, q[1] + 15), fill=(150, 110, 70))
    for x, y in spots: q = P(x, y + 24); d.ellipse((q[0] - 69 * S_ / 0.6 * 0.6, q[1] - 32 * S_ / 0.6 * 0.6, q[0] + 69 * S_ / 0.6 * 0.6, q[1] + 32 * S_ / 0.6 * 0.6), fill=(150, 150, 150), outline=(30, 30, 30), width=2)
    a, b = P(kb[0], kb[1]), P(kb[2], kb[3]); d.ellipse((a[0], b[1] - (b[1] - a[1]) * 0.45, b[0], b[1]), fill=(240, 220, 40))
    im.save(ad)

def main():
    mr = Y.menziller(); yol = yollar(); ax, ay = ANKRAJ
    kb = (ax - 0.115 * KALE_G, ay - 0.915 * KALE_G, ax + 0.885 * KALE_G, ay + 0.085 * KALE_G); avlu = (kb[0], ay - 0.30 * KALE_G, kb[2], kb[3])
    spots, hedef_rapor = yerlestir(yol, kb)
    r = {}
    for k, c in yol.items(): r['uzunluk_' + k] = round(uzun(c)); r['uzunluk/W_' + k] = round(uzun(c) / W, 2)
    r['kesisim_dugum'] = kesisim(yol)
    r['min_kavis_yaricap'] = {k: [round(min_yaricap(c)[0]), min_yaricap(c)[1]] for k, c in yol.items()}; r['yol_en'] = YOL_EN
    dd = dict(HD.veri()['harita_stage12_donus']); dd['paths'] = [[(round(x), round(y)) for x, y in c[::6]] for c in yol.values()]; dd['spots'] = spots; dd['mines'] = []
    an = Y.analiz(dd, mr); r['yuva_sayisi'] = len(spots); r['yuva_gereksiz'] = len(an['gereksiz']); r['yuva_cakisan'] = len(an['cakisan'])
    pc = [s['okcu1_pct'] for s in an['yuvalar']]; r['okcu_pay_min_%'] = min(pc); r['okcu_pay_ort_%'] = round(sum(pc) / len(pc), 1)
    for R in (345, 410):
        ih = 0; ilk = {}
        for k, c in yol.items():
            acc = 0; ilk[k] = None
            for a, b in zip(c, c[1:]):
                acc += math.dist(a, b)
                hit = any((b[0] - sx) ** 2 + ((b[1] - sy) * Y.HAT) ** 2 <= R ** 2 for sx, sy in spots)
                if hit and acc <= GIRIS: ih += 1
                if hit and ilk[k] is None: ilk[k] = round(acc)
        r[f'G8a_ihlal_R{R}'] = ih; r[f'ilk_menzile_giris_R{R}'] = ilk
    r['ilk_menzile_sn_R345(58-135 birim/sn)'] = {k: [round(v / 135, 1), round(v / 58, 1)] for k, v in r['ilk_menzile_giris_R345'].items() if v}
    xs = [x for c in yol.values() for x, y in c] + [s[0] for s in spots]; r['alan_x_%W'] = round((min(max(xs) + 115, 2304) - max(min(xs) - 115, 0)) / W * 100)
    r['avlu_%ekran'] = round(math.pi / 4 * (avlu[2] - avlu[0]) * (avlu[3] - avlu[1]) / (W * 960) * 100, 1)
    r['yuva_hedef_oturum'] = hedef_rapor
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if '--yaz' in sys.argv:
        os.makedirs(OUT, exist_ok=True)
        json.dump(dict(noktalar=KOLLAR, yuvalar=spots, olcum=r, kale=KALE_G, ankraj=ANKRAJ), open(os.path.join(OUT, 'duzen_s12d_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        kroki(yol, spots, avlu, os.path.join(OUT, 'kroki_s12d_v2.png'))
        h = os.path.join(KOK, '..', 'h')
        if os.path.isdir(h):
            json.dump({"24": [[[round(x), round(y)] for x, y in c] for c in yol.values()]}, open(os.path.join(h, 'yol_s12d_v2.json'), 'w'))
            json.dump({"24": spots}, open(os.path.join(h, 'yuva_s12d_v2.json'), 'w'))

# ---------------- N192: ARAZİ katmanları + yapılabilirlik denetimi (kroki 2) ----------------
# Renkli bölgeler düz/şematik. Dünya birimi (2304x1296 harita; oyun alanı y 10..990). Katmanlar inceleyenin arazi tarifinden; nehir güzergâhı tutarlılık için ayarlandı (not duzen_tasarim.md).
NEHIR = [(740, -60), (655, 110), (545, 225), (430, 265), (300, 205), (120, 185), (-60, 185)]   # donmuş dere: üst-ortadan sol kenara, sol kolun KUZEY kıyısı (sol kol güney kıyıdan gider, tek geçiş: üst kol köprüsü)
NEHIR_EN = 64
HENDEK = {'H1': [(1090, 40), (1170, 190), (1235, 330)], 'H2': [(1330, 20), (1420, 170), (1500, 300)], 'H3': [(1600, 120), (1640, 230), (1660, 300)]}   # yukarıdan çapraz inen 3 derin hat; uçları yolun S'sini belirler
HENDEK_EN = 70
ORMAN = [(0, 600), (380, 600), (400, 740), (300, 820), (120, 840), (0, 840)]                    # sol alt çam ormanı (alt kol ormanın güneyinden/aralığından geçer)
KERVAN = [(480, 808, 190, 56), (650, 788, 170, 62), (260, 840, 150, 56)]                          # terk edilmiş kervan: (cx, cy, en, boy) yol boyunca, yol dışında
KAYA = [(1930, -60), (2304, -60), (2304, 1100), (2050, 1100), (2030, 800), (1960, 380)]           # sağ 1/3 kayalık tepe + yıkık sur/gedik (kale sprite'ı bu bölgeyi örter)
ODAK = (1680, 372, 1825, 500)                                                                     # gedik önünde sancak sahnesi (x0,y0,x1,y1)
UFUK = (0, -220, 520, 10)                                                                         # sol üst ufuk: dağ geçidi (oynanır bandın DIŞI, üst çubuğun arkası)
# 5 oran: (ad, ekran oranı); H=1080 oyun birimi, MENU_UST=110, MENU_ALT=150 (kaynak/oyun.js); kenar düğmeleri için yan pay varsayımı 100 px
ORANLAR = [('4:3', 4 / 3), ('16:9', 16 / 9), ('19.5:9', 19.5 / 9), ('21:9', 21 / 9)]
HW, HH = 2304.0, 1296.0
def kamera(oran):
    Hs = 1080.0; Ws = Hs * oran; zc = max(Ws / HW, Hs / HH); y0, y1 = 10.0, 990.0
    sigz = (Hs - 110 - 150) / (y1 - y0); kesik = 1 - sigz / zc; z0 = zc if kesik <= 0.05 else max(zc * 0.8, sigz)
    cy = (y0 + y1) / 2 + (150 - 110) / 2 / z0 if (y1 - y0) * z0 <= Hs - 110 - 150 + 1 else y0 + (Hs / 2 - 110) / z0
    gor = (HW / 2 - Ws / (2 * z0), HW / 2 + Ws / (2 * z0))           # görünen x aralığı (dünya)
    emn = (cy + (110 - Hs / 2) / z0, cy + (Hs / 2 - 150) / z0)       # üst/alt çubuk arası güvenli y
    yan = 100 / z0
    return dict(z=round(z0, 3), gor_x=[round(gor[0]), round(gor[1])], guvenli_y=[round(emn[0]), round(emn[1])], guvenli_x=[round(max(0, gor[0]) + yan), round(min(HW, gor[1]) - yan)], duz_zemin_serit=z0 < zc - 0.001)

def pl_rect(s): return (s[0] - 115, s[1] + 24 - 53, s[0] + 115, s[1] + 24 + 53)    # plaka 230x106 (yuva+24)
def rect_cakis(a, b, pay=0): return not (a[2] + pay < b[0] or b[2] + pay < a[0] or a[3] + pay < b[1] or b[3] + pay < a[1])
def nokta_poligon(p, poly):
    x, y = p; ic = False
    for (x1, y1), (x2, y2) in zip(poly, poly[1:] + poly[:1]):
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1: ic = not ic
    return ic
def en_yakin_cizgi(p, c): return min(math.hypot(p[0] - q[0], p[1] - q[1]) for q in c)
def polyline_ince(c, adim=10):
    out = []
    for a, b in zip(c, c[1:]):
        n = max(1, int(math.dist(a, b) // adim)); out += [(a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n) for i in range(n)]
    return out + [c[-1]]
def poly_mesafe(p, poly): return 0 if nokta_poligon(p, poly) else min(en_yakin_cizgi(p, polyline_ince(poly + [poly[0]])), 1e9)

def arazi_denetim(yol, spots):
    r = {}; ust = yol['ust']; nh = polyline_ince(NEHIR)
    # köprü: üst kolun nehri kestiği yer
    gec = {}
    for k, c in yol.items():
        pts = [p for p in c if en_yakin_cizgi(p, nh) < NEHIR_EN / 2 + 8]
        gec[k] = [(round(p[0]), round(p[1])) for p in pts[::6]]
    kopru = None
    if gec['ust']: xs = [p[0] for p in gec['ust']]; ys = [p[1] for p in gec['ust']]; kopru = (round(sum(xs) / len(xs)), round(sum(ys) / len(ys)))
    r['nehri_kesen_kollar'] = {k: bool(v) for k, v in gec.items()}; r['kopru_merkezi'] = kopru
    r['kopru_uzunluk_yol_boyu'] = round(len(gec['ust']) * 6 * 6) if gec['ust'] else 0
    # (1)(2) yol hiçbir şeyin altından geçmez/nesne yola taşmaz: yola en yakın engel mesafeleri (yol ekseni - engel kenarı)
    d = {}
    for k, c in yol.items():
        d[k] = dict(
            hendek=round(min(en_yakin_cizgi(p, polyline_ince(h)) for p in c[::2] for h in HENDEK.values()) - HENDEK_EN / 2),
            orman=round(min(poly_mesafe(p, ORMAN) for p in c[::2])),
            kervan=round(min(max(0, math.hypot(max(abs(p[0] - cx) - w / 2, 0), max(abs(p[1] - cy) - h / 2, 0))) for p in c[::2] for cx, cy, w, h in KERVAN)),
            kaya=round(min(poly_mesafe(p, KAYA) for p in c[::2])),
            nehir=round(min(en_yakin_cizgi(p, nh) for p in c[::2] if not (k == 'ust' and p[1] > 150 and p[1] < 330)) - NEHIR_EN / 2),
            odak=round(min(math.hypot(max(ODAK[0] - p[0], 0, p[0] - ODAK[2]), max(ODAK[1] - p[1], 0, p[1] - ODAK[3])) for p in c[::2])))
    r['yol_engel_bosluk(yol ekseni - engel kenari; >= yol yarisi 30 + 40 pay = 70 olmali)'] = d
    # (2) plaka - engel çakışması
    ck = []
    for i, s in enumerate(spots):
        pr = pl_rect(s)
        for ad, g in [('orman', ORMAN), ('kaya', KAYA)]:
            if any(nokta_poligon(q, g) for q in [(pr[0], pr[1]), (pr[2], pr[1]), (pr[0], pr[3]), (pr[2], pr[3]), (s[0], s[1])]): ck.append((i, ad))
        for ad, h in HENDEK.items():
            if any(pr[0] - HENDEK_EN / 2 <= q[0] <= pr[2] + HENDEK_EN / 2 and pr[1] - HENDEK_EN / 2 <= q[1] <= pr[3] + HENDEK_EN / 2 for q in polyline_ince(h, 8)): ck.append((i, ad))
        for j, (cx, cy, w, h) in enumerate(KERVAN):
            if rect_cakis(pr, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 6): ck.append((i, f'kervan{j}'))
        if rect_cakis(pr, ODAK, 6): ck.append((i, 'odak'))
        if any(en_yakin_cizgi(q, nh) < NEHIR_EN / 2 + 6 for q in [(s[0] - 115, s[1] + 24), (s[0] + 115, s[1] + 24), (s[0], s[1] + 24), (s[0], s[1] - 29), (s[0], s[1] + 77)]): ck.append((i, 'nehir'))
    r['plaka_engel_cakisma(yuva_no, katman)'] = ck
    # (3) güvenli alan, her oran
    gu = {}
    for ad, o in ORANLAR:
        k = kamera(o); ih = []
        sx0, sx1 = k['guvenli_x']; sy0, sy1 = k['guvenli_y']
        for i, s in enumerate(spots):
            pr = pl_rect(s)
            if pr[0] < sx0 or pr[2] > sx1 or pr[1] < sy0 or pr[3] > sy1: ih.append(f'plaka{i}')
        if not (ODAK[0] >= sx0 and ODAK[2] <= sx1 and ODAK[1] >= sy0 and ODAK[3] <= sy1): ih.append('ODAK')
        # yol girişi: kolun ilk görünen noktası güvenli alanın içinde ve ilk 380 birimi ekranda mı
        gir = {}
        for kk, c in yol.items():
            gor = [i for i, p in enumerate(c) if k['gor_x'][0] <= p[0] <= k['gor_x'][1] and k['guvenli_y'][0] <= p[1] <= k['guvenli_y'][1]]
            if gor: gir[kk] = dict(ilk_gorunen=[round(c[gor[0]][0]), round(c[gor[0]][1])], gorunen_yol_uzunlugu=round(sum(math.dist(c[i], c[i + 1]) for i in gor if i + 1 < len(c))))
        gu[ad] = dict(kamera=k, ihlal=ih, giris=gir)
    r['guvenli_alan'] = gu
    return r

def arazi_cakisir(s):
    """yuva plakası: arazi katmanı ile çakışma + her oranın güvenli alanı (4:3 yan sınır, 21:9 alt sınır)"""
    pr = pl_rect(s)
    if pr[0] < 408 or pr[2] > 1896 + 0 or pr[1] < 10 or pr[3] > 947: return True
    if any(nokta_poligon(q, g) for g in (ORMAN, KAYA) for q in [(pr[0], pr[1]), (pr[2], pr[1]), (pr[0], pr[3]), (pr[2], pr[3]), (s[0], s[1])]): return True
    for h in HENDEK.values():
        if any(pr[0] - HENDEK_EN / 2 <= q[0] <= pr[2] + HENDEK_EN / 2 and pr[1] - HENDEK_EN / 2 <= q[1] <= pr[3] + HENDEK_EN / 2 for q in polyline_ince(h, 8)): return True
    if any(rect_cakis(pr, (cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2), 6) for cx, cy, w, h in KERVAN) or rect_cakis(pr, ODAK, 6): return True
    nh = polyline_ince(NEHIR)
    return any(en_yakin_cizgi(q, nh) < NEHIR_EN / 2 + 6 for q in [(s[0] - 115, s[1] + 24), (s[0] + 115, s[1] + 24), (s[0], s[1] + 24), (s[0], s[1] - 29), (s[0], s[1] + 77)])

def kroki2(yol, spots, kb, ad, ar, d1536=False):
    # d1536: ChatGPT tuvali (1536x1024; dünya->tuval x*2/3, (y+240)*2/3), açıklama yazısı küçük
    S_ = 2 / 3 if d1536 else 0.7; Wd, Hd = (1536, 1024) if d1536 else (int(2304 * S_), int((1050 + 60) * S_) + 70); im = Image.new('RGB', (Wd, Hd), (70, 74, 70)); d = ImageDraw.Draw(im)
    P = (lambda x, y: (x * S_, (y + 240) * S_)) if d1536 else (lambda x, y: (x * S_, (y + 120) * S_))
    PP = lambda pl: [P(*p) for p in pl]
    d.polygon(PP(KAYA), fill=(110, 100, 105)); d.rectangle((*P(*UFUK[:2]), *P(*UFUK[2:])), fill=(70, 80, 120))
    d.polygon(PP(ORMAN), fill=(30, 80, 45))
    for h in HENDEK.values():
        pts = PP(polyline_ince(h)); [d.ellipse((p[0] - HENDEK_EN / 2 * S_, p[1] - HENDEK_EN / 2 * S_, p[0] + HENDEK_EN / 2 * S_, p[1] + HENDEK_EN / 2 * S_), fill=(35, 25, 45)) for p in pts]
    pts = PP(polyline_ince(NEHIR)); [d.ellipse((p[0] - NEHIR_EN / 2 * S_, p[1] - NEHIR_EN / 2 * S_, p[0] + NEHIR_EN / 2 * S_, p[1] + NEHIR_EN / 2 * S_), fill=(150, 200, 235)) for p in pts]
    for cx, cy, w, h in KERVAN: d.rectangle((*P(cx - w / 2, cy - h / 2), *P(cx + w / 2, cy + h / 2)), fill=(190, 80, 40))
    d.rectangle((*P(ODAK[0], ODAK[1]), *P(ODAK[2], ODAK[3])), outline=(255, 255, 255), width=3, fill=(60, 110, 200))
    for c in yol.values():
        for x, y in c: q = P(x, y); d.ellipse((q[0] - 15 * 1, q[1] - 15, q[0] + 15, q[1] + 15), fill=(150, 110, 70))
    if ar.get('kopru_merkezi'): q = P(*ar['kopru_merkezi']); d.rectangle((q[0] - 60 * S_, q[1] - 50 * S_, q[0] + 60 * S_, q[1] + 50 * S_), outline=(120, 70, 20), width=4)
    for x, y in spots: q = P(x, y + 24); d.ellipse((q[0] - 69 * S_ / 0.6 * 0.6, q[1] - 32 * S_ / 0.6 * 0.6, q[0] + 69 * S_ / 0.6 * 0.6, q[1] + 32 * S_ / 0.6 * 0.6), fill=(165, 165, 165), outline=(20, 20, 20), width=2)
    a, b = P(kb[0], kb[1]), P(kb[2], kb[3]); d.ellipse((a[0], b[1] - (b[1] - a[1]) * 0.45, b[0], b[1]), fill=(240, 220, 40))
    k = kamera(16 / 9); g0 = P(0, k['guvenli_y'][0]); g1 = P(2304, k['guvenli_y'][1]); d.rectangle((g0[0], g0[1], g1[0], g1[1]), outline=(0, 220, 0), width=2)
    k43 = kamera(4 / 3); d.line((*P(k43['gor_x'][0], -60), *P(k43['gor_x'][0], 1000)), fill=(255, 140, 0), width=2); d.line((*P(k43['gor_x'][1], -60), *P(k43['gor_x'][1], 1000)), fill=(255, 140, 0), width=2)
    LG = [((110, 100, 105), 'kayalik tepe + yikik sur (sag 1/3)'), ((35, 25, 45), 'hendek hatlari (3)'), ((150, 200, 235), 'donmus dere'), ((120, 70, 20), 'yari yanik kopru'), ((30, 80, 45), 'cam ormani'), ((190, 80, 40), 'terk kervan'), ((60, 110, 200), 'ODAK sahne (mizrakli sanchak)'), ((70, 80, 120), 'ufuk: dag gecidi (oynanir bant disi)'), ((150, 110, 70), 'yol'), ((165, 165, 165), 'plaka/yuva'), ((240, 220, 40), 'kale avlusu'), ((0, 220, 0), 'guvenli y bandi (16:9)'), ((255, 140, 0), '4:3 gorus siniri')]
    for i, (c, t) in enumerate([] if d1536 else LG): y = 30 + i * 17; x0 = Wd - 250; d.rectangle((x0, y, x0 + 18, y + 12), fill=c); d.text((x0 + 24, y), t, fill=(255, 255, 255))
    im.save(ad)

def main2():
    yol = yollar(); ax, ay = ANKRAJ; kb = (ax - 0.115 * KALE_G, ay - 0.915 * KALE_G, ax + 0.885 * KALE_G, ay + 0.085 * KALE_G); avlu = (kb[0], ay - 0.30 * KALE_G, kb[2], kb[3])
    spots, _ = yerlestir(yol, kb); ar = arazi_denetim(yol, spots)
    print(json.dumps(ar, ensure_ascii=False, indent=1))
    if '--yaz' in sys.argv:
        json.dump(ar, open(os.path.join(OUT, 'arazi_denetim_s12d_v2.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        kroki2(yol, spots, avlu, os.path.join(OUT, 'kroki_s12d_v2_arazi.png'), ar)
        kroki2(yol, spots, avlu, os.path.join(OUT, 'kroki_1536_arazi.png'), ar, True)
        json.dump({'yuvalar': spots, 'yol_noktalari': KOLLAR}, open(os.path.join(OUT, 'duzen_s12d_v2_son.json'), 'w'))
if __name__ == '__main__': main2() if '--arazi' in sys.argv else main()
