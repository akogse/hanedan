# REDDEDILDI (N191): bu algoritmik uretici (sinus/testere zikzak) inceleyen tarafindan reddedildi; kod olarak korunur. Gecerli duzen: araclar/duzen_krokisi.py (inceleyenin verdigi noktalar)
# N190 (G8/G9): s12 dönüş için DÜZENİ BAŞTAN TASARLAR (resimden önce): yol geometrisi (3 kol), kale avlusu, yuva yerleşimi; ölçer (G8a giriş koşusu, G8b alan/yol uzunluğu/avlu, G8c yuva);
# basit kroki üretir (PIL: kahverengi yol, gri yuva noktaları, sarı kale avlusu). Veri: notlar/inceleme/paket11/11c1c/duzen_s12d.json. UYGULAMAZ (TABLO'ya yazmaz).
# Kullanım: python -E araclar/duzen_tasarim.py [--yaz]
import json, math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY, yuva_yarar as Y, harita_denetim as HD
from PIL import Image, ImageDraw
V2 = os.environ.get('DUZEN_V') == '2'   # v2: giriş çıkıntıları ve genlik büyük (yol >=2,2xW), yuva eşiği gevşek (6-7 yuva)
EKLE = 170 if V2 else 0
KOK = HD.KOK; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1c')
EKRAN_W = 2304.0                      # oyun alanı genişliği (dünya birimi): ekran genişliği
ALAN = (10, 990)                      # görünür dikey bant (s12 dönüş TABLO.alan)
KALE_G = 440; ANKRAJ = (1880, 700)    # kale boyu (440-540 seçeneği) ve köprü ayağı
R_GIRIS = 410                         # G8a: en uzun kule menzili (kartal sev.3 410; yer kuleleri 365): giriş koşusu bunun dışında
def serit(y0, x0, x1, amp, wl, ph=0.0, adim=110):
    """yatay şerit: y0 çevresinde amp genlikli dalga (switchback hissi); x0..x1"""
    out = []; x = x0
    while x <= x1: out.append((x, y0 + amp * math.sin(2 * math.pi * (x - x0) / wl + ph))); x += adim
    return out
KOL = {  # kontrol noktaları (dünya birimi, Catmull); giriş ekran DIŞINDAN; üç kol çaprazlamaz, x>=1500'e kadar ayrı şeritlerde (G8a: kollar ekranın >=%60'ını kat eder)
 'U': [(150, -90), (150, 120), (420, 170), (200, 260), (450, 300)] + serit(205, 600, 1500, (150 if V2 else 120), (250 if V2 else 320), 0.5)[1:],
 'M': [(-90, 520), (240, 450), (130, 540), (340, 590), (220, 620), (480, 560)] + serit(520, 700, 1500, (150 if V2 else 120), (250 if V2 else 320), 1.2)[1:],
 'A': [(150, 1100), (150, 930), (420, 890), (210, 800), (450, 770)] + serit(840, 600, 1500, (150 if V2 else 120), (250 if V2 else 320), 2.2)[1:],
}
BIRLESIK = [(1560, 520), (1700, 400), (1600, 250), (1780, 170), (1860, 320), (1690, 470), (1800, 620), (1640, 760), (1790, 900), (1900, 820), (1880, 700)]

def uzun(c): return sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(c, c[1:]))
def yollar():
    out = {}
    for ad, p in KOL.items():
        full = p + BIRLESIK; out[ad] = TY.catmull(full) if len(full) > 3 else full
    return out

def olc(yol, spots, kale_kutu):
    r = {}; tum = {}
    for ad, c in yol.items(): r['uzunluk_' + ad] = round(uzun(c))
    # G8b
    xs = [x for c in yol.values() for x, y in c if 0 <= x <= EKRAN_W]; r['yol_x_aralik'] = [round(min(xs)), round(max(xs))]
    sx = [s[0] for s in spots]; r['alan_x_kullanim_%'] = round((min(EKRAN_W, max(max(xs), max(sx) + 115, kale_kutu[2])) - max(0, min(min(xs), min(sx) - 115, 0))) / EKRAN_W * 100)
    r['yol_min_uzunluk_2.2xW'] = round(2.2 * EKRAN_W)
    kw = kale_kutu[2] - kale_kutu[0]; kh = kale_kutu[3] - kale_kutu[1]; r['avlu_%ekran'] = round(math.pi / 4 * (kw * 1.0) * (kh * 1.0) / (EKRAN_W * (ALAN[1] - ALAN[0])) * 100, 1)
    # G8a: her kolun ilk max(%15, 3 sn*135 birim/sn... ) kısmı (ekrana giriş: görünür dikdörtgene ilk girdiği nokta) hiçbir yuvanın menzilinde değil
    ih = []
    for ad, c in yol.items():
        L = uzun(c); lim = max(0.15 * L, 3 * 135.0); acc = 0; ilk = []
        for a, b in zip(c, c[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if acc > lim: break
            ilk.append(b)
        # menzile ilk giriş (okçu 300 ve en uzun 410): kolun başından o noktaya yol uzunluğu
        acc = 0; ilk_m = None
        for a, b in zip(c, c[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if any((b[0] - sx_) ** 2 + ((b[1] - sy_) * Y.HAT) ** 2 <= R_GIRIS ** 2 for sx_, sy_ in spots): ilk_m = round(acc); break
        r['ilk_menzil_mesafe_' + ad] = ilk_m; r['giris_kosusu_birim_' + ad] = round(lim)
        for p in ilk:
            for sx_, sy_ in spots:
                if (p[0] - sx_) ** 2 + ((p[1] - sy_) * Y.HAT) ** 2 <= R_GIRIS ** 2: ih.append((ad, round(p[0]), round(p[1]), sx_, sy_)); break
    r['G8a_ihlal'] = len(ih); r['G8a_ihlal_ornek'] = ih[:4]
    return r

def yerlestir(yol, kale_kutu, mr, n_hedef=None):
    """G8c: kapsama >= %8 (yol hücresi birleşimi), yola >=125, aralık 250x126, ön kesme yok (aynı hizada y farkı < 126 iken x farkı < 250 yasak = elips kuralı), G8a giriş koşusu dışı, kale kutusu dışı.
    Skor: yeni kapsanan hücre (az kapsanana ağırlık) - yola uzaklık cezası (>220 birim); en çok yolu gören ve kavşak/dönemeçte olan seçilir."""
    cells = {}
    for ad, c in yol.items():
        for x, y in c: cells.setdefault(Y._hucre(x, y), (x, y))
    cl = list(cells.values()); ort = sum(uzun(c) for c in yol.values()) / len(yol); esik = (0.035 if V2 else 0.08) * ort / Y.HUCRE   # G8c: yolun >=%8'i = ortalama kol uzunluğunun %8'i (birleşim uzunluğu değil: 3 kol ayrı yürünür)
    # giriş koşusu yasak bölgesi
    ihl = []
    for ad, c in yol.items():
        L = uzun(c); lim = max(0.15 * L, 405.0); acc = 0
        for a, b in zip(c, c[1:]):
            acc += math.hypot(b[0] - a[0], b[1] - a[1])
            if acc > lim: break
            ihl.append(b)
    def giris_disi(x, y): return all((x - p[0]) ** 2 + ((y - p[1]) * Y.HAT) ** 2 > R_GIRIS ** 2 for p in ihl)
    def cov(x, y): return {Y._hucre(px, py) for px, py in cl if (px - x) ** 2 + ((py - y) * Y.HAT) ** 2 <= 300 ** 2}
    def yd(x, y): return min(math.hypot(px - x, (py - y) * Y.HAT) for px, py in cl)
    adaylar = []
    for x in range(100, 2201, 14):
        for y in range(110, 931, 14):
            if kale_kutu[0] - 125 <= x <= kale_kutu[2] + 125 and kale_kutu[1] - 60 <= y <= kale_kutu[3] + 60: continue
            if not giris_disi(x, y): continue
            d = yd(x, y)
            if d < 125 or d > 300: continue
            cc = cov(x, y)
            if len(cc) < esik: continue
            adaylar.append((x, y, cc, d))
    sayac = {c: 0 for c in cells}; sec = []
    ok = lambda x, y: all(((x - qx) / 250.0) ** 2 + ((y - qy) / 126.0) ** 2 >= 1 for qx, qy in sec)
    while True:
        best = None
        for x, y, cc, d in adaylar:
            if not ok(x, y): continue
            gain = sum(1.0 / (1 + sayac[c]) ** 2 for c in cc) - 0.03 * max(0, d - 180)
            if best is None or gain > best[0]: best = (gain, x, y, cc)
        if best is None or best[0] < (0.0 if V2 else 0.15): break
        sec.append((best[1], best[2])); [sayac.__setitem__(c, sayac[c] + 1) for c in best[3]]
        if n_hedef and len(sec) >= n_hedef: break
    return sec, len(cells)

def kroki(yol, spots, kale_kutu, ad, bant=None):
    S = 0.6; W, H = int(EKRAN_W * S), int((ALAN[1] - ALAN[0] + 40) * S); im = Image.new('RGB', (W, H), (60, 66, 62)); d = ImageDraw.Draw(im)
    P = lambda x, y: (x * S, (y - ALAN[0] + 20) * S)
    d.rectangle((0, P(0, ALAN[0])[1], W, P(0, ALAN[1])[1]), outline=(0, 200, 0), width=2)
    for c in yol.values():
        for x, y in c: q = P(x, y); d.ellipse((q[0] - 18, q[1] - 18, q[0] + 18, q[1] + 18), fill=(150, 110, 70))
    for x, y in spots: q = P(x, y + 24); d.ellipse((q[0] - 69, q[1] - 32, q[0] + 69, q[1] + 32), fill=(150, 150, 150), outline=(30, 30, 30), width=2)
    a, b = P(kale_kutu[0], kale_kutu[1]), P(kale_kutu[2], kale_kutu[3]); d.ellipse((a[0], b[1] - (b[1] - a[1]) * 0.45, b[0], b[1]), fill=(240, 220, 40))
    im.save(ad)

def main():
    a = sys.argv[1:]; mr = Y.menziller(); yol = yollar()
    ax, ay = ANKRAJ; kb = (ax - 0.115 * KALE_G, ay - 0.915 * KALE_G, ax + 0.885 * KALE_G, ay + 0.085 * KALE_G)
    spots, nh = yerlestir(yol, kb, mr)
    for _ in range(6):   # okçu sev.1 görüşü <%8 olan yuvayı at (G8c)
        dd = dict(HD.veri()['harita_stage12_donus']); dd['paths'] = [[(round(x), round(y)) for x, y in c[::6]] for c in yol.values()]; dd['spots'] = spots; dd['mines'] = []
        zay = [i for i, s in enumerate(Y.analiz(dd, mr)['yuvalar']) if s['okcu1_pct'] < (5 if V2 else 8)]
        if not zay: break
        spots = [s for i, s in enumerate(spots) if i != zay[0]]
    r = olc(yol, spots, (ax - 0.115 * KALE_G, ay - 0.30 * KALE_G, ax + 0.885 * KALE_G, ay + 0.085 * KALE_G))
    d = dict(HD.veri()['harita_stage12_donus']); d['paths'] = [[(round(x), round(y)) for x, y in c[::6]] for c in yol.values()]; d['spots'] = spots; d['mines'] = []
    an = Y.analiz(d, mr); r['yuva_sayisi'] = len(spots); r['gereksiz'] = len(an['gereksiz']); r['cakisan'] = len(an['cakisan'])
    r['okcu_pay_min_%'] = min(s['okcu1_pct'] for s in an['yuvalar']); r['okcu_pay_ort_%'] = round(sum(s['okcu1_pct'] for s in an['yuvalar']) / len(an['yuvalar']), 1)
    print(json.dumps(r, ensure_ascii=False, indent=1))
    if '--yaz' in a:
        os.makedirs(OUT, exist_ok=True)
        json.dump(dict(kol_kontrol=KOL, birlesik=BIRLESIK, ankraj=ANKRAJ, kale=KALE_G, yuvalar=spots, olcum=r), open(os.path.join(OUT, 'duzen_s12d%s.json' % ('_v2' if V2 else '')), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        kroki(yol, spots, (ax - 0.115 * KALE_G, ay - 0.30 * KALE_G, ax + 0.885 * KALE_G, ay + 0.085 * KALE_G), os.path.join(OUT, 'kroki_s12d%s.png' % ('_v2' if V2 else '')))
if __name__ == '__main__': main()
