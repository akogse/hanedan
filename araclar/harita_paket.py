# N201: harita yenileme TEK KOMUT paketi (kroki + arazi + yol + yuva + kale kılavuzu + EN istem). Görsel ÇİZMEZ (yalnız kılavuz); ChatGPT resmi çizer.
# Kullanım:  python -X utf8 -E araclar/harita_paket.py s1_tam [s1_donus ...] [--olc] [--zorla]
#            python -X utf8 -E araclar/harita_paket.py --video s1_tam      (resim onaylandıktan sonra: video istemi + maske)
# Girdi: araclar/harita_tasarim/s<N>.json (insan-tasarımı noktalar: yol, ankraj, arazi katmanları, odak, hikâye; tam ve dönüş AYNI yer = ortak arazi/yol/yuva, farklı an).
# Çıktı: notlar/inceleme/paket11/<harita>/  kroki_1536_arazi.png (ChatGPT kılavuzu, yazısız, kale yarı saydam gerçek ölçekte), kroki_aciklamali.png, kale_referans.png,
#        stil_plaka_yol_s8t.jpg, atmosfer_1536.jpg (şimdiki sahne), istem.md (EN + TR özet), OKU.md, duzen.json, olcum.json, yol_/yuva_ (bot32 biçimi).
# G8 ölçümü = araclar/harita_g8.olc (tek harita) + yapılabilirlik 8 madde; İHLALLİ kroki pakete GİRMEZ (çıkış 2, --zorla ile yine de yaz).
# Ölçek (N208 yan bant çözümü): tuval 1536x1024 = 21:9 görüş (dünya x -288..2592 = 2880 birim, 0,5333 px/birim; y -432..1488); ORTA BANT dünya x 0..2304 (16:9 oyun alanı, tuvalde px 153,6..1382,4 = %80): yol/plaka/kale YALNIZ bantta, yan şeritlerde (taralı) manzara devam eder; W=1920; plaka 230x106 (spot y = plaka merkezi y-24); kale kutusu = ankraj + (-0.115G,-0.915G).. (+0.885G,+0.085G).
import json, math, os, re, shutil, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY, yuva_yarar as Y, harita_denetim as HD, harita_g8 as G8, duzen_krokisi as DK
from PIL import Image, ImageDraw
KOK = HD.KOK; TASARIM = os.path.join(KOK, 'araclar', 'harita_tasarim'); CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'paket11')
W = 1920.0; CW, CH = 1536, 1024; GORUS_X = (-288.0, 2592.0); OY0 = 432.0; BANT = (0.0, 2304.0); KT = CW / (GORUS_X[1] - GORUS_X[0]); KT0 = KT; WY1 = 1488.0
# N265: E PAYI (3:2 tuval, orta alan onayli kroki olcusunde, yan %10,8 ve ust/alt %10,8 bos pay; dunya birimi AYNI): HARITA_E=1 ya da --e. Cerceve: x -685,7..2989,7 (gx=397), y -697..1753.
E_PAYI = os.environ.get('HARITA_E') == '1' or '--e' in sys.argv
if E_PAYI:
    _ES = 1536 / 1960.0; _GW = (GORUS_X[1] - GORUS_X[0]) / _ES; _GX = (_GW - (GORUS_X[1] - GORUS_X[0])) / 2; _GY = (_GW * 1024 / 1536 - 1920.0) / 2
    GORUS_X = (GORUS_X[0] - _GX, GORUS_X[1] + _GX); OY0 = 432.0 + _GY; WY1 = 1488.0 + _GY; KT = CW / (GORUS_X[1] - GORUS_X[0])
YOL_EN = 60.0; G9B = 'No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only.'; G9C = 'Each road enters from the very edge of the picture (it must touch the image border); it does not start in the middle of a field.'; DETAY = 'Match the LEVEL OF DETAIL and storytelling density of the detail reference (small readable story objects across the ground, varied ground materials), NOT its content, season or colours.'; GIRIS_SN_HIZLI = 3.8; HIZLI = 135.0
SAFE_X = (408, 1896); SAFE_Y = (10, 947)
PL_W, PL_H = 230.0, 106.0
def P(x, y): return ((x - GORUS_X[0]) * KT, (y + OY0) * KT)
def GEN(q):
    """dünya sınırındaki köşeleri yan şeritlere/tuval dışına uzat (orman, nehir vb. manzara şeritte devam eder)"""
    x, y = q
    return (-700 if x <= 0 else 3000 if x >= 2304 else x, -900 if y <= -240 else 1900 if y >= 1296 else y)
TUVAL = dict(genislik=CW, yukseklik=CH, oran='3:2', gorus='21:9 (dunya x -288..2592, 2880 birim)', olcek_px_birim=round(KT, 4), dunya_x_sol_px=GORUS_X[0], dunya_y_ust=-OY0,
             orta_bant_dunya_x=list(BANT), orta_bant_px=[round(P(BANT[0], 0)[0], 1), round(P(BANT[1], 0)[0], 1)], orta_bant_oran=round((BANT[1] - BANT[0]) / (GORUS_X[1] - GORUS_X[0]), 3),
             donusum='resim_x = (dunya_x + 288) * 0.5333 ; resim_y = (dunya_y + 432) * 0.5333 ; dunya_x = resim_x / 0.5333 - 288 ; dunya_y = resim_y / 0.5333 - 432')
def bolum_adi(h, tur): return f'harita_stage{h}_{tur}'
EN_AD = {}   # yer adı (EN) oyun.js'den
def yer_adlari(h, tur):
    s = HD.oyun_metni(); k = ('donus.' if tur == 'donus' else 'stage.') + str(h)
    m = re.findall(r'"' + re.escape(k) + r'": "([^"]+)"', s)
    return (m[0], m[1] if len(m) > 1 else m[0])

# ---- geometri
def nokta_poly(p, poly): return DK.nokta_poligon(p, poly)
def poly_kenar_mesafe(p, poly): return 0.0 if nokta_poly(p, poly) else min(DK.en_yakin_cizgi(p, DK.polyline_ince(poly + [poly[0]], 8)) for _ in [0])
def katman_mesafe(p, k):
    """noktanın katman KENARINA uzaklığı (içeride 0)"""
    t = k['tip']
    if t == 'poly': return poly_kenar_mesafe(p, [tuple(q) for q in k['nokta']])
    if t == 'cizgi': return max(0.0, DK.en_yakin_cizgi(p, DK.polyline_ince([tuple(q) for q in k['nokta']], 8)) - k.get('en', 60) / 2)
    if t == 'rect':
        x0, y0, x1, y1 = k['nokta']; return math.hypot(max(x0 - p[0], 0, p[0] - x1), max(y0 - p[1], 0, p[1] - y1))
    if t == 'elips':
        cx, cy, rx, ry = k['nokta']; d = math.hypot((p[0] - cx) / rx, (p[1] - cy) / ry); return max(0.0, (d - 1) * min(rx, ry))
def plaka_cakisir(s, k, pay=6):
    pr = DK.pl_rect(s); t = k['tip']
    pts = [(pr[0], pr[1]), (pr[2], pr[1]), (pr[0], pr[3]), (pr[2], pr[3]), (s[0], s[1]), (s[0], s[1] + 24)]
    if t == 'poly': return any(nokta_poly(q, [tuple(r) for r in k['nokta']]) for q in pts)
    if t == 'rect': x0, y0, x1, y1 = k['nokta']; return DK.rect_cakis(pr, (x0, y0, x1, y1), pay)
    if t == 'elips': return any(katman_mesafe(q, k) < pay for q in pts + [(pr[0], s[1] + 24), (pr[2], s[1] + 24)])
    if t == 'cizgi':   # ince seritin plakanin ICINDEN gecmesi de cakisma (yalniz kose noktalari yetmez)
        m = k.get('en', 60) / 2 + pay
        return any(pr[0] - m <= q[0] <= pr[2] + m and pr[1] - m <= q[1] <= pr[3] + m for q in DK.polyline_ince([tuple(q) for q in k['nokta']], 8))

def spec_yukle(h, tur):
    _f = os.path.join(TASARIM, f's{h}d.json')   # N290: donus icin ayri spec (s<N>d.json) varsa o okunur; tam spec'i (s<N>.json) bozulmaz
    S = json.load(open(_f if tur == 'donus' and os.path.exists(_f) else os.path.join(TASARIM, f's{h}.json'), encoding='utf-8')); V = S[tur]
    kat = [k for k in S['arazi'] if k.get('yalniz', tur) == tur] + [k for k in V.get('arazi_ek', [])]
    return S, V, kat

def yollar(S, V=None):
    """tam: S['kollar']. Dönüş (G8e): V['kollar'] tüm kolları değiştirir; V['kollar_ek'] = {ad: {'bas': [noktalar], 'katil': ana kol dizini}} yeni kol: bas + ana kolun katil'dan sonrası."""
    ku = [tuple(p) for p in S.get('kuyruk', [])]
    ham = {k: [tuple(q) for q in v] for k, v in (V.get('kollar') if V and V.get('kollar') else S['kollar']).items()}
    if V:
        for ad, e in V.get('kollar_ek', {}).items():
            ana = ham[e.get('ana', 'ana')]; ham[ad] = [tuple(q) for q in e['bas']] + ana[e['katil']:]
    out = {k: [tuple(p) for p in TY.catmull(v + ku)] for k, v in ham.items()}
    return avlu_kes(S, out) if S.get('avlu_yasak') else out   # N270(7) G10b: yol ucu avlu kapisinda biter (flag'li pilot)

def uzat(yol):
    """N214 (G9c): her giris kolu tuval kenarina (dunya x=-288, y=-432 ya da y=1488) dek DOGRU uzatilir (kenar yolu); ucu zaten kenardaysa dokunulmaz"""
    out = {}
    for k, c in yol.items():
        p0 = c[0]; q = next((p for p in c if math.dist(p, p0) >= 40), c[min(1, len(c) - 1)]); dx, dy = p0[0] - q[0], p0[1] - q[1]; L = math.hypot(dx, dy)
        if L < 1e-6 or p0[1] >= WY1 or p0[1] <= -OY0 or p0[0] <= GORUS_X[0]: out[k] = c; continue   # zaten tuval kenarinda/disinda: dokunma (N243: yatay-sapmali dikey giris sonsuz uzamasin)
        dx, dy = dx / L, dy / L; ts = []
        if dx < -1e-9: ts.append((GORUS_X[0] - p0[0]) / dx)
        if dy < -1e-9: ts.append((-OY0 - p0[1]) / dy)
        if dy > 1e-9: ts.append((WY1 - p0[1]) / dy)
        t = min([x for x in ts if x > 0], default=0)
        if t <= 0: out[k] = c; continue
        n = max(1, int(math.ceil(t / 6))); ek = [(p0[0] + dx * t * (n - j) / n, p0[1] + dy * t * (n - j) / n) for j in range(n)]
        out[k] = ek + list(c)
    return out
def giris_kenar_px(yol):
    """her kolun ilk noktasinin kroki tuval kenarina uzakligi (px; kenar disiysa 0)"""
    r = {}
    for k, c in yol.items():
        a = P(*c[0]); r[k] = round(max(0.0, min(a[0], CW - a[0], a[1], CH - a[1])), 1)
    return r

def g8e_olc(S, V, yol):
    """G8e: dönüş = aynı arazi, FARKLI tehdit: tam yolundan en az bir yeni kol ya da tam yolunun dışında kalan yol >= %25."""
    tam = uzat(yollar(S)); tp = [p for c in tam.values() for p in c[::2]]
    yeni = [k for k in yol if k not in tam]; oran = {}
    for k, c in yol.items():
        dis = sum(math.dist(a, b) for a, b in zip(c, c[1:]) if min(math.dist(a, q) for q in tp) > 90)
        oran[k] = round(dis / max(1, DK.uzun(c)), 2)
    return dict(yeni_kol=yeni, tam_disi_oran=oran, uygun=bool(yeni) or max(oran.values()) >= 0.25)

def KG(S):
    """N274 G10c: etkin kale boyu = kale_g * kale_buyutme (spec; kesin deger oyun-testi h02 olcumunden)"""
    return S.get('kale_g', 440) * S.get('kale_buyutme', 1.0)

def kale_kutu(S):
    ax, ay = S['ankraj']; G = KG(S)
    kb = (ax - 0.115 * G, ay - 0.915 * G, ax + 0.885 * G, ay + 0.085 * G); avlu = (kb[0], ay - 0.30 * G, kb[2], kb[3])
    return kb, avlu

# N270(7) G10b: AVLU POLIGONU. Kale sprite'i boyali SURLU AVLUNUN ICINDE, on duvarin onunde durur; yol boyali KAPIDA biter.
# Avlu ic genisligi = kale_g / AVLU_DOLULUK (kale ayak izi ic genisligin %60-75'i -> %67,5); kapi agzi = avlunun yola bakan kenarinda, yol uclarinin ortalamasina en yakin nokta.
AVLU_DOLULUK, AVLU_KAPI_W, AVLU_KAPI_TOL_PX = 0.80, 90.0, 20.0   # N272: kale avluyu doldurur (%80-90)
AVLU_DARALMA = 120.0   # yol son 120 birimde kapi bandina (AVLU_KAPI_W) lineer daralir (yalniz kroki cizimi)
AVLU_ARKA, AVLU_ON = -0.03, 0.18   # arka sur = kutu ustu + ARKA*G ; on sur = kutu tabani + ON*G
def avlu_poligon(S, yol):
    kb, _ = kale_kutu(S); G = KG(S); ax, ay = S['ankraj']
    cx = (kb[0] + kb[2]) / 2; iw = G / AVLU_DOLULUK; x0, x1 = cx - iw / 2, cx + iw / 2
    y0 = kb[1] + S.get('avlu_arka', AVLU_ARKA) * G; y1 = kb[3] + AVLU_ON * G   # N271 sahne okumasi: arka sur sprite kulelerinin USTUNDE (kule duvara girmesin), on sur tabanin onunde; kapi kose yakininda kalmasin
    poly = [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]
    ic = lambda e: x0 - 2 <= e[0] <= x1 + 2 and y0 - 2 <= e[1] <= y1 + 2 and min(abs(e[0] - x0), abs(e[0] - x1), abs(e[1] - y0), abs(e[1] - y1)) < 2
    if yol and all(ic(c[-1]) for c in yol.values()):   # yol zaten kapiya cekilmis
        kapi = (sum(c[-1][0] for c in yol.values()) / len(yol), sum(c[-1][1] for c in yol.values()) / len(yol))
        kenar = {'sol': abs(kapi[0] - x0), 'sag': abs(kapi[0] - x1), 'ust': abs(kapi[1] - y0), 'alt': abs(kapi[1] - y1)}
        return dict(poly=poly, kapi=kapi, yon=min(kenar, key=kenar.get), ic_genislik=round(iw), ayak_orani=round(G / iw, 3), kutu=(x0, y0, x1, y1))
    # kapi: yolun SON YAKLASMA dogrusu (uctan geriye) ile avlu dikdortgeninin kesistigi nokta (tum kollarin ortalamasi)
    kes = []
    for c in (yol.values() if yol else []):
        son = c[-1]; ara = next((q for q in reversed(c) if math.dist(q, son) >= 110), c[0]); dx, dy = ara[0] - son[0], ara[1] - son[1]; L = math.hypot(dx, dy)
        if L < 1e-6: continue
        dx, dy = dx / L, dy / L; ts = []
        for t in ([(x0 - son[0]) / dx, (x1 - son[0]) / dx] if abs(dx) > 1e-9 else []) + ([(y0 - son[1]) / dy, (y1 - son[1]) / dy] if abs(dy) > 1e-9 else []):
            q = (son[0] + dx * t, son[1] + dy * t)
            if t > 0 and x0 - 1 <= q[0] <= x1 + 1 and y0 - 1 <= q[1] <= y1 + 1: ts.append(t)
        if ts: t = min(ts); kes.append((son[0] + dx * t, son[1] + dy * t))   # ucun icinden cikis noktasi
    if kes: kapi = (sum(q[0] for q in kes) / len(kes), sum(q[1] for q in kes) / len(kes))
    else: kapi = (ax, y1)
    kapi = (min(max(kapi[0], x0), x1), min(max(kapi[1], y0), y1))
    km = 0.6 * AVLU_KAPI_W   # kapi bandi koseye tasmasin (N271): duvar boyunca kosadan en az 0,6 kapi genisligi
    if min(abs(kapi[0] - x0), abs(kapi[0] - x1)) < 1e-6 + 2: kapi = (kapi[0], min(max(kapi[1], y0 + km), y1 - km))
    else: kapi = (min(max(kapi[0], x0 + km), x1 - km), kapi[1])
    kenar = {'sol': abs(kapi[0] - x0), 'sag': abs(kapi[0] - x1), 'ust': abs(kapi[1] - y0), 'alt': abs(kapi[1] - y1)}; yon = min(kenar, key=kenar.get)
    return dict(poly=poly, kapi=kapi, yon=yon, ic_genislik=round(iw), ayak_orani=round(G / iw, 3), kutu=(x0, y0, x1, y1))
def avlu_kes(S, yol):
    """yollar(): her yol avlu dikdortgenine ilk girdigi yerde kesilir, uc = kapi agzi (tum kollar ayni kapiya biter)"""
    av = avlu_poligon(S, yol); x0, y0, x1, y1 = av['kutu']; kx, ky = av['kapi']; out = {}
    for k, c in yol.items():
        i = next((j for j, q in enumerate(c) if x0 < q[0] < x1 and y0 < q[1] < y1), None)
        out[k] = c if i is None else c[:i] + [(kx, ky)]
    return out
AVLU_DUVAR_YARI = 20.0   # duvar bandi yari kalinligi (birim); yuva plaka dikdortgeni avlu+bu pay ile kesismemeli
def avlu_yasak_mi(S, yol, x, y):
    """plaka (merkez x, y+24; 230x106) avlu dikdortgeni(+duvar payi) ile kesisiyor mu"""
    x0, y0, x1, y1 = avlu_poligon(S, yol)['kutu']; m = AVLU_DUVAR_YARI
    return not (x + 115 < x0 - m or x - 115 > x1 + m or y + 24 + 53 < y0 - m or y + 24 - 53 > y1 + m)
def avlu_olc(S, yol, e=None):
    """G10b assert: avlu poligonu tuval (E acikken E cercevesi) icinde; HER yolun ucu kapi agzina <= 20 px (= 20/KT0 birim)."""
    e = E_PAYI if e is None else e
    av = avlu_poligon(S, yol); x0, y0, x1, y1 = av['kutu']; kx, ky = av['kapi']
    fr = (GORUS_X[0], -OY0, GORUS_X[1], WY1) if e else (-288, -432, 2592, 1488)
    ih = []
    if x0 < fr[0] or y0 < fr[1] or x1 > fr[2] or y1 > fr[3]: ih.append(f'G10b avlu tuval/E disinda {tuple(round(v) for v in av["kutu"])} cerceve {fr}')
    tol = AVLU_KAPI_TOL_PX / KT0; uzak = {}
    for k, c in yol.items():
        dd = math.dist(c[-1], (kx, ky)); uzak[k] = dict(uc=(round(c[-1][0]), round(c[-1][1])), mesafe_px=round(dd * KT0, 1))
        if dd > tol: ih.append(f'G10b yol {k} ucu kapi agzindan {round(dd * KT0)} px (>20)')
    return dict(avlu=av, yollar=uzak, ihlal=ih, uygun=not ih)

_KALE_DT = {}
def kale_mesafe_fn(S, V):
    """N246 (5b): kale sprite'inin OPAK piksellerine uzaklik (px) haritasi; plaka dikdortgeni icin en kucuk uzaklik. spec kale_kutu_gevsek_px ile kullanilir."""
    import numpy as np
    from scipy import ndimage
    kb, _ = kale_kutu(S); G = KG(S); anahtar = (KG(S), V.get('kale_hava'), tuple(S['ankraj']))
    if anahtar not in _KALE_DT:
        spr, _n = kale_sprite(V, G); sz = round(G * KT0); a = np.array(spr.resize((sz, sz), Image.LANCZOS).getchannel('A')) > 40
        ox, oy = P(kb[0], kb[1]); m = np.zeros((CH, CW), bool); x0, y0 = round(ox), round(oy)
        ys, xs = max(0, y0), max(0, x0); ye, xe = min(CH, y0 + sz), min(CW, x0 + sz); m[ys:ye, xs:xe] = a[ys - y0:ye - y0, xs - x0:xe - x0]
        _KALE_DT[anahtar] = ndimage.distance_transform_edt(~m)
    dt = _KALE_DT[anahtar]
    def f(pr):
        x0, y0 = P(pr[0], pr[1]); x1, y1 = P(pr[2], pr[3]); xs = np.clip(np.linspace(x0, x1, 12).round().astype(int), 0, CW - 1); ys = np.clip(np.linspace(y0, y1, 8).round().astype(int), 0, CH - 1)
        return float(min(dt[ys[0], xs].min(), dt[ys[-1], xs].min(), dt[ys, xs[0]].min(), dt[ys, xs[-1]].min()))
    return f

def yerlestir(S, V, kat, yol, kb, tohum=7):
    mr = Y.menziller(); R = max(v[0] for v in mr.values()); R1 = mr['archer'][0]
    cells = {}
    for c in yol.values():
        for x, y in c: cells.setdefault(Y._hucre(x, y), (x, y))
    cl = list(cells.values()); toplam = len(cl)
    gir = []
    for c in yol.values():
        L = DK.uzun(c); need = max(0.15 * L, GIRIS_SN_HIZLI * HIZLI); acc = 0
        for a, b in zip(c, c[1:]):
            acc += math.dist(a, b)
            if acc > need: break
            gir.append(b)
    odak = V.get('odak'); engel = [k for k in kat if k.get('engel', 'kacin') != 'yok']
    gevsek_px = S.get('kale_kutu_gevsek_px', 0); gevsek_f = kale_mesafe_fn(S, V) if gevsek_px else None
    cand = []; AVLU_YOL = yol
    mx, my = S.get('plaka_marj_x', 0), S.get('plaka_marj', 0)   # N209(a): güvenli alandan marj (birim; 60 px = 112 birim)
    sx_ = tuple(S.get('safe_x', SAFE_X))   # N283: spec'e ozel yuva bandi (B+ 'yatay' kontrolu asil siniri koyar; orta alan dis seridi 8% bos)
    for x in range(sx_[0] + 115 + mx, sx_[1] - 114 - mx, 12):
        for y in range(SAFE_Y[0] + 29 + my, SAFE_Y[1] - 77 - my, 12):
            s = (x, y)
            if S.get('yuva_y_min') is not None and y < S['yuva_y_min']: continue   # N267: B+ kafa/HUD (ust satir cok yukarida olmasin)
            if S.get('avlu_yasak') and avlu_yasak_mi(S, AVLU_YOL, x, y): continue   # N270(7) G10b
            if S.get('yuva_y_max') is not None and y > S['yuva_y_max']: continue   # N255: bant-guvenli (plaka y siniri)
            if kb[0] - 125 <= x <= kb[2] + 125 and kb[1] - 60 <= y <= kb[3] + 60:
                if not gevsek_px or gevsek_f(DK.pl_rect(s)) < gevsek_px: continue   # N246 (5b): kale kutusu icine ancak sprite'tan >= gevsek_px uzakta
            if any((x - p[0]) ** 2 + ((y - p[1]) * Y.HAT) ** 2 <= (R + 5) ** 2 for p in gir): continue
            d = min(math.hypot(px - x, (py - y) * Y.HAT) for px, py in cl)
            if d < 125 or d > 300: continue
            cv = {Y._hucre(px, py) for px, py in cl if (px - x) ** 2 + ((py - y) * Y.HAT) ** 2 <= R1 ** 2}
            if len(cv) / toplam < S.get("yuva_cv_min", 0.095): continue
            if any(plaka_cakisir(s, k) for k in engel): continue
            if odak and DK.rect_cakis(DK.pl_rect(s), tuple(odak), 6): continue
            if odak and S.get('bant_zorunlu') and DK.rect_cakis((x - KULE_KUTU[0] / 2, y - KULE_KUTU[1] + 30, x + KULE_KUTU[0] / 2, y + 30), tuple(odak), 0): continue   # N209(b)
            if any(math.hypot(x - q[0], y + 24 - q[1]) < q[2] for q in V.get('yasak_daire', [])): continue   # katilim/bukum noktasindan uzak tut (plaka merkezi)
            cand.append((x, y, cv))
    global SON_ADAY; SON_ADAY = (cand, cells, toplam)
    N = S.get('yuva_n', 12); import random
    def dene(rng, k):
        sec = []; tut = {}
        while len(sec) < N:
            adaylar = []
            for x, y, cv in cand:
                if any(yakin_mi(x, y, qx, qy) for qx, qy in sec): continue
                adaylar.append((sum(1.0 / (1 + tut.get(c, 0)) for c in cv), x, y, cv))
            if not adaylar: break
            adaylar.sort(key=lambda a: -a[0]); best = adaylar[0] if k == 1 else rng.choice(adaylar[:k])
            if best[0] < 0.004 * toplam: break
            sec.append((best[1], best[2]))
            for c in best[3]: tut[c] = tut.get(c, 0) + 1
        return sec
    sec = dene(None, 1)
    if len(sec) < N and S.get('yuva_deneme'):   # N-yuva paketlemesi: tohumlu rastgele açgözlü yeniden denemeler (aynı girdi = aynı sonuç)
        rng = random.Random(tohum)
        for _ in range(S['yuva_deneme']):
            a = dene(rng, S.get('yuva_k', 6))
            if len(a) > len(sec): sec = a
            if len(sec) >= N: break
    return sec, len(cand)

def dd_yap(S, V, yol, spots):
    G = KG(S); kx = None
    if S.get('alan_kale_say'): kb, _ = kale_kutu(S); kx = (kb[0], kb[2])   # N211: alan olcusu kale kutusu x-kapsamini da sayar
    esik = {}
    if S.get('g8b_alan_esik') is not None: esik['alan'] = S['g8b_alan_esik']
    if S.get('kavis_esik') is not None: esik['kavis'] = S['kavis_esik']
    if esik: assert S.get('g8b_esik_gerekce'), 'g8b_alan_esik/kavis_esik icin spec g8b_esik_gerekce (gerekce metni) zorunlu'
    if esik:   # N246 (2): ANAYASA G8 istisnasi (notlar/inceleme/anayasa_G8_istisna_onerisi.md): yalniz ONAYLI RESIMDEN izlenen yol icin, kavis >= 65 ve alan >= %80
        assert S.get('resimden_yol') or S.get('esik_onay'), 'N246 G8 istisnasi: esik gevsetmesi icin spec resimden_yol:true (yol onayli resimden izlendi) ya da onceki inceleyen karari (esik_onay: N242) zorunlu'
        assert esik.get('kavis', 120) >= 65 and esik.get('alan', 85) >= 80, f'N246 G8 istisnasi tabani: kavis >= 65 ve alan >= %80 (verilen {esik})'
    return dict(esik=esik, kale_x=kx, tur='donus', paths=[[(round(x), round(y)) for x, y in c[::12]] + [tuple(map(round, c[-1]))] for c in yol.values()], spots=[tuple(s) for s in spots], mines=[], kale=G, ex=0)

G8G_PX = 60.0; G8G_BIRIM = G8G_PX / KT0   # G8g (N241): 60 px / 0,5333 px-birim = 112,5 birim; kontrol 113
G8G_KOPRU = 220.0   # kapi koprusu bolgesi: ankrajin bu yaricapi icinde yol kale kutusuna yaklasabilir (kopru ayagi)
AYAK_H = 0.40   # N274/G10c ayak izi: sprite kutusunun alt %40'i (kale yuksekligi arka sur ustune tasar; yol-kale mesafesi tabanla olculur)
def g8g_olc(S, yol, tanim='tam'):
    """G8g: yol kale kutusunun HER YERINDEN >= 60 px (113 birim) uzak; yalniz kapi koprusunde (ankraj yaricapi 220 birim) birlesir.
    tanim='tam' (varsayilan, yururlukteki): sprite sinir kutusunun tamami. tanim='ayak' (N274 ONERI, anayasa degisikligi inceleyenin): yalniz AYAK IZI (alt AYAK_H*G); yolun kapi ucu (son 60 birim) muaf."""
    kb, _ = kale_kutu(S); ax, ay = S['ankraj']; en = 1e9; yer = None
    if tanim == 'ayak': kb = (kb[0], kb[3] - AYAK_H * KG(S), kb[2], kb[3])
    for k, c in yol.items():
        for n, p in enumerate(c):
            if tanim == 'ayak':
                if math.dist(p, c[-1]) <= 60 or (not S.get('avlu_yasak') and math.dist(p, (ax, ay)) <= G8G_KOPRU): continue
            elif math.dist(p, (ax, ay)) <= G8G_KOPRU: continue
            d = math.hypot(max(kb[0] - p[0], 0, p[0] - kb[2]), max(kb[1] - p[1], 0, p[1] - kb[3]))
            if d < en: en = d; yer = (k, round(p[0]), round(p[1]))
    return dict(min_birim=round(en), min_px=round(en * KT0, 1), yer=yer, uygun=en >= math.ceil(G8G_BIRIM), uygun60=en >= 60, uygun112=en >= 112)

def yaklasma_acisi(S, yol):
    ax, ay = S['ankraj']; out = {}
    for k, c in yol.items():
        son = c[-1]; ara = [p for p in c if math.dist(p, son) >= 110][-1]; dx, dy = son[0] - ara[0], son[1] - ara[1]
        a = math.degrees(math.atan2(-dy, dx)); hedef = math.degrees(math.atan2(0.43, 1.0))   # köprü ekseni: sol-aşağıdan sağ-yukarı, eğim ~0,43
        out[k] = dict(uc_ankraj_mesafe=round(math.dist(son, (ax, ay)), 1), aci=round(a, 1), hedef=round(hedef, 1), sapma=round(abs(a - hedef), 1))
    return out

# N249: KULE UST USTE KURALI. yuva_yarar yalniz plaka elipslerinin (250x126) cakismasina bakiyordu; kule sprite'i (en uzun: firtina/simyaci sev.3 = 372 birim) ustteki yuvaya tasar.
# Olcum (gercek oyun, headless, notlar/inceleme/n249/): koddaki dokunma duzeltmesinden SONRA ayni x'te ustteki kulenin gorunen orani / dokunma dogrulugu:
#   dy=126: %44-49 / %68-75 · dy=150: %49-52 / %77-81 · dy=180: %58-60 / %82-84 · dy=225: %66 / %85 · dx=60'ta dy=126 yeter (%60+ / %78+) · dx>=160'ta orttusme yok.
# SERT (assert): |dx| < KULE_DX_ESIK ise |dy| >= KULE_DY0 - (KULE_DY0-126) * |dx| / KULE_DX_ESIK  (dx=0: 150, dx=60: 126). Esik: ust kule ~%50 gorunur, dokunma ~%78-80 dogru (en kotu kabul). Oyundaki 34 onayli TABLO'nun hepsi gecer (en siki 156).
# UYARI (assert degil, ONERILEN): |dx| < 80 ise dy >= 180 - 54*dx/80 (hedef: >=%58 gorunur, >=%83 dogru dokunma). Kule tepesi dunya ustune tasar: yuva y < 294 (372 birimlik kule, resim orijini 0,85) -> 'tepe_tasma' uyarisi.
# Muafiyet (yalniz SERT): spec kule_komsu_muaf {cift: [[a,b]], gerekce}.
KULE_DY0, KULE_DX_ESIK = 150.0, 60.0
KULE_DY0_UYARI, KULE_DX_UYARI, KULE_TEPE_Y = 180.0, 80.0, 294.0
def kule_dikey_min(dx, dy0=None, dxe=None):
    dy0 = KULE_DY0 if dy0 is None else dy0; dxe = KULE_DX_ESIK if dxe is None else dxe
    return dy0 - (dy0 - 126.0) * dx / dxe if dx < dxe else 0.0
def kule_komsu_olc(spots, S=None):
    m = (S or {}).get('kule_komsu_muaf'); muaf = {tuple(sorted(q)) for q in m.get('cift', [])} if isinstance(m, dict) else set()
    ih, uy = [], []
    for i, (x1, y1) in enumerate(spots):
        for j in range(i + 1, len(spots)):
            x2, y2 = spots[j]; dx, dy = abs(x1 - x2), abs(y1 - y2); need = kule_dikey_min(dx); need_u = kule_dikey_min(dx, KULE_DY0_UYARI, KULE_DX_UYARI)
            if dx < KULE_DX_ESIK and dy < need and tuple(sorted((i + 1, j + 1))) not in muaf: ih.append(dict(a=i + 1, b=j + 1, dx=round(dx), dy=round(dy), gereken_dy=round(need), eksik=round(need - dy)))
            elif dx < KULE_DX_UYARI and dy < need_u: uy.append(dict(a=i + 1, b=j + 1, dx=round(dx), dy=round(dy), gereken_dy=round(need_u)))
    tepe = [dict(yuva=i + 1, y=round(y)) for i, (x, y) in enumerate(spots) if y < KULE_TEPE_Y]
    return dict(uygun=not ih, ihlal=ih, uyari_gorunurluk=uy, tepe_tasma=tepe, kural=f'|dx|<{KULE_DX_ESIK:g} ise |dy|>={KULE_DY0:g}-{KULE_DY0 - 126:g}*|dx|/{KULE_DX_ESIK:g}')

def yakin_mi(x, y, qx, qy):
    """Yuva yerlestirici komsuluk: plaka elipsi (250x126) VEYA N249 kule ust uste SERT kurali (|dx|<60 -> dikey >=150-24*dx/60) ihlali."""
    if ((x - qx) / 250.0) ** 2 + ((y - qy) / 126.0) ** 2 < 1: return True
    return abs(x - qx) < KULE_DX_ESIK and abs(y - qy) < kule_dikey_min(abs(x - qx))

def g8h_olc(S, V, kat, yol0, spots, kb):
    """G8h (N248): iki kol arasinda plaka sigacak serit (yola >=125 birim, plaka elipsi bos) kaliyor ve oradaki yuva iki kolun KENDI (ortak olmayan) hucrelerinden en az 6'sini okcu menzilinde goruyorsa orada yuva OLMALI. Ihlal = bos ama gecerli aday yer. Muafiyet: spec g8h_engel {gerekce, kroki isareti}."""
    pos = {}   # hucre -> (kol, yay konumu): ortak hucre ilk kola yazilir; ayni kolun farkli bacaklari (U donusu) ayri bacak sayilir
    for k, c in yol0.items():
        acc = 0.0
        for i, p in enumerate(c):
            if i: acc += math.dist(p, c[i - 1])
            pos.setdefault(Y._hucre(*p), (k, acc))
    S2 = dict(S, yuva_deneme=0, yuva_n=1, kale_kutu_gevsek_px=S.get('kale_kutu_gevsek_px', 0))
    yerlestir(S2, V, kat, yol0, kb, 7); cand = SON_ADAY[0]
    bos = []
    for x, y, cv in cand:
        if any(yakin_mi(x, y, qx, qy) for qx, qy in spots): continue
        bac = []   # bacaklar: (kol, ort. konum, hucre sayisi); ayni kolda 600 birimden uzak konumlar ayri bacak
        for k in yol0:
            ps = sorted(pos[c][1] for c in cv if c in pos and pos[c][0] == k)
            grp = []
            for q in ps:
                if grp and q - grp[-1][-1] <= 600: grp[-1].append(q)
                else: grp.append([q])
            bac += [(k, sum(g) / len(g), len(g)) for g in grp if len(g) >= 6]
        if len(bac) >= 2: bos.append((x, y, [(b[0], round(b[1]), b[2]) for b in bac]))
    muaf = S.get('g8h_engel')
    return dict(uygun=(not bos) or bool(muaf), bos_yer_sayisi=len(bos), bos_yer_ornek=[(b[0], b[1], b[2]) for b in bos[::max(1, len(bos) // 4)][:3]], muaf=muaf if bos else None)

BANT_KULE_T = 120.0   # N255: kule gorseli plaka merkezinin ~120 birim ustune uzanir (n249 olcumu yoksa varsayim)
BANT_MENU_UST, BANT_MENU_ALT, BANT_H = 110.0, 150.0, 1080.0   # mantiksal px (oyun HUD); 21:9 mantiksal tuval 2520x1080, zoom 0,875; 19,5:9 2340x1080, zoom 0,8125 (W/G.w, G.w=2880)
BANT_PAY = 40.0   # N256: guvenlik payi (mantiksal px): oyunda resim plakalari krokiden asagi kayiyor (h09: 150 px)
BANT_ZOOM = {'21:9': 2520 / 2880.0, '19,5:9': 2340 / 2880.0}
# N257: GERCEK KULE BOYU: en uzun kule 372 birim, resim orijini 0,85 -> tepe = yuva y - 316 (ust para/HUD cubuguna girer). Taban = yuva y (n255 kalibrasyonu: h11 (1750,834) -> -198 px).
BANT_KULE_UST = 0.85 * 372   # 316,2
# Yasak ekran alanlari (mantiksal 1080 yuksek tuval; kaynak/oyun.js UI yerlesimi: waveBtn (O-282, 988) 490x120; kahraman portresi merkez (153, 930) 286x283; buyu dugmeleri merkez x=380+158*o, y=988, r~79):
BANT_YASAK = {'kahraman_portresi': lambda O: (10, 789, 296, 1072), 'buyu_dugmeleri': lambda O: (301, 909, 775, 1067), 'dalga_baslat_dugmesi': lambda O: (O - 527, 928, O - 37, 1048)}
BANT_ASPECT_O = {'21:9': 2520.0, '19,5:9': 2340.0}
def _bant(spots, T, pay):
    """N257: tepe = y-316 MENU_UST'e, taban = y MENU_ALT'a girmesin (toplam pay BANT_PAY px) + YASAK alanlar (portre, buyu dugmeleri, dalga dugmesi): kule govdesi (x+-60, y-316..y) pay kadar buyutulmus yasak dikdortgenle kesismesin. Acilis kamerasi UST hizali; en iyi y0 secilir (tepe pay icinde). Donus: uygun, asan_px (dikey), yasak alan ihlalleri."""
    if not spots: return dict(uygun=True)
    ys = [s[1] for s in spots]; ymin, ymax = min(ys), max(ys); alt_i = ys.index(ymax); r = {}; ok = True
    for ad, z in BANT_ZOOM.items():
        O = BANT_ASPECT_O[ad]; izin = (BANT_H - BANT_MENU_UST - BANT_MENU_ALT - pay) / z; asan = (ymax - ymin + T) - izin; px = round(asan * z, 1)
        y0 = ymin - T - (pay / 2.0) / z   # tepe MENU_UST + pay/2
        yas = []
        for i, (x, y) in enumerate(spots):
            kutu = [((x - 60 + 288) * z, BANT_MENU_UST + (y - T - y0) * z, (x + 60 + 288) * z, BANT_MENU_UST + (y - y0) * z), ((x - 115 + 288) * z, BANT_MENU_UST + (y - 29 - y0) * z, (x + 115 + 288) * z, BANT_MENU_UST + (y + 77 - y0) * z)]   # kule govdesi + plaka
            for yad, f in BANT_YASAK.items():
                a, b, c, d = f(O); a -= pay / 2; b -= pay / 2; c += pay / 2; d += pay / 2
                if any(sx0 < c and sx1 > a and sy0 < d and sy1 > b for sx0, sy0, sx1, sy1 in kutu): yas.append(dict(yuva=i + 1, xy=[x, y], alan=yad))
        r[ad] = dict(izin_birim=round(izin), span_birim=round(ymax - ymin + T), asan_px=px if px > 0 else 0, uygun=asan <= 0 and not yas, en_alt_yuva=alt_i + 1, en_alt_xy=list(spots[alt_i]), yasak_alan=yas)
        ok = ok and r[ad]['uygun']
    return dict(uygun=ok, ymin=ymin, ymax=ymax, T=T, oran=r)

BANT_T_SERT = BANT_KULE_UST   # N260: T=316 (en uzun kule) SERT; model gercekle +-5 px
def bant_guvenli(spots, T=None, pay=None):
    """N260 KILIT: SERT (assert) = taban MENU_ALT + tepe T=316 (en uzun kule) + pay 40 + YASAK ALANLAR (portre, buyu dugmeleri, dalga dugmesi) kule govdesi/plakayla orttusmesin. UYARI katmani kalkti."""
    if not spots: return dict(uygun=True)
    return _bant(spots, BANT_T_SERT if T is None else T, BANT_PAY if pay is None else pay)

def yapilabilirlik(S, V, kat, yol, spots, kb):
    r = {}; kac = [k for k in kat if k.get('engel', 'kacin') == 'kacin']; gec = [k for k in kat if k.get('engel') == 'gec']
    d = {}
    for kk, c in yol.items():
        d[kk] = {k['ad']: round(min(katman_mesafe(p, k) for p in c[::3])) for k in kac + gec}
    r['1_yol_bosluk (engel kenarina; >=70)'] = d
    ih1 = [f'{kk}:{ad}={v}' for kk, dd in d.items() for ad, v in dd.items() if v < 70 and not any(k['ad'] == ad and k.get('engel') == 'gec' for k in kat)]
    for k in gec:   # nehir vb.: yalnız spec'teki geçit/köprü noktasında geçilir
        for kk, c in yol.items():
            gc = [p for p in c[::3] if katman_mesafe(p, k) < 8]
            if gc and not S.get('kopru'): ih1.append(f'{kk}:{k["ad"]} gecit/kopru tanimsiz')
    r['1_ihlal'] = ih1
    ck = []
    for i, s in enumerate(spots):
        for k in kat:
            if k.get('engel', 'kacin') != 'yok' and plaka_cakisir(s, k): ck.append((i + 1, k['ad']))
        if V.get('odak') and DK.rect_cakis(DK.pl_rect(s), tuple(V['odak']), 6): ck.append((i + 1, 'odak'))
    r['2_plaka_engel_cakisma'] = ck
    gu = {}
    for ad, o in DK.ORANLAR:
        k = DK.kamera(o); ih = []; sx0, sx1 = k['guvenli_x']; sy0, sy1 = k['guvenli_y']
        for i, s in enumerate(spots):
            pr = DK.pl_rect(s)
            if pr[0] < sx0 or pr[2] > sx1 or pr[1] < sy0 or pr[3] > sy1: ih.append(f'plaka{i + 1}')
        od = V.get('odak')
        if od and not (od[0] >= sx0 and od[2] <= sx1 and od[1] >= sy0 and od[3] <= sy1): ih.append('ODAK')
        gir = {}
        for kk, c in yol.items():
            gor = [i for i, p in enumerate(c) if k['gor_x'][0] <= p[0] <= k['gor_x'][1] and k['guvenli_y'][0] <= p[1] <= k['guvenli_y'][1]]
            if gor and gor[0] > 0:
                on = c[gor[0] - 1]
                if k['gor_x'][0] <= on[0] <= k['gor_x'][1] and not S.get('giris_ust_alt_kabul'): ih.append(f'GIRIS_HUD_{kk}')   # giriş üst/alt HUD bandından (N202): kenardan değil bandın altından görünür oluyor
            if gor: gir[kk] = dict(ilk_gorunen=[round(c[gor[0]][0]), round(c[gor[0]][1])], gorunen_yol=round(sum(math.dist(c[i], c[i + 1]) for i in gor if i + 1 < len(c))))
        gu[ad] = dict(ihlal=ih, giris=gir, gor_x=k['gor_x'])
    r['3_guvenli_alan'] = gu
    r['4_isik'] = 'metin: ust-sol yumusak isik (istemde, kale/kule sprite ile ayni)'
    r['5_olcek'] = 'metin: istemde olcek cumlesi (goblin<insan<araba, kopru ~2 yol genisligi)'
    r['6_okunurluk'] = 'metin: istemde >=3:1 sarti; resim gelince olculur (harita_denetim)'
    kh = V.get('kale_hava'); r['7_tint'] = f'kale sprite: kale_buyuk{"_" + kh if kh else ""}; harita tint yok (resim kendi mevsimini tasir)'
    if V.get('odak'):
        od = V['odak']; mind = min(math.hypot(max(od[0] - p[0], 0, p[0] - od[2]), max(od[1] - p[1], 0, p[1] - od[3])) for c in yol.values() for p in c[::3])
        r['8_ucan_odak_yol_mesafe'] = round(mind); r['8_ihlal'] = mind < 117
    return r

def bant_olc(S, V, kat, yol, spots, kb):
    """N208: yol/plaka/odak/kale merkez bantta (dünya x 0..2304; yol giriş kuyruğu x<0 hariç) ve HUD güvenli y (10..990) içinde mi"""
    t = []; x0, x1 = BANT
    for kk, c in yol.items():
        if max(p[0] for p in c) > x1: t.append(f'yol {kk} x>{x1:.0f}')
        ic = [p for p in c if p[0] >= x0]
        if S.get('giris_ust_alt_kabul'):   # N211: ust/alt kenardan giris kabul: ilk 10..990 icindeki noktadan SONRA y disina cikmaz; giris parcasi (y disi) serbest
            i0 = next((i for i, p in enumerate(ic) if 10 <= p[1] <= 990), len(ic)); ic = ic[i0:]
        if any(p[1] < 10 or p[1] > 990 for p in ic): t.append(f'yol {kk} y dışı (10..990)')
    for i, s in enumerate(spots):
        pr = DK.pl_rect(s)
        if pr[0] < x0 or pr[2] > x1: t.append(f'plaka{i + 1} x dışı')
    od = V.get('odak')
    if od and (od[0] < x0 or od[2] > x1): t.append('odak x dışı')
    if kb[2] > x1: t.append(f'kale kutusu x {kb[2]:.0f}>{x1:.0f}')
    return dict(bant_x=list(BANT), tasma=t, giris='yol x=0 bant kenarindan girer (kuyruk x<0 seritte cizilmez)')

def celiski(S, V):
    """N221: istem YASAK listesi (renk/figur/yapi/yazi) ile hikaye-odak-ikincil-arazi metni anahtar kelime cakismasi; [(yasak, cakisan cumle)]"""
    metin = ' '.join([V.get('hikaye_en', ''), V.get('odak_en', ''), ' '.join(V.get('ikincil_en', [])), V.get('an_en', ''), S.get('arazi_en', ''), V.get('kopru_en', '')])
    cum = [c.strip() for c in re.split(r'(?<=[.;!?])\s+', metin) if c.strip()]; out = []
    for c in cum:
        lc = c.lower()
        if re.search(r'\b(red|crimson|scarlet)\b[^.;,]{0,25}\b(banners?|flags?|pennants?|standards?)\b|\b(banners?|flags?|pennants?)\b[^.;,]{0,12}\b(red|crimson|scarlet)\b', lc) and not V.get('kirmizi_sancak_izin') and not S.get('kirmizi_sancak_izin'): out.append(('no red banners (the kingdom is BLUE and GOLD)', c))
        if re.search(r'\b(soldiers?|people|crowds?|villagers?|knights?|archers?|workers?|miners?|horses?|creatures?|figures?|troops?)\b', lc) and not re.search(r'\b(no|banners?|marks?|prints?|traces?|totems?|silhouettes?|far|distant|tracks?|abandoned|empty|left|camp|shields?|tents?|beds?)\b', lc): out.append(('No people, animals or creatures near the road/plates', c))
        if re.search(r'\b(second castle|another castle|enemy castle|enemy keep|fortress)\b', lc) and 'far' not in lc and 'distant' not in lc and 'background' not in lc: out.append(('do not paint any castle/keep (G10)', c))
        if re.search(r'\b(signboard|sign|inscriptions?|lettering|letters|logos?|writing|text)\b', lc): out.append(('no text, logos', c))
    return out
KULE_KUTU = (150, 210)   # kule sprite kutusu (genislik, yukseklik): plaka merkezinden yukari uzar
def bos_zemin(S, V, kat, yol, spots, kb):
    """N218: kilavuzda her ~300x300 birimlik hucrede >=1 hikaye nesnesi / zemin farki (arazi katmani, yol, plaka, odak, kale, V['hikaye_nesne'] noktalari) var mi; bos hucre orani"""
    od = V.get('odak'); nes = [tuple(q[:2]) for q in V.get('hikaye_nesne', [])]; bos = 0; top = 0; liste = []
    for cx in range(0, 2304, 300):
        for cy in range(0, 1000, 300):
            top += 1; x1, y1 = min(cx + 300, 2304), min(cy + 300, 1000); dolu = False
            pts = [(cx + (i + .5) * (x1 - cx) / 4, cy + (j + .5) * (y1 - cy) / 4) for i in range(4) for j in range(4)]
            if any(cx <= q[0] < x1 and cy <= q[1] < y1 for q in nes): dolu = True
            if not dolu and od and DK.rect_cakis((cx, cy, x1, y1), tuple(od), 0): dolu = True
            if not dolu and DK.rect_cakis((cx, cy, x1, y1), (kb[0], kb[1], kb[2], kb[3]), 0): dolu = True
            if not dolu and any(cx - 40 <= p[0] <= x1 + 40 and cy - 40 <= p[1] <= y1 + 40 for c in yol.values() for p in c[::4]): dolu = True
            if not dolu and any(DK.rect_cakis(DK.pl_rect(sp), (cx, cy, x1, y1), 0) for sp in spots): dolu = True
            if not dolu and any(katman_mesafe(p, k) == 0 for p in pts for k in kat): dolu = True
            if not dolu: bos += 1; liste.append((cx, cy))
    return dict(bos_hucre=bos, toplam=top, bos_oran=round(bos / top, 2), bos_hucreler=liste)
def on_olum(S, V, tur, kat, yol, spots):
    """N209 on-olum kontrolleri (notlar/inceleme/harita_on_olum.md): (a) plaka marji + 40 px yukari kayma, (b) kule sprite kutusu yol/odak ortuyor mu, (f) donus-tam ortak arazi, (h) yer adi tutarliligi"""
    r = {}; mj = {}; mn = 1e9
    for ad, o in DK.ORANLAR:
        k = DK.kamera(o); sx0, sx1 = k['guvenli_x']; sy0, sy1 = k['guvenli_y']
        for s in spots:
            pr = DK.pl_rect(s); mn = min(mn, (pr[1] - sy0) * KT0, (sy1 - pr[3]) * KT0, (pr[0] - sx0) * KT0, (sx1 - pr[2]) * KT0)
    r['a_plaka_marj_px_min'] = round(mn, 1); r['a_marj_tamam'] = mn >= 60; r['a_40px_yukari_kayma_guvenli'] = mn >= 40
    odak = V.get('odak'); yo = []; od_k = []
    for i, (x, y) in enumerate(spots):
        kb = (x - KULE_KUTU[0] / 2, y - KULE_KUTU[1] + 30, x + KULE_KUTU[0] / 2, y + 30)
        if odak and DK.rect_cakis(kb, tuple(odak), 0): od_k.append(i + 1)
        if any(kb[0] - 30 <= p[0] <= kb[2] + 30 and kb[1] - 30 <= p[1] <= kb[3] + 30 for c in yol.values() for p in c[::3]): yo.append(i + 1)
    r['b_kule_kutusu_odak_kesisen_plaka'] = od_k; r['b_kule_kutusu_yol_ortulen_plaka'] = yo
    kh = V.get('kale_hava'); r['c_kale_tint'] = f'kale_hava={kh}: istemde castle will be tinted by the game' if kh else 'kale_hava yok (tint yok)'
    r['i_g9b_cumle'] = 'istem.md uretiminde FORBIDDEN bolumunde G9b cumlesi sabit (kontrol: zip_yap/uret sonrasi istem.md icinde aranir)'
    ge = giris_kenar_px(yol); r['j_giris_kenar_px'] = ge; r['j_giris_kenar_tamam'] = max(ge.values()) <= 8   # N214 (G9c)
    kb_, _ = kale_kutu(S); r['k_bos_zemin'] = bos_zemin(S, V, kat, yol, spots, kb_)   # N218 on-olum
    r['d_video_dongu'] = 'video istemi: 8 sn dongu, ilk=son kare, sabit kamera (video()'
    tam_k = [k for k in S['arazi'] if not k.get('yalniz')]; r['f_ortak_arazi'] = f'{len(tam_k)}/{len(S["arazi"])} katman ortak; odak ayni: {S["tam"].get("odak") == S["donus"].get("odak")}'
    return r
def olc(S, V, kat, yol, spots, kb, tur='tam', h_sablon=None, yol0=None):
    """yol = kenara uzatilmis yol (G9c); yol0 = uzatilmamis: G8 (kavis/alan/yuva payi) ve yuva analizi yol0 ile, yalniz G8a giris suresi uzamis yolla olculur"""
    mr = Y.menziller(); dd = dd_yap(S, V, yol0 or yol, spots); g = G8.olc('s', dd, mr); an = Y.analiz(dd, mr)
    if yol0:
        gx = G8.olc('s', dd_yap(S, V, yol, spots), mr); g['giris'] = gx['giris']; g['ihlal'] = dict(g['ihlal'], giris=gx['ihlal']['giris']); g['toplam'] = sum(g['ihlal'].values())
    pc = [s['okcu1_pct'] for s in an['yuvalar']]
    hiz = []
    for kk, c in yol.items():
        R = max(v[0] for v in mr.values()); acc = 0; ilk = None
        for a, b in zip(c, c[1:]):
            acc += math.dist(a, b)
            if any((b[0] - sx) ** 2 + ((b[1] - sy) * Y.HAT) ** 2 <= R * R for sx, sy in spots): ilk = acc; break
        hiz.append(dict(kol=kk, uzunluk=round(DK.uzun(c)), uzun_W=round(DK.uzun(c) / W, 2), ilk_menzile_birim=None if ilk is None else round(ilk), sn_hizli135=None if ilk is None else round(ilk / HIZLI, 1), sn_yavas58=None if ilk is None else round(ilk / 58, 1)))
    r = dict(g8=g, yuva_sayisi=len(spots), yuva_gereksiz=len(an['gereksiz']), yuva_cakisan=len(an['cakisan']), okcu_pay_min=min(pc), okcu_pay_ort=round(sum(pc) / len(pc), 1), kollar=hiz, yaklasma=yaklasma_acisi(S, yol), yapilabilirlik=yapilabilirlik(S, V, kat, yol, spots, kb))
    ihlal = []
    for c, v in g['ihlal'].items():
        if v: ihlal.append(f'G8 {G8.KAT_AD[c]}: {v}')
    if any(h['sn_hizli135'] is not None and h['sn_hizli135'] < GIRIS_SN_HIZLI for h in hiz): ihlal.append('G8a: ilk menzile giris < 3,8 sn (hizli birim)')
    for kk, a in r['yaklasma'].items():
        if not S.get('avlu_yasak') and (a['uc_ankraj_mesafe'] > 12 or a['sapma'] > 25): ihlal.append(f'yol ucu kopru ayagina oturmuyor ({kk}: mesafe {a["uc_ankraj_mesafe"]}, aci sapma {a["sapma"]})')
    y = r['yapilabilirlik']; ihlal += [f'yapilabilirlik 1: {x}' for x in y['1_ihlal']] + [f'yapilabilirlik 2: {x}' for x in y['2_plaka_engel_cakisma']]
    for ad, gv in y['3_guvenli_alan'].items():
        if gv['ihlal']: ihlal.append(f'yapilabilirlik 3 ({ad}): {gv["ihlal"]}')
    if y.get('8_ihlal'): ihlal.append('yapilabilirlik 8: odak yola < 117 birim')
    if r['yuva_gereksiz'] or r['yuva_cakisan']: ihlal.append(f'G8c yuva: gereksiz {r["yuva_gereksiz"]}, cakisan {r["yuva_cakisan"]}')
    ymin = S.get('yuva_min', 12)   # N227: alt sinir 9; 9-11 yuva ancak spec 'yuva_bot_kanit' (bot32 normal+zorK 1.5 kisa kosu notu) varsa kabul
    if ymin < 8 or (ymin < 9 and not (S.get('yuva_min_gerekce') and S.get('yuva_bot_kanit'))): ihlal.append(f'yuva_min {ymin} < 9 (alt sinir 9, N227; 8 yalniz N246 karariyla: spec yuva_min_gerekce + yuva_bot_kanit)')
    if len(spots) < ymin: ihlal.append(f'yuva sayisi {len(spots)} < {ymin} (zirh stratejisi dusuyor, baglama_sonuc.md)')
    elif len(spots) < 12 and not S.get('yuva_bot_kanit'): ihlal.append(f'yuva sayisi {len(spots)} < 12: spec yuva_bot_kanit (bot32 normal + zorK 1.5 kisa kosu sonucu) yok (N227)')
    r['kule_komsu'] = kule_komsu_olc(spots, S)
    if not r['kule_komsu']['uygun']: ihlal.append(f"N249 kule ust uste: {len(r['kule_komsu']['ihlal'])} cift (ornek {r['kule_komsu']['ihlal'][:2]}); dikey komsu araligini ac ya da spec kule_komsu_muaf (cift+gerekce)")
    r['g8g_tam'] = g8g_olc(S, yol0 or yol, 'tam'); r['g8g_ayak'] = g8g_olc(S, yol0 or yol, 'ayak'); r['g8g'] = dict(r['g8g_ayak'], uygun=r['g8g_ayak']['uygun60'])   # N281: G8g = AYAK IZI (dunya birimi >=60; 112 ile de raporlanir); tam kutu sadece bilgi
    r['bant_guvenli'] = bant_guvenli(spots)
    if S.get('bplus_anahtar'):   # N267: B+ (0,8) + E genisletme kamerasi, yasak alanlar ekran uzayinda (araclar/bplus_bant.py); statik bant bu kipte yerini B+'a birakir
        import bplus_bant as BB; bk = BB.kontrol(S['bplus_anahtar'], [tuple(q) for q in spots], S.get('bplus_gx', 397.0)); r['bant_guvenli'] = dict(uygun=all(not v['bad'] for v in bk.values()), bplus=bk, oran={})
    if not r['bant_guvenli']['uygun']: ihlal.append('BANT (B+/N257): ' + str({k: v['bad'] for k, v in r['bant_guvenli'].get('bplus', {}).items() if v['bad']})) if r['bant_guvenli'].get('bplus') else ihlal.append('BANT (N257): ' + '; '.join(f"{k}: asan {v['asan_px']} px (en alt yuva {v['en_alt_yuva']} {v['en_alt_xy']}) yasak {[(q['yuva'], q['alan']) for q in v['yasak_alan']]}" for k, v in r['bant_guvenli']['oran'].items() if not v['uygun']) + ' -> yuvalari yukari al (yuva_y_max)')
    r['g8h'] = g8h_olc(S, V, kat, yol0 or yol, spots, kb)
    if not r['g8h']['uygun']: ihlal.append(f"G8h: kollar arasinda bos yuva yeri ({r['g8h']['bos_yer_sayisi']} aday, ornek {r['g8h']['bos_yer_ornek'][:2]}); yuva ekle ya da spec g8h_engel (gerekce+kroki isareti)")
    if not r['g8g']['uygun']: ihlal.append(f"G8g (ayak izi, N281): yol kale AYAK IZINE {r['g8g']['min_birim']} birim < 60 ({r['g8g']['yer']}); 112: {'tamam' if r['g8g_ayak']['uygun112'] else 'ihlal'}, tam kutu: {r['g8g_tam']['min_birim']} birim (bilgi)")
    if tur == 'donus':
        r['g8e'] = g8e_olc(S, V, yol)
        if not r['g8e']['uygun']: ihlal.append('G8e: donus yolu tam yolundan yeterince farkli degil (yeni kol yok, tam-disi oran < %25)')
    if h_sablon is not None:   # G8f (N206): şablon/kale konumu/giriş alanları + çeşitlilik denetimi (atanmış haritalar arasında)
        if h_sablon != 1 and (not S.get('sablon') or not S.get('kale_konum')): ihlal.append('G8f: spec sablon/kale_konum alani eksik')   # s1 onayli: sablon VARSAYILAN (harita_sablon.py)
        else:
            import harita_sablon as HS
            L = [x for x in HS.satirlar() if x['sablon'] and not x.get('plan')]; ih8f = [x for x in HS.denetle(L)[0] if 'eksik' not in x and 'kale konumu' not in x and 'giris turu' not in x and 'giriş türü' not in x]
            ihlal += ['G8f: ' + x for x in ih8f]
    r['merkez_bant'] = bant_olc(S, V, kat, yol, spots, kb); r['on_olum'] = on_olum(S, V, tur, kat, yol, spots)
    if S.get('bant_zorunlu'):
        oo = r['on_olum']
        if not oo['a_marj_tamam']: ihlal.append(f"on-olum (a): plaka guvenli alan marji {oo['a_plaka_marj_px_min']} px < 60")
        if oo['b_kule_kutusu_odak_kesisen_plaka']: ihlal.append(f"on-olum (b): kule kutusu odaga biniyor: plaka {oo['b_kule_kutusu_odak_kesisen_plaka']}")
    if not r['on_olum']['j_giris_kenar_tamam']: ihlal.append(f"on-olum (j, G9c): yol ucu tuval kenarina > 8 px: {r['on_olum']['j_giris_kenar_px']}")
    if S.get('detay_kontrol') and r['on_olum']['k_bos_zemin']['bos_oran'] > 0.15: ihlal.append(f"on-olum (k, N218): bos zemin hucre orani {r['on_olum']['k_bos_zemin']['bos_oran']} > 0.15 (hikaye_nesne/zemin farki ekle)")
    if S.get('bant_zorunlu') and r['merkez_bant']['tasma']: ihlal.append(f"merkez bant (N208): {r['merkez_bant']['tasma']}")
    if S.get('avlu_yasak'):
        r['avlu'] = avlu_olc(S, yol0 or yol); ihlal.extend(r['avlu']['ihlal'])
        for i, q in enumerate(spots):
            if avlu_yasak_mi(S, yol0 or yol, q[0], q[1]): ihlal.append(f'G10b yuva {i + 1} avlu duvar bandina degiyor')
    r['ihlal'] = ihlal
    return r

# ---- çizim
def kale_sprite(V, G):
    kh = V.get('kale_hava'); f = os.path.join(KOK, 'assets', 'kale_buyuk' + ('_' + kh if kh else '') + '.webp')
    return Image.open(f).convert('RGBA'), os.path.basename(f)
def serit_tara(im, yazi):
    """N208: yan şeritleri (dünya x<0 ve x>2304) çapraz taramayla işaretle: manzara devam eder, yol/plaka YOK"""
    ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov); b0, b1 = P(BANT[0], 0)[0], P(BANT[1], 0)[0]
    mk = Image.new('L', im.size, 0); dm = ImageDraw.Draw(mk); dm.rectangle((0, 0, b0, CH), fill=255); dm.rectangle((b1, 0, CW, CH), fill=255)
    if E_PAYI: dm.rectangle((0, 0, CW, P(0, -432.0)[1]), fill=255); dm.rectangle((0, P(0, 1488.0)[1], CW, CH), fill=255)
    d.rectangle((0, 0, CW, CH), fill=(255, 255, 255, 40))
    x = -CH
    while x < CW: d.line((x, CH, x + CH, 0), fill=(255, 255, 255, 150), width=2); x += 22
    ov.putalpha(Image.composite(ov.getchannel('A'), Image.new('L', im.size, 0), mk))
    d = ImageDraw.Draw(ov); d.line((b0, 0, b0, CH), fill=(255, 255, 255, 230), width=3); d.line((b1, 0, b1, CH), fill=(255, 255, 255, 230), width=3)
    im = im.convert('RGBA'); im.alpha_composite(ov); im = im.convert('RGB')
    if yazi:
        d = ImageDraw.Draw(im)
        for a, b in ((0, b0), (b1, CW)):
            for i, t in enumerate(['manzara devam eder', 'plaka KOYMA (yol kenara dek surer)']): d.rectangle((a + 4, 330 + i * 16, b - 4, 344 + i * 16), fill=(0, 0, 0)); d.text((a + 8, 331 + i * 16), t, fill=(255, 255, 255))
    return im
def kroki_ciz(S, V, kat, yol, spots, kb, avlu, acikla=False):
    im = Image.new('RGB', (CW, CH), tuple(S.get('zemin', [70, 78, 66]))); d = ImageDraw.Draw(im)
    for k in kat:
        c = tuple(k['renk']); t = k['tip']
        if t == 'poly': d.polygon([P(*GEN(q)) for q in k['nokta']], fill=c)
        elif t == 'rect': x0, y0, x1, y1 = k['nokta']; d.rectangle((*P(x0, y0), *P(x1, y1)), fill=c)
        elif t == 'elips': cx, cy, rx, ry = k['nokta']; d.ellipse((*P(cx - rx, cy - ry), *P(cx + rx, cy + ry)), fill=c)
        elif t == 'cizgi':
            w = k.get('en', 60) * KT / 2
            nk = [tuple(q) for q in k['nokta']]; nk[0] = GEN(nk[0]) if nk[0][0] <= 0 or nk[0][1] <= -240 else nk[0]; nk[-1] = GEN(nk[-1]) if nk[-1][0] >= 2304 or nk[-1][1] <= -240 or nk[-1][1] >= 1296 else nk[-1]
            for q in DK.polyline_ince(nk, 8): a = P(*q); d.ellipse((a[0] - w, a[1] - w, a[0] + w, a[1] + w), fill=c)
    od = V.get('odak')
    if od and acikla: d.rectangle((*P(od[0], od[1]), *P(od[2], od[3])), outline=(255, 255, 255), width=3, fill=(60, 110, 200))
    elif od: d.rectangle((*P(od[0], od[1]), *P(od[2], od[3])), fill=tuple(V.get('odak_renk', [60, 110, 200])))
    w = YOL_EN * KT / 2
    for c in yol.values():
        kalan = 0.0; ws = []
        for j in range(len(c) - 1, -1, -1):   # uctan geriye: son AVLU_DARALMA birimde genislik kapi bandina daralir
            if j < len(c) - 1: kalan += math.dist(c[j], c[j + 1])
            ws.append(w if not S.get('avlu_yasak') or kalan >= AVLU_DARALMA else (AVLU_KAPI_W * KT / 2) + (w - AVLU_KAPI_W * KT / 2) * kalan / AVLU_DARALMA)
        ws.reverse()
        for (x, y), wi in zip(c, ws):
            a = P(x, y); d.ellipse((a[0] - wi, a[1] - wi, a[0] + wi, a[1] + wi), fill=(150, 110, 70))
    rx, ry = PL_W * KT / 2, PL_H * KT / 2
    for i, (x, y) in enumerate(spots):
        a = P(x, y + 24); d.ellipse((a[0] - rx, a[1] - ry, a[0] + rx, a[1] + ry), fill=(165, 165, 165), outline=(20, 20, 20), width=2)
        if acikla: d.text((a[0] - 6, a[1] - 5), str(i + 1), fill=(0, 0, 0))
    av = avlu_poligon(S, yol); pp = [P(*q) for q in av['poly']]
    d.polygon(pp, outline=(240, 220, 40)); d.line(pp + [pp[0]], fill=(240, 220, 40), width=4)
    kx, ky = P(*av['kapi']); kw = AVLU_KAPI_W * KT / 2
    if av['yon'] in ('sol', 'sag'): d.line((kx, ky - kw, kx, ky + kw), fill=(120, 80, 40), width=7)
    else: d.line((kx - kw, ky, kx + kw, ky), fill=(120, 80, 40), width=7)
    d.ellipse((kx - 5, ky - 5, kx + 5, ky + 5), fill=(255, 40, 40))
    spr, _ = kale_sprite(V, KG(S)); G = KG(S)
    sz = round(G * KT); spr = spr.resize((sz, sz), Image.LANCZOS); a = spr.getchannel('A').point(lambda v: int(v * 0.6)); spr.putalpha(a)
    im = im.convert('RGBA'); im.alpha_composite(spr, (round(P(kb[0], kb[1])[0]), round(P(kb[0], kb[1])[1]))); im = im.convert('RGB'); d = ImageDraw.Draw(im)
    im = serit_tara(im, acikla); d = ImageDraw.Draw(im)
    if acikla:
        for ad, o in [('16:9', 16 / 9), ('4:3', 4 / 3)]:
            k = DK.kamera(o); g0, g1 = P(0, k['guvenli_y'][0]), P(2304, k['guvenli_y'][1])
            if ad == '16:9': d.rectangle((g0[0], g0[1], g1[0], g1[1]), outline=(0, 220, 0), width=2)
            else: d.line((*P(k['gor_x'][0], -60), *P(k['gor_x'][0], 1000)), fill=(255, 140, 0), width=2); d.line((*P(k['gor_x'][1], -60), *P(k['gor_x'][1], 1000)), fill=(255, 140, 0), width=2)
        y0 = 12
        for k in kat:
            d.rectangle((12, y0, 28, y0 + 11), fill=tuple(k['renk'])); d.text((34, y0), k['ad'].replace('_', ' ') + (' (gecit: kopru)' if k.get('engel') == 'gec' else ''), fill=(255, 255, 255)); y0 += 15
        for t, c in [('yol', (150, 110, 70)), ('plaka', (165, 165, 165)), ('kale (yari saydam)', (240, 220, 40)), ('ODAK', (60, 110, 200)), ('yesil cerceve: 16:9 guvenli y; turuncu: 4:3 gorus siniri', (0, 220, 0))]:
            d.rectangle((12, y0, 28, y0 + 11), fill=c); d.text((34, y0), t, fill=(255, 255, 255)); y0 += 15
    return im

# ---- metin
def kroki_notu(r):
    g = r['g8']; return (f"G8: uzun/W {g['uzun_w']}, min yaricap {g['kavis']}, kesisme {g['kesisme']}, dugum {g['dugum']}, alan %{g['alan']}, avlu %{g['avlu']}, giris sn {g['giris']}, yuva {r['yuva_sayisi']} (gereksiz {r['yuva_gereksiz']}, okcu payi min %{r['okcu_pay_min']})")

def istem_en(S, V, kat, h, tur, ad_en, kollar_en, N, onceki):
    kale_ad = V['yer_en']
    ost = [f'({i}) {t}' for i, t in zip(['i', 'ii', 'iii', 'iv'], V['ikincil_en'])]
    return f"""# {h}. harita ({tur}) - ressam istemi (N201 akan teslim; onaydan sonra ChatGPT'ye)
Yöntem (N190/N192): resmi kurala boğmuyoruz. Kroki YALNIZ yaklaşık güzergâh ve plaka yeri; ressam kompozisyonu serbestçe boyar, VERİ RESME UYAR (`harita_baglama.py --resimden`).

## Dosyalar (sırayla)
1. `kroki_1536_arazi.png` - TASARIM KILAVUZU (sahnede ÇİZİLMEZ): kahverengi şerit = yol(lar), gri elipsler = plakalar, renkli bölgeler = arazi planı, mavi kare = ODAK sahne, YARI SAYDAM KALE = oyunun kaleyi çizeceği yer ve ölçek.
2. `kale_referans.png` - kale sprite'ı tek başına (oyun bunu resmin ÜSTÜNE çizer).
3. `stil_plaka_yol_s8t.jpg` - plaka + yol STİL referansı.
4. `atmosfer_1536.jpg` - şimdiki sahne (yalnız ışık/renk/doku referansı; kompozisyonu KOPYALAMA).
{onceki}
## PROMPT (English)
> BEFORE ANYTHING ELSE, THE STORY OF THIS MAP, which the picture must tell at a glance: {V['hikaye_en']}
>
> This castle is drawn by the game on top of the painting: do NOT paint any castle there; paint calm ground under its footprint; the road must arrive from the lower-left exactly at the foot of the castle's stone bridge, in the direction of the bridge.
>
> The castle that the game draws here IS this place's own stronghold (for this map: {kale_ad}). Do not paint another castle or keep; paint what surrounds it: its outer walls, the ground before its gate, the foot of its stone bridge and the courtyard, so that the castle sits naturally inside the painting.
>
> I attached a design guide (image 1), the castle reference (image 2), a style reference for the stone-ringed tower plates and the road (image 3) and an atmosphere reference (image 4). The guide shows only the APPROXIMATE route of the road and the APPROXIMATE places of the gray plates: paint a natural, beautiful landscape in the spirit of the guide, you may shift things by a hand's width if the painting needs it; do NOT copy the guide's colours or shapes literally, do not draw its flat shapes, and do not draw the translucent castle. The road must be a continuous, clearly readable, medium-tone track with gentle curves: {kollar_en}. It never goes under, behind or through anything: no tunnels, no arches, no tree crowns over the road{V.get('kopru_en', '')}.
>
> FOCAL SCENE (largest, brightest, readable at first glance): {V['odak_en']} Everything else is a little darker so the eye lands here.
>
> SECONDARY (2-3 story elements, each large enough to read, no confetti): {' '.join(ost)} Fences only where they mean something (a fence beside the road everywhere is forbidden).
>
> TERRAIN: {S['arazi_en']}{' ' + V['an_en']}
>
> LIGHT AND PERSPECTIVE: {V['isik_en']} 3/4 top-down view like the plates in image 3. Scale: a cart is about 1.3 times the length of a human, a banner pole about 1.5 times a human height; the goblin < human < cart order must hold. Objects on or beside the road must be low (no tall trees, poles or banners standing on the road or on the plates).
>
> READABILITY: the road must be a mid-tone with at least 3:1 contrast against the dark units that walk on it, and the plates at least 3:1 against the ground. No pure black or white blocks. Keep the top 8% and bottom 12% calmer (interface bars), nothing important there; keep important details (road, plates) out of the outer 8% strip at the left and right edges.
>
> FORBIDDEN: blood, corpses, wounded people, gore (13+); no red banners of the kingdom (the kingdom is BLUE and GOLD){(' - the ONLY red banners allowed are the enemy red banners named in the story') if (V.get('kirmizi_sancak_izin') or S.get('kirmizi_sancak_izin')) else ''}; no text, logos, extra roads, extra buildings; No people, animals or creatures anywhere near the road or plates, and nothing that could be mistaken for a game unit; tell the story with objects, traces, light, smoke, banners and silhouettes far in the background only. {G9C} do not paint the gray plate ellipses literally, paint {N} stone-ringed tower plates in the style of image 3 near those places, each beside the road at junctions and bends, never on the road, exactly {N} of them.
>
> DETAIL DENSITY: The last attached image is the detail reference (a crop of an approved painting; no content to copy). {DETAY}
>
> {('CASTLE TINT: the game draws the castle on top of the painting and will tint it for the weather/time of day of this scene (' + V['kale_hava'] + '); the castle will be tinted by the game, so do not paint it and keep the ground under it calm and neutral.') if V.get('kale_hava') else 'CASTLE TINT: the castle will be tinted by the game only if the scene needs it; do not paint it.'}\n>\n> CANVAS: the picture is a 21:9 field of view painted on a 3:2 canvas. Keep road and plates inside the central area; let the landscape continue to the left and right edges. The two diagonally hatched side strips of the guide (about 10% of the width at each side) mean: the landscape simply continues there (same ground, forest, water, rock as the neighbouring terrain), with NO plates, NO castle, NO focal scene and no text in them (the road itself simply continues through the strip to the image border, as drawn in the guide); do not paint the hatching. Every road runs all the way to the very edge of the picture; the castle stands inside the central area. COURTYARD: the castle stands INSIDE a walled courtyard drawn in the guide as a yellow rectangle (the castle fills about 60-75% of the inner width, in front of the back wall); the gate in the front wall faces the road and is marked by the brown bar with a red dot; the road ends AT the painted gate and narrows to the gate width over its last stretch; the road continues INSIDE the courtyard from the gate toward the keep (paved/dirt path of about 115 px), the courtyard interior is drawn as ground, the keep is centered in the courtyard. FORBIDDEN: the castle outside the walls, a gate that does not meet the road.
>
> Output: one PNG, 3:2 (1536x1024 composition or larger 3:2), full bleed, uncompressed.

## İstem (Türkçe özet)
{V['ozet_tr']}

## Kabul (resim gelince)
- `harita_baglama.py --resimden` (yol ekseni + plakalar resimden), G8 + yapılabilirlik 8 madde + bot (bot32 <bölüm> --hepsi --sadece=1,3,5,7 --yol dosya --yuva dosya), oyun içi kareler.
- G8 tutmazsa YALNIZ o madde için kısa düzeltme istemi.
"""

def oku_tr(S, V, h, tur, ad_tr, r, dosya_sprite):
    g = r['g8']; return f"""# Paket {h}. harita ({tur}) - OKU
Yer: **{ad_tr}** ({'ilk ziyaret' if tur == 'tam' else 'dönüş'}); hava/an: {V['an_tr']}. Kale sprite: `{dosya_sprite}` (G={KG(S)}, ankraj {S['ankraj']}).
- Hikâye (tek cümle): {V['tek_cumle_tr']}
- ODAK: {V['odak_tr']}  İkincil: {' / '.join(V['ikincil_tr'])}
- Dosyalar: `kroki_1536_arazi.png` (kılavuz), `kroki_aciklamali.png` (açıklamalı, insan için), `kale_referans.png`, `stil_plaka_yol_s8t.jpg`, `atmosfer_1536.jpg`, `istem.md` (EN istem + TR özet), `olcum.json`, `duzen.json`.
- Ölçüm: {kroki_notu(r)}. İhlal: {'yok' if not r['ihlal'] else '; '.join(r['ihlal'])}.
- Hikâye taslağı: ONAY BEKLİYOR (metin kolu g9 taslağı `araclar/hikaye_dolgu.json` + `araclar/hikaye32.py`; inceleyen onaylar). Dönüşte yer adı = ekrandaki `donus.N` adı.
- Yapılabilirlik 8 madde: bkz. `olcum.json` (yapilabilirlik).
- Sıra: inceleyen onayı -> resim (ChatGPT, 3:2) -> `harita_baglama.py --resimden` -> G8/bot -> video (`harita_paket.py --video {h and 's' + str(h)}_{tur}`).
"""

def video(h, tur):
    ad = f's{h}_{tur}'; kl = os.path.join(CIKTI, ad); S, V, kat = spec_yukle(h, tur)
    dj = json.load(open(os.path.join(kl, 'duzen.json'), encoding='utf-8')); yol = {k: [tuple(p) for p in v] for k, v in dj['yol'].items()}; spots = [tuple(s) for s in dj['yuvalar']]
    kb, avlu = kale_kutu(S)
    m = Image.new('L', (CW, CH), 255); d = ImageDraw.Draw(m); w = 55 * KT
    for c in yol.values():
        for x, y in c[::2]: a = P(x, y); d.ellipse((a[0] - w, a[1] - w, a[0] + w, a[1] + w), fill=0)
    for x, y in spots: a = P(x, y + 24); d.ellipse((a[0] - PL_W * KT * 0.62, a[1] - PL_H * KT * 0.7, a[0] + PL_W * KT * 0.62, a[1] + PL_H * KT * 0.7), fill=0)
    a, b = P(kb[0], kb[1]), P(kb[2], kb[3]); d.rectangle((a[0], a[1] + (b[1] - a[1]) * 0.15, b[0], b[1]), fill=0)
    m.save(os.path.join(kl, 'video_maske_1536.png'))
    hr = '; '.join(V['video_en'])
    txt = f"""# {ad} - CANLI VIDEO istemi (N196 örüntüsü; resim ONAYLANDIKTAN sonra, ChatGPT video)
Girdi: başlangıç karesi = ONAYLI resim (4K/en büyük); maske = `video_maske_1536.png` (SİYAH = DURAĞAN: yol + plakalar + kale avlusu; BEYAZ = hareket edebilir). Resim bağlandıktan sonra maske yol/plaka verisinden (resimden) yeniden üretilir: `harita_paket.py --video {ad}`.

## PROMPT (English, tek, vurgulu)
> Animate this exact painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan. Do NOT add any new object, person, creature or text; do not change the layout. The road, the stone tower plates and the courtyard in front of the castle stay perfectly still (no sliding, no flicker, nothing moving on them). Only these gentle motions: {hr}. Everything else stays still. The first and last frame must match so the loop is seamless. Mood: {V['an_en_kisa']}.

## TR özet
Sabit kamera; yeni nesne yok; yol/plaka/avlu durağan; yalnız: {' / '.join(V['video_tr'])}. 8 sn döngü, ilk=son kare. Bağlama: N167 (iOS mp4 H.264), döngü dikişi 0, bellek bütçesi.
"""
    open(os.path.join(kl, 'video_istem.md'), 'w', encoding='utf-8').write(txt); print('video istemi:', kl)

def yol_tutarli(S, V, yol, yol_cumle):
    """N225: OKU YOL cumlesindeki yon/oge kelimeleri krokiyle tutarli mi; [aciklama]"""
    t = yol_cumle.lower(); ih = []; c = list(yol.values())[0]; p0 = c[0]; son = c[-1]
    ad = lambda *k: [a for a in S['arazi'] if any(x in a['ad'] for x in k)]
    cy = lambda a: (sum(q[1] for q in a['nokta']) / len(a['nokta'])) if a['tip'] in ('poly', 'cizgi') else (a['nokta'][1] if a['tip'] == 'elips' else (a['nokta'][1] + a['nokta'][3]) / 2)
    bs = [q[0] for q in yol.values()]   # N244: cok kollu: giris cumlesi HERHANGI bir kolun girisiyle eslesmeli
    if 'üst kenardan' in t and not any(q[1] <= -50 for q in bs): ih.append('metin: ust kenardan giris, kroki girisi ust kenar degil')
    if re.search(r'\bsoldan\b|sol kenardan', t) and not any(q[0] <= 0 and -50 <= q[1] <= 1000 for q in bs): ih.append('metin: soldan giris, kroki girisi sol kenar degil')
    if 'alt kenardan' in t and not any(q[1] >= 1000 for q in bs): ih.append('metin: alt kenardan giris, kroki girisi alt kenar degil')
    if 'kıyı' in t and not ad('kiyi', 'deniz', 'sahil', 'nehir'): ih.append('metin: kiyi, krokide kiyi/deniz katmani yok')
    if 'nehir' in t and not ad('nehir'): ih.append('metin: nehir, krokide nehir katmani yok')
    if 'köprü' in t and not (S.get('kopru') or ad('kopru')): ih.append('metin: kopru, krokide kopru yok')
    if 'vadi' in t and not ad('vadi'): ih.append('metin: vadi, krokide vadi katmani yok')
    for kel, alt in (('alt kıyı', True), ('alt kıyıda', True), ('üst kıyı', False), ('üst uçurum', False)):
        if kel in t:
            k = ad('kiyi', 'deniz', 'ucurum', 'sahil')
            if not k or not any((cy(a) > 600) == alt for a in k): ih.append(f'metin: {kel}, krokide o konumda kiyi/ucurum katmani yok')
    ax, ay = S['ankraj']
    for kel, lo, hi in (('sağ üst', -999, 600), ('sağ alt', 700, 999), ('sağ orta', 450, 800)):
        if re.search(kel + r'\w*', t) and 'kale' in t and not (lo <= ay <= hi): ih.append(f'metin: {kel} kale, ankraj y={ay} bu konumda degil')
    if 'halka' in t:
        a = [math.atan2(b[1] - a_[1], b[0] - a_[0]) for a_, b in zip(c[::6], c[6::6])]; d = 0
        for x, y in zip(a, a[1:]): d += (y - x + math.pi) % (2 * math.pi) - math.pi
        if abs(math.degrees(d)) < 270: ih.append(f'metin: halka, kroki yolunun toplam donusu {round(abs(math.degrees(d)))} derece (<270)')
    return ih

def giris_kenarlari(yol):
    """N243: her kolun GIRIS kenari/kenarlari (uzatilmis yolun ilk noktasi; kosede ikisi): {kol: {'sol','ust','alt'}}"""
    out = {}
    for k, c in uzat(yol).items():
        x, y = c[0]; e = set()
        if x <= GORUS_X[0] + 250: e.add('sol')
        if y <= -OY0 + 250: e.add('ust')
        if y >= WY1 - 250: e.add('alt')
        out[k] = e or {'?'}
    return out
_KEN = [({'ust'}, r'top edge|upper edge|top of the picture|top border|üst kenar|üstten'), ({'alt'}, r'bottom edge|bottom border|alt kenar|alttan giren'), ({'alt', 'sol'}, r'lower[- ]left|bottom[- ]left|sol alt|alt-sol'),
        ({'ust', 'sol'}, r'upper[- ]left|sol üst|top[- ]left'), ({'sol'}, r'left edge|left corner|left side of the picture|sol kenar|soldan|sol köşe')]
_YENI = re.compile(r'second (arm|trail|track|lane)|new (arm|trail|track)|\bnew rutted|second arm|SECOND|YENİ (KOL|YOL)|ikinci kol|yeni (kol|iz)|ikinci iz|YENI KOL', re.I)
def giris_metin_tutarli(S, V, yol):
    """N243: kroki yol verisindeki giris kenari ile metinlerdeki (yol_en, ozet_tr, ikincil_en/tr) giris kenari sozcukleri celisirse [aciklama]. Yeni kol cumleleri yeni kolun kenariyla, 'enters' cumleleri herhangi bir kolun kenariyla eslesmeli."""
    gk = giris_kenarlari(yol); tam = set(giris_kenarlari(yollar(S)))
    yeni = set().union(*[e for k, e in gk.items() if k not in tam]) if any(k not in tam for k in gk) else set(); hepsi = set().union(*gk.values())
    metin = [V.get('yol_en', S.get('yol_en', '')), V.get('ozet_tr', '')] + list(V.get('ikincil_en', [])) + list(V.get('ikincil_tr', []))
    ih = []
    for m in metin:
        for c in re.split(r'(?<=[.;!?])\s+|[;,]\s*|: ', m):
            ed = set().union(*[ad for ad, rx in _KEN if re.search(rx, c, re.I)])
            if not ed or not re.search(r'enter|girer|gelen|coming in|iz\b|kol', c, re.I): continue
            if _YENI.search(c):
                if yeni and not (ed & yeni): ih.append(f'yeni kol cumlesi {sorted(ed)} der, krokide yeni kol {sorted(yeni)} kenarindan giriyor: <{c[:90]}>')
            elif re.search(r'enter|girer', c, re.I) and not re.search(r'\b(main|MAIN|ana)\b', c) and not (ed & hepsi):
                ih.append(f'giris cumlesi {sorted(ed)} der, krokide girisler {sorted(hepsi)}: <{c[:90]}>')
    return ih

def giris_konum(yol):
    """N245: her kolun giris kenari + kenar boyunca konum orani (sol: y/(1920), ust/alt: x/2880 tuval): {kol: (kenar, oran)}"""
    out = {}
    for k, c in uzat(yol).items():
        x, y = c[0]
        if x <= GORUS_X[0] + 5: out[k] = ('sol', (y + OY0) / 1920.0)
        elif y <= -OY0 + 5: out[k] = ('ust', (x - GORUS_X[0]) / (GORUS_X[1] - GORUS_X[0]))
        elif y >= WY1 - 5: out[k] = ('alt', (x - GORUS_X[0]) / (GORUS_X[1] - GORUS_X[0]))
        else: out[k] = ('?', 0.5)
    return out
def kose_tutarli(S, V, yol):
    """N245: 'corner/kose' sozcugu YALNIZ giris noktasi gercekten koseyse (kenar boyunca <=%12 pay): ilgili metin cumlesindeki yon (ust/alt + sol) bir kolun gercek kosesiyle eslesmeli"""
    gk = giris_konum(yol); kose = set()
    for k, (e, f) in gk.items():
        if e == 'sol': kose.add(('ust' if f <= 0.12 else 'alt' if f >= 0.88 else None, 'sol'))
        elif e in ('ust', 'alt'):
            kose.add((e, 'sol' if f <= 0.12 else 'sag' if f >= 0.88 else None))
    kose = {q for q in kose if None not in q}
    metin = [V.get('yol_en', S.get('yol_en', '')), V.get('yol_tr', ''), V.get('ozet_tr', ''), S.get('arazi_en', ''), S.get('giris', '')] + list(V.get('ikincil_en', [])) + list(V.get('ikincil_tr', []))
    ih = []
    for m in metin:
        for c in re.split(r'(?<=[.;!?])\s+|[;,]\s*|: ', m):
            if not re.search(r'corner|k[öo]şe|kose', c, re.I) or not re.search(r'enter|girer|giris|giriş|entry|iki kol|arms?', c, re.I): continue
            dy = 'ust' if re.search(r'upper|top|üst|ust', c, re.I) else 'alt' if re.search(r'lower|bottom|\balt\b', c, re.I) else None
            dx = 'sol' if re.search(r'left|\bsol', c, re.I) else 'sag' if re.search(r'right|\bsağ|\bsag', c, re.I) else None
            if dy and dx and (dy, dx) not in kose: ih.append(f'metin "{dy}-{dx} kose" diyor, krokide giris kosesi {sorted(kose) or "yok"} (giris konumlari {({k: (e, round(f, 2)) for k, (e, f) in gk.items()})}): <{c[:80]}>')
            elif not kose: ih.append(f'metin kose diyor, krokide hicbir giris kosede degil ({({k: (e, round(f, 2)) for k, (e, f) in gk.items()})}): <{c[:80]}>')
    return ih
TASARIM_NOTU = re.compile(r'\b(Odak|İkincil|Ikincil|Focus|Focal|Secondary|FOCAL|SECONDARY)\b')
def yol_satiri(S, V):
    """N245: OKU 'YOL:' satiri = V['yol_tr'] (varsa) ya da ozetteki yol cumleleri; tasarim notu (Odak/Ikincil...) ASLA"""
    if V.get('yol_tr'): return V['yol_tr']
    ozet = V.get('ozet_tr', ''); c = [x.strip() for x in re.split(r'(?<=[.!?])\s+', ozet) if re.match(r'(Yol|YENİ YOL|YENİ KOL|Ana yol|İki yol|Yollar|İkinci kol|Ana kol|Yol )', x.strip(), re.I)]
    return ' '.join(c[:2])
def yol_satiri_kontrol(S, V, yol):
    t = yol_satiri(S, V); ih = []
    if not t: return ['YOL satiri bos: spec V[yol_tr] (kolların giriş kenarı + gidiş + kaleye varış) yaz']
    if TASARIM_NOTU.search(t) or re.search(r'(Kraliyet|Fısıltılar|Kızıl|Kristal|Kemik|Element) [^.]*: ', t): ih.append('YOL satirinda tasarim notu sozcuku (Odak/Ikincil/...): ' + t[:80])
    if not re.search(r'kenar|köşe|soldan|sağdan|üstten|alttan|girer', t, re.I): ih.append('YOL satirinda giris kenari yok: ' + t[:80])
    if not re.search(r'kale|köprü|avlu|mabed|kapı', t, re.I): ih.append('YOL satirinda kaleye varis yok: ' + t[:80])
    en = V.get('yol_en', S.get('yol_en', ''))
    if not re.search(r'enter', en, re.I) or not re.search(r'castle|courtyard|bridge|keep|gate|temple', en, re.I) or TASARIM_NOTU.search(en): ih.append('yol_en: giris (enter) + castle sart, tasarim notu olamaz')
    return ih
TR_FIG = re.compile(r'(haydut|asker|köylü|adam|insan|yığılıyor|yığılan|yürüyor|yürüyen|savaşçı|okçu|işçi|madenci|zırhlı|ordu\b|sürü|goblin|kurt|şef|canavar|yaratık|kuzgun sürü)\w*(?!\s*(bayrak|iz|işaret|totem|direk|tüy|sancak|kazık))', re.I)
def oku_kontrol(oku):
    """N222: OKU metninde (1) ardisik tekrarli ifade, (2) TR figur sozcugu (G9b: nesne, iz, isik, duman, sancak, siluet); [(tur, parca)]"""
    sor = [('TEKRAR', m.group(0)) for m in re.finditer(r'(\([^)]{3,60}\))(?:\s*\1)+', oku)] + [('TEKRAR', m.group(0)) for m in re.finditer(r'\b(\w[\w ,]{8,60}?)(?: \1){1,}', oku)]
    for ln in oku.splitlines():
        if ln.startswith(('HİKÂYE:', 'ODAK:', 'YOL:')):
            for m in TR_FIG.finditer(ln):
                son = ln[m.end():m.end() + 12].lower()
                if not re.match(r'\s*(bayrak|iz|işaret|totem|direk|tüy|sancak|kazık)', son): sor.append(('FIGUR', ln[max(0, m.start() - 20):m.end() + 20]))
    return sor
def onayli_resim(h):
    """N227: yerel gelen/ klasorleri + origin/paket11c1-gelen agacinda harita<NN>_tam*.png var mi (varsa ilk eslesme adi)"""
    pat = re.compile(rf'harita{h:02d}_tam[^/]*\.png$')
    for kd in (os.path.join(KOK, 'gelen'), os.path.join(CIKTI, 'gelen')):
        if os.path.isdir(kd):
            for f in os.listdir(kd):
                if pat.match(f): return f
    import subprocess
    for ref in ('origin/paket11c1-gelen', 'FETCH_HEAD'):
        try:
            o = subprocess.run(['git', 'ls-tree', '-r', '--name-only', ref], cwd=KOK, capture_output=True, text=True, timeout=30).stdout
        except Exception: continue
        for ln in o.splitlines():
            if '/gelen/' in ln and pat.search(ln): return ref + ':' + ln.rsplit('/', 1)[1]
        if o: break
    return None
def zip_yap(ad, video_zip=False):
    """N209: kullaniciya gidecek ZIP'i TAMAMEN uretir -> teslim/<ad>.zip (video: teslim/<ad>_video.zip). Dosya adlari alfasayisal."""
    import zipfile
    m = re.match(r's(\d+)_(tam|donus)$', ad); h = int(m.group(1)); tur = m.group(2); kl = os.path.join(CIKTI, ad); S, V, kat = spec_yukle(h, tur)
    # N281 (5) KAPI: N280 sayfasi (isi haritasi + isaretler + SAHNE OKUMASI) uretilip inceleyen onaylamadan ZIP cikmaz
    n280 = os.path.join(KOK, 'notlar', 'inceleme', 'n280'); onay = os.path.join(n280, 'n280_onay.json')
    try: ok = os.path.exists(os.path.join(n280, f'{ad}.jpg')) and bool(json.load(open(onay, encoding='utf-8')).get(ad))
    except Exception: ok = False
    if not ok: print(f'ZIP DURDU (N281): notlar/inceleme/n280/{ad}.jpg ve n280_onay.json ({{"{ad}": true}}) yok; N280 sayfasi inceleyen onayi olmadan ZIP uretilmez'); return None
    os.makedirs(os.path.join(KOK, 'teslim'), exist_ok=True)
    if video_zip:
        video(h, tur); hedef = os.path.join(KOK, 'teslim', f'{ad}_video.zip')
        oku = f'VIDEO PAKETI {ad}\n\nTR: 1) Onayli harita resmini baslangic karesi olarak yukle (bu zipte yok: onayli resim). 2) 2_video_maske.png: SIYAH = durgan (yol, plakalar, kale avlusu), BEYAZ = hareket edebilir. 3) 3_video_istemi.md icindeki ingilizce istemi yapistir.\nKontrol: 8 sn dongu, ilk kare = son kare, sabit kamera, yeni nesne yok, yol/plaka/avlu kipirdamaz; 21:9 tuval: yan seritler manzara.\n'
        with zipfile.ZipFile(hedef, 'w', zipfile.ZIP_DEFLATED) as z:
            z.write(os.path.join(kl, 'video_maske_1536.png'), '2_video_maske.png'); z.write(os.path.join(kl, 'video_istem.md'), '3_video_istemi.md'); z.writestr(f'OKU_{ad}_video.txt', oku)
        print('ZIP HAZIR:', hedef); return hedef
    ist = open(os.path.join(kl, 'istem.md'), encoding='utf-8').read()
    en = ist[ist.index('## PROMPT (English)') + len('## PROMPT (English)'):ist.index('## İstem (Türkçe özet)')] if '## PROMPT (English)' in ist else ist
    en = '\n'.join(re.sub(r'^> ?', '', ln) for ln in en.strip().splitlines()).strip()
    ilk = None
    if tur == 'donus':   # N211: dönüş ZIP'i ilk ziyaret resmi (onaylı, gelen/haritaNN_tam.png) olmadan ÜRETİLMEZ
        for kd in (os.path.join(KOK, 'gelen'), os.path.join(KOK, 'notlar', 'inceleme', 'paket11', 'gelen')):
            for nm in (f'harita{h:02d}_tam_genis_hizali.png', f'harita{h:02d}_tam_genis.png', f'harita{h:02d}_tam_v3.png', f'harita{h:02d}_tam_v2.png', f'harita{h:02d}_tam.png'):   # N213: 21:9 genisletilmis ilk ziyaret resmi (hizali > ham genis > eski)
                if os.path.exists(os.path.join(kd, nm)): ilk = os.path.join(kd, nm); break
            if ilk: break
        if not ilk: print(f'UYARI: {ad} ZIP URETILMEDI: ilk ziyaret resmi gelen/harita{h:02d}_tam.png yok (onayli tam resim gelince tekrar calistir)'); return None
    if tur == 'tam':   # N227: gelen/'de onayli resmi olan haritanin krokisi BIR DAHA uretilmez
        ov = onayli_resim(h); assert not ov, f'N227: harita{h:02d}_tam icin onayli resim var ({ov}): kroki/ZIP uretilmez'
    cl = celiski(S, V); assert not cl, 'CELISKI: ' + ' | '.join(f'<{a}> <-> <{b}>' for a, b in cl)
    assert DETAY in en, 'N218 detay yogunlugu cumlesi istemde yok: paketi yeniden uret'
    assert G9C in en, 'G9c (giris kenara) cumlesi istemde yok: paketi yeniden uret (harita_paket.py <ad>)'
    bg = json.load(open(os.path.join(kl, 'olcum.json'), encoding='utf-8')).get('bant_guvenli'); assert bg and bg['uygun'], f'BANT-GUVENLI (N255): menu bandi disinda plaka/kule var ya da olcum yok: {bg}'
    gh = json.load(open(os.path.join(kl, 'olcum.json'), encoding='utf-8')).get('g8h'); assert gh and gh['uygun'], f'G8h (N248): kollar/bacaklar arasi bos yuva yeri var ya da olcum yok: {gh} (yuva ekle ya da spec g8h_engel)'
    kk_ = json.load(open(os.path.join(kl, 'olcum.json'), encoding='utf-8')).get('kule_komsu'); assert kk_ and kk_['uygun'], f'N249 kule ust uste (dikey komsu < {KULE_DY0:g} birim (dx=0)): {kk_} (yuva araligini ac ya da spec kule_komsu_muaf)'
    oj = json.load(open(os.path.join(kl, 'olcum.json'), encoding='utf-8'))['on_olum']; assert oj.get('j_giris_kenar_tamam'), f'G9c: yol ucu tuval kenarina > 8 px: {oj.get("j_giris_kenar_px")} (paketi yeniden uret)'
    assert G9B in en, 'G9b cumlesi istemde yok: paketi yeniden uret (harita_paket.py <ad>)'
    ad_tr, ad_en = yer_adlari(h, tur)
    yol_cumle = yol_satiri(S, V); yk = yol_satiri_kontrol(S, V, yollar(S, V)); assert not yk, 'YOL SATIRI (N245): ' + ' | '.join(yk)
    kt = kose_tutarli(S, V, yollar(S, V)); assert not kt, 'KOSE METNI TUTARSIZ (N245): ' + ' | '.join(kt)
    gen = 'ilk ziyaret' if tur == 'tam' else 'dönüş'
    dosya_adi = f'harita{h:02d}_{tur}.png'
    dosyalar = [('kroki_1536_arazi.png', '1_tasarim_kilavuzu.png'), ('kale_referans.png', '2_kale.png'), ('stil_plaka_yol_s8t.jpg', '3_plaka_ve_yol_stili.jpg'), ('atmosfer_1536.jpg', '4_atmosfer.jpg')]
    if ilk: dosyalar.append((ilk, '5_ilk_ziyaret_resmi.png'))
    assert os.path.exists(os.path.join(CIKTI, 'detay_referansi.jpg')), 'N218: detay_referansi.jpg yok, ZIP uretilmez'
    dosyalar.append((os.path.join(CIKTI, 'detay_referansi.jpg'), f'{len(dosyalar) + 1}_detay_referansi.jpg'))   # N218
    ilk_not = (f'\n   5. dosya = {os.path.basename(ilk)}: ilk ziyaretin onaylı resmi' + (' (21:9 genişletilmiş, HAM: hizalı sürüm değil; kroki 21:9 tuvalle aynı ölçekte, orta %80 özgün resim)' if 'genis' in os.path.basename(ilk) and 'hizali' not in os.path.basename(ilk) else '') + '; dönüşte arazi, yol ve plaka yerleri AYNI kalır, yalnız an/olay değişir.' if ilk else '')
    sira = '\n'.join(f'   {b.split("_")[0]}) {b}' for _, b in dosyalar)
    oku = f"""HARİTA {h} — {ad_tr.replace('i', 'İ').upper()} ({ad_en})

HİKÂYE: {V['tek_cumle_tr']}
ODAK: {V['odak_tr']}
YOL: {yol_cumle}

ADIMLAR
1) Yeni bir sohbet aç.
2) Bu klasördeki dosyaları numara sırasıyla yükle:
{sira}{ilk_not}
   (Son dosya = detay_referansi.jpg: yalnız DETAY YOĞUNLUĞU örneğidir; içeriğini, mevsimini, renklerini kopyalama.)
3) En alttaki İSTEM metnini yapıştır ve gönder.
4) Resim oranı 3:2, çıktı 1536x1024 (ya da daha büyük 3:2). Kılavuzdaki taralı yan şeritler 21:9 ekran içindir: orada yalnız manzara devam eder; plaka/kale olmaz, yol ise resmin kenarına dek sürer.

KONTROL (resim gelince bak)
- Kale resme boyanmadı mı? (oyun çizer; kalenin altındaki zemin sakin olmalı)
- Yol ve plakalar kılavuzdaki orta bantta mı?
- Yol kaleye sol-alttan, köprünün ayağından mı varıyor?
- Her yol resmin kenarına değiyor mu? (yol tarlanın ortasında başlamamalı; kılavuzdaki yol kenara dek uzar)
- Odak sahne var mı, en parlak ve okunur mu?

DOSYA ADI: resmi {dosya_adi} olarak kaydet.

İSTEM (İngilizce, olduğu gibi yapıştır)

{en}
"""
    yt = yol_tutarli(S, V, yollar(S, V), yol_cumle); assert not yt, 'YOL TUTARSIZ: ' + str(yt)
    gt = giris_metin_tutarli(S, V, yollar(S, V)); assert not gt, 'GIRIS KENARI METIN TUTARSIZ (N243): ' + ' | '.join(gt)
    ok_ = oku_kontrol(oku); assert not ok_, 'OKU HATASI: ' + str(ok_)
    hedef = os.path.join(KOK, 'teslim', f'{ad}.zip')
    with zipfile.ZipFile(hedef, 'w', zipfile.ZIP_DEFLATED) as z:
        for a_, b_ in dosyalar:
            if a_ == ilk or os.path.isabs(a_): z.write(a_, b_)
            else: z.write(os.path.join(kl, a_), b_)
        z.writestr(f'OKU_{ad}.txt', oku)
    print('ZIP HAZIR:', hedef, os.path.getsize(hedef) // 1024, 'KB'); return hedef

def sefer_bolumleri(h, tur):
    return {1: [1], 2: [2], 3: [5], 4: [6], 5: [9], 6: [10], 7: [13], 8: [14], 9: [17], 10: [18], 11: [21], 12: [22], 13: [25], 14: [26], 15: [29], 16: [30]}[h] if tur == 'tam' else {1: [3, 4], 2: [3, 4], 3: [7, 8], 4: [7, 8], 5: [11, 12], 6: [11, 12], 7: [15], 8: [16], 9: [19, 20], 10: [19, 20], 11: [23, 24], 12: [23, 24], 13: [27, 28], 14: [27, 28], 15: [31], 16: [32]}[h]

def uret(ad, olc_only=False, zorla=False):
    t0 = time.time(); m = re.match(r's(\d+)_(tam|donus)$', ad); h = int(m.group(1)); tur = m.group(2)
    S, V, kat = spec_yukle(h, tur); yol0 = yollar(S, V); yol = uzat(yol0); kb, avlu = kale_kutu(S)
    ozel = bool(V.get('kollar') or V.get('kollar_ek')) and not S.get('yuva_birlesik')   # yuva_birlesik: tam+donus yollarinin BIRLESIMINE gore tek yuva takimi (ikisi icin de gecerli)   # G8e: dönüşe özel yol -> dönüşe özel yuva (tam yuvası/yolu DOKUNULMAZ)
    spots_dosya = os.path.join(TASARIM, f's{h}_donus_yuva.json' if tur == 'donus' and ozel else f's{h}_yuva.json')
    t1 = time.time()
    if os.path.exists(spots_dosya) and not S.get('yuva_yeniden'): spots = [tuple(s) for s in json.load(open(spots_dosya))]; nc = -1   # tam ve dönüş AYNI yuva: ilk üretim kilitlenir
    else:
        for tohum in range(7, 7 + S.get('yuva_tohum_say', 8)):   # yuva kalitesi (G8c gereksiz/pay) tutmazsa sonraki tohum
            spots, nc = yerlestir(S, V, kat, (dict(yol0, **yollar(S, S['donus'])) if S.get('yuva_birlesik') else yol0), kb, tohum); rr = olc(S, V, kat, yol, spots, kb, tur, h, yol0)
            if not any(('yuva' in x or 'G8c' in x) for x in rr['ihlal']): break
            print('yuva tohum', tohum, 'olmadi:', [x for x in rr['ihlal'] if 'yuva' in x or 'G8c' in x])
        json.dump(spots, open(spots_dosya, 'w'))
    t2 = time.time(); r = olc(S, V, kat, yol, spots, kb, tur, h, yol0); t3 = time.time()
    r['sure_sn'] = dict(yol_arazi=round(t1 - t0, 2), yuva_yerlestirme=round(t2 - t1, 2), olcum=round(t3 - t2, 2), aday_yuva=nc)
    print(ad, kroki_notu(r)); print('YOL:', json.dumps(r['kollar'], ensure_ascii=False)); print('YAKLASMA:', r['yaklasma']); print('YUVALAR:', spots)
    print('YAPILABILIRLIK:', json.dumps({k: v for k, v in r['yapilabilirlik'].items() if k.startswith(('1_ihlal', '2_', '8'))}, ensure_ascii=False))
    for k, v in r['yapilabilirlik']['3_guvenli_alan'].items(): print('  guvenli', k, v['ihlal'], {a: b['gorunen_yol'] for a, b in v['giris'].items()})
    print('G8e:', r.get('g8e')); print('IHLAL:', r['ihlal'] or 'yok')
    if olc_only: return r
    if r['ihlal'] and not zorla: print('IHLALLI: pakete girmez (--zorla ile yaz)'); return r
    kl = os.path.join(CIKTI, ad); os.makedirs(kl, exist_ok=True)
    kroki_ciz(S, V, kat, yol, spots, kb, avlu).save(os.path.join(kl, 'kroki_1536_arazi.png'))
    kroki_ciz(S, V, kat, yol, spots, kb, avlu, True).save(os.path.join(kl, 'kroki_aciklamali.png'))
    spr, sf = kale_sprite(V, KG(S)); spr.save(os.path.join(kl, 'kale_referans.png'))
    shutil.copy(os.path.join(CIKTI, '11c1c', 'stil_plaka_yol_s8t.jpg'), os.path.join(kl, 'stil_plaka_yol_s8t.jpg'))
    mevcut = os.path.join(KOK, 'assets', f'harita_stage{h}_{"donus" if tur == "donus" else "tam"}.webp')
    Image.open(mevcut).convert('RGB').resize((1536, 1024), Image.LANCZOS).save(os.path.join(kl, 'atmosfer_1536.jpg'), quality=88)
    ad_tr, ad_en = yer_adlari(h, tur); r['on_olum']['h_yer_adi'] = dict(oyun_donus_stage_N=[ad_tr, ad_en], spec_yer_en=V.get('yer_en'), tutarli=(not V.get('yer_en')) or V.get('yer_en') == ad_en)
    kolen = {k: v for k, v in S['kollar_en'].items()} if 'kollar_en' in S else {}
    onceki = '5. (isteğe bağlı) ' + ('aynı yerin ONAYLI ilk ziyaret resmi: aynı arazi, yalnız mevsim/zaman/olay değişir.\n' if tur == 'donus' else 'yok (bu ilk ziyaret; dönüş haritası bu resmi referans alacak).\n')
    V = dict(V, yer_en=V.get('yer_en') or ad_en)
    open(os.path.join(kl, 'istem.md'), 'w', encoding='utf-8').write(istem_en(S, V, kat, h, tur, ad_en, V.get('yol_en', S['yol_en']), len(spots), onceki))
    open(os.path.join(kl, 'OKU.md'), 'w', encoding='utf-8').write(oku_tr(S, V, h, tur, ad_tr, r, sf))
    json.dump(dict(yol={k: [[round(x, 1), round(y, 1)] for x, y in c] for k, c in yol.items()}, yuvalar=spots, ankraj=S['ankraj'], kale=KG(S), kale_sprite=sf, tuval=TUVAL), open(os.path.join(kl, 'duzen.json'), 'w'), ensure_ascii=False)
    json.dump(r, open(os.path.join(kl, 'olcum.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for b in sefer_bolumleri(h, tur):
        json.dump({str(b): [[[round(x), round(y)] for x, y in c] for c in yol.values()]}, open(os.path.join(kl, f'yol_{b}.json'), 'w'))
        json.dump({str(b): [list(s) for s in spots]}, open(os.path.join(kl, f'yuva_{b}.json'), 'w'))
    print('YAZILDI:', kl, f'({round(time.time() - t0, 1)} sn)'); return r

if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--kontrol' in sys.argv:   # N245: tum spec'lerde yol_satiri/kose/giris-metin assert'leri (ZIP uretmez)
        kt = 0
        for h in range(1, 17):
            for tur in ('tam', 'donus'):
                S, V, kat = spec_yukle(h, tur); y = yollar(S, V); ih = yol_satiri_kontrol(S, V, y) + kose_tutarli(S, V, y) + giris_metin_tutarli(S, V, y)
                print(f's{h}_{tur}', 'OK' if not ih else ih); kt += bool(ih)
        sys.exit(1 if kt else 0)
    if '--bant-resim' in sys.argv:   # N256/N257: resimden cikan plaka y'leri icin bant kapisi: --bant-resim <harita_adi> <yuva.json>
        i = sys.argv.index('--bant-resim'); ad_, f_ = sys.argv[i + 1], sys.argv[i + 2]
        tT = float(sys.argv[sys.argv.index('--T') + 1]) if '--T' in sys.argv else None; tp = float(sys.argv[sys.argv.index('--pay') + 1]) if '--pay' in sys.argv else None
        sp = [tuple(q) for q in json.load(open(f_))]; b = bant_guvenli(sp, tT, tp)
        for k, v in b['oran'].items(): print(ad_, k, 'SERT',  'UYGUN' if v['uygun'] else f"IHLAL asan {v['asan_px']} px (en alt yuva {v['en_alt_yuva']} {v['en_alt_xy']}) yasak {[(q['yuva'], q['alan']) for q in v['yasak_alan']]}")
        sys.exit(0 if b['uygun'] else 1)
    if '--bant' in sys.argv:   # N260: SERT = T316 + pay 40 + yasak alanlar -> notlar/inceleme/bant_guvenli_32.md
        L = ['# Bant-guvenli taramasi (N260 KILIT: T=316 SERT, UYARI katmani yok)', '', 'Model (gercekle +-5 px): tepe = yuva y - 316, taban = yuva y, pay 40 px (toplam), acilis kamerasi UST hizali (en iyi y0). Mantiksal tuval 1080; MENU_UST 110, MENU_ALT 150; 21:9 (zoom 0,875) ve 19,5:9 (0,8125). Yasak alanlar (kaynak/oyun.js): kahraman portresi x10..296 y789..1072; buyu dugmeleri x301..775 y909..1067; dalga dugmesi (O-527..O-37) y928..1048; kule govdesi x+-60 + plaka x+-115. Hucre: dikey asim px ve/veya yasak alana binen yuva no [alan].', '', '| kaynak | harita | yuva | y aralik | 21:9 | 19,5:9 | durum |', '|---|---|---|---|---|---|---|']; n = {}
        def hu(v): return (f"{v['asan_px']} px" if v['asan_px'] else '') + (' ' if v['asan_px'] and v['yasak_alan'] else '') + (','.join(f"{q['yuva']}[{q['alan'][:5]}]" for q in v['yasak_alan']) if v['yasak_alan'] else '') or '-'
        def sat(kay, ad, sp):
            b = bant_guvenli(sp); o = b['oran']; ik = not b['uygun']
            c = n.setdefault(kay, [0, 0]); c[0] += 1; c[1] += ik
            L.append(f"| {kay} | {ad} | {len(sp)} | {b['ymin']}..{b['ymax']} | {hu(o['21:9'])} | {hu(o['19,5:9'])} | {'IHLAL' if ik else 'temiz'} |")
        for h in range(1, 17):
            for tur in ('tam', 'donus'):
                try:
                    S, V, kat = spec_yukle(h, tur); ozel = bool(V.get('kollar') or V.get('kollar_ek')) and not S.get('yuva_birlesik')
                    f = os.path.join(TASARIM, f's{h}_donus_yuva.json' if tur == 'donus' and ozel else f's{h}_yuva.json')
                    if os.path.exists(f): sat('kroki-spec', f's{h}_{tur}', [tuple(q) for q in json.load(open(f))])
                except Exception as e: L.append(f'| kroki-spec | s{h}_{tur} | HATA {e!r} |'[:140])
        ek = [x for x in sys.argv[sys.argv.index('--bant') + 1:] if x.endswith('.json')]
        if ek:
            for k, sp in json.load(open(ek[0], encoding='utf-8')).items(): sat('ONAYLI TABLO (oyun, bilgi)', k, [tuple(q) for q in sp])
        L.append('')
        for kay, (m, k) in n.items(): L.append(f'- {kay}: {m} takim; SERT ihlalli {k}')
        open(os.path.join(KOK, 'notlar', 'inceleme', 'bant_guvenli_32.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L[-4:])); sys.exit(0)
    if '--n249' in sys.argv:   # N249: tum yuva duzenlerinde kule-ust-uste taramasi. kullanim: --n249 [tablo_yuvalar.json (oyundaki onayli TABLO)] [--md cikti.md]
        tj = [x for x in sys.argv[sys.argv.index('--n249') + 1:] if x.endswith('.json')]; sat = []
        if tj:
            for k, sp in json.load(open(tj[0], encoding='utf-8')).items(): sat.append(('ONAYLI (oyunda TABLO)', k, [tuple(q) for q in sp], {}))
        for h in range(1, 17):
            for tur in ('tam', 'donus'):
                try:
                    S, V, kat = spec_yukle(h, tur); y0 = yollar(S, V)
                    ozel = bool(V.get('kollar') or V.get('kollar_ek')) and not S.get('yuva_birlesik')
                    f = os.path.join(TASARIM, f's{h}_donus_yuva.json' if tur == 'donus' and ozel else f's{h}_yuva.json')
                    if os.path.exists(f): sat.append(('TASARIM/BEKLEYEN (harita_tasarim)', f'harita_stage{h}_{tur}', [tuple(q) for q in json.load(open(f))], S))
                except Exception as e: print(f's{h}_{tur}', 'HATA', repr(e)[:100])
        kt = 0
        for kaynak, ad, sp, S in sat:
            g = kule_komsu_olc(sp, S); kt += not g['uygun']
            print(kaynak, ad, 'yuva', len(sp), 'UYGUN' if g['uygun'] else f"IHLAL {len(g['ihlal'])} cift", [(q['a'], q['b'], q['dx'], q['dy'], q['gereken_dy']) for q in g['ihlal']][:6], f"| uyari(gorunurluk) {len(g['uyari_gorunurluk'])} cift, tepe_tasma {[q['yuva'] for q in g['tepe_tasma']]}")
        sys.exit(1 if kt else 0)
    if '--avlu' in sys.argv:   # N270(7) G10b: tum spec'lerde avlu/kapi taramasi -> notlar/inceleme/n258/kroki_avlu_listesi.md (ZIP uretmez)
        sat = ['# G10b kroki avlu listesi (otomatik: `harita_paket.py --avlu`)', '', f'Avlu ic genisligi = kale_g/{AVLU_DOLULUK} (ayak izi %{AVLU_DOLULUK*100:.1f}); kapi agzi tol {AVLU_KAPI_TOL_PX:.0f} px (= {AVLU_KAPI_TOL_PX / KT0:.0f} birim); E cercevesi: kapali/acik ikisi de.', '',
               '| set | ankraj | kapi (yon) | yol ucu -> kapi px | tuval | E | yol uzunlugu degisir? |', '|---|---|---|---|---|---|---|']
        for h in range(1, 17):
            for tur in ('tam', 'donus'):
                try:
                    S, V, kat = spec_yukle(h, tur); y0 = yollar(S, V)
                    if not y0: continue
                    r0 = avlu_olc(S, y0, False); r1 = avlu_olc(S, y0, True); av = r0['avlu']
                    ux = '; '.join(f"{k}:{v['mesafe_px']}" for k, v in r0['yollar'].items())
                    kb, _ = kale_kutu(S); mx = max(v['mesafe_px'] for v in r0['yollar'].values())
                    degisir = f'EVET: yol ~{round(mx / KT0)} birim kisalir (uc ankrajdan kapiya)' if mx > AVLU_KAPI_TOL_PX else 'hayir'
                    sat.append(f"| s{h}_{tur} | {S['ankraj']} | ({round(av['kapi'][0])},{round(av['kapi'][1])}) {av['yon']} | {ux} | {'ok' if not any('disinda' in x for x in r0['ihlal']) else 'IHLAL'} | {'ok' if not any('disinda' in x for x in r1['ihlal']) else 'IHLAL'} | {degisir} |")
                except Exception as e: sat.append(f's{h}_{tur} | HATA {repr(e)[:80]}')
        open(os.path.join(KOK, 'notlar', 'inceleme', 'n258', 'kroki_avlu_listesi.md'), 'w', encoding='utf8').write('\n'.join(sat) + '\n'); print('\n'.join(sat)); sys.exit(0)
    if '--g8h' in sys.argv:   # N248: tum spec'lerde G8h taramasi (mevcut yuva dosyalariyla)
        for h in range(1, 17):
            for tur in ('tam', 'donus'):
                try:
                    S, V, kat = spec_yukle(h, tur); y0 = yollar(S, V); kb, _ = kale_kutu(S)
                    ozel = bool(V.get('kollar') or V.get('kollar_ek')) and not S.get('yuva_birlesik')
                    f = os.path.join(TASARIM, f's{h}_donus_yuva.json' if tur == 'donus' and ozel else f's{h}_yuva.json')
                    if not os.path.exists(f): print(f's{h}_{tur}', 'yuva dosyasi yok'); continue
                    sp = [tuple(q) for q in json.load(open(f))]; g = g8h_olc(S, V, kat, y0, sp, kb)
                    print(f's{h}_{tur}', 'kol', len(y0), 'yuva', len(sp), 'UYGUN' if g['uygun'] else 'IHLAL', g.get('bos_yer_sayisi', ''), g.get('bos_yer_ornek', ''), 'muaf' if g.get('muaf') else '')
                except Exception as e: print(f's{h}_{tur}', 'HATA', repr(e)[:100])
        sys.exit(0)
    elif '--zip' in sys.argv or '--video-zip' in sys.argv:
        for ad in a: zip_yap(ad, '--video-zip' in sys.argv)
    elif '--video' in sys.argv:
        for ad in a: m = re.match(r's(\d+)_(tam|donus)$', ad); video(int(m.group(1)), m.group(2))
    else:
        for ad in a: uret(ad, '--olc' in sys.argv, '--zorla' in sys.argv)
