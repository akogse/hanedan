# N184: 34 savaş haritasının (16 tam + 16 dönüş + Kızıl Ay + Sonsuz) görsel/yerleşim denetimi. SADECE python + PIL + numpy + cv2 (tarayıcı açmaz, hafif).
# Kullanım: python -E araclar/harita_denetim.py [--yaz]   ölçer, tabloyu yazdırır; --yaz: notlar/inceleme/harita_denetim.md + harita_denetim_olcum.json
#           python -E araclar/harita_denetim.py --mandal  mandalı ölçüme göre (yalnız AZALAN) indirir; artışta hata verir
#           python -E araclar/harita_denetim.py --mandal --yeniden "gerekçe"  BİLİNÇLİ kalibrasyon: sayı artsa da yazar, gerekçeyi mandalın 'gecmis'ine kaydeder
#           python -E araclar/harita_denetim.py --ciz ANAHTAR [klasör]  yol hattı + plaka yerleri bindirilmiş kontrol görseli
# Ölçüler (her harita; tam ve dönüş ayrı sayılır):
#   ayna      yol çevresinde dikey/yatay ayna ekseni boyunca iki yakanın yüksek-geçiren NCC'si (kaleydoskop dikişi; doğal doku ~0-0,35)
#   tekrar    yol çevresindeki 64 px'lik doku parçalarının aynı görselde başka yerde birebir (ya da aynalı) kopyası (NCC)
#   sertlik   yol kenarında en dik geçişin profil aralığına oranı (piksel başına; sert kesik kenar = yüksek)
#   dokusuz   yol içi doku enerjisi / çevre zemin doku enerjisi (düz şerit = düşük)
#   plaka     plaka ile çevresindeki zemin arası WCAG karşıtlık oranı (en kötü yuva), <3:1 kırmızı
#   yol_sonu  boyalı yolun son çeyreğindeki karşıtlık / yolun geri kalanı (eriyip bitiyor = düşük) ve ankraj-bit uzaklığı
#   (N209) --tuval 21x9: dunya->resim donusumu 21:9 tuvale gore (resim 2880x1920 birim kapsar; varsayilan 3x2 = eski, davranis ayni)
#   kenar     4:3, 16:9, 19,5:9, 21:9 için açılış ölçeğinde yan düz şerit (px) ve oyun alanının görüş kenarına payı (% genişlik)
import json, os, re, sys, math, hashlib
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tablo_yerlesim as TY
import harita_genislet as HG

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OLCUM = os.path.join(KOK, 'araclar', 'harita_denetim_olcum.json')
MANDAL = os.path.join(KOK, 'araclar', 'harita_denetim_mandal.json')
RAPOR = os.path.join(KOK, 'notlar', 'inceleme', 'harita_denetim.md')
S = 768 / 3072.0                 # çalışma ölçeği: doku pikseli -> 768x512
K_DK = 3072 / 2304.0             # dünya birimi -> doku pikseli (1,3333)
GY = -240                        # tablo görselinin dünya y başlangıcı (G.y)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import tuval as _TU
TUVAL = _TU.T32                  # N209: --tuval 21x9 ile TUVAL = _TU.T219 (varsayılan eski 3:2: davranış değişmez); dpx/plaka_olc/ciz buna bakar
# eşikler (n184 kalibrasyonu: tam haritalar iyi sayıldı, eşik onların en kötüsünün üstünde; ayrıntı harita_denetim.md)
ESIK = {'ayna': 0.55, 'tekrar': 0.70, 'sertlik': 0.28, 'dokusuz': 0.95, 'plaka': 3.0, 'yol_sonu': 0.60, 'uyum_alt': 0.25, 'uyum_ust': 1.10, 'simetri': 0.22, 'ankraj_bit': 60.0, 'yan_px': 0.5, 'alan_pay': -2.0}
BULGU_AD = {'ayna': 'ayna/tekrar dikişi', 'sertlik': 'sert kesik yol kenarı', 'dokusuz': 'düz dokusuz yol', 'yapistirma': 'yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji)', 'plaka': 'plaka-zemin karşıtlığı <3:1',
            'yol_sonu': 'yol kale önüne boyalı bağlanmıyor (eriyor)', 'kenar': 'yan ara zemin / oyun alanı görüş dışı'}
HAVA = {1: 'gece', 2: 'firtina', 3: 'kis', 4: 'gece', 5: 'firtina', 6: 'kis', 7: 'gece', 8: 'firtina', 9: 'gece', 10: 'kis', 11: 'firtina', 12: 'kis', 13: 'gece', 14: 'firtina', 15: 'gece', 16: 'firtina'}
TINT = {'gece': 9478336, 'kis': 14214384, 'firtina': 10135712}

def oyun_metni(): return open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()

def veri():
    """TABLO'dan harita verisi: yol, yuva, kale, ankraj, alan, kaleHava + görsel adı"""
    s = oyun_metni(); t = TY.tablo_oku(s); g = HG.tablolar()
    i = s.index('var TABLO = {'); blk = s[i:s.index('var TABLO_VIDEO', i)]
    out = {}
    for k, d in t.items():
        seg = blk[blk.index('\n  ' + k + ': {'):]; seg = seg[:seg.index('\n  },') + 5]
        a = re.search(r'ankraj: b\((-?\d+), (-?\d+)\)', seg); kh = re.search(r'kaleHava: (?:"(\w+)"|(null|!1|false))', seg)
        d = dict(d); d['ankraj'] = (int(a.group(1)), int(a.group(2))) if a else None
        gk = g.get(k) or dict(alan=None, sw=1536, ex=0)   # N250: kol-video dalinda bazi donus anahtarlari genislet tablosunda yok
        d['alan'] = gk['alan'] or [-100, 1300]; d['sw'] = gk['sw']; d['ex'] = gk['ex']
        h = re.match(r'harita_stage(\d+)_(tam|donus)', k)
        d['tur'] = 'donus' if h and h.group(2) == 'donus' else 'tam'
        d['no'] = int(h.group(1)) if h else (0 if 'kizilay' in k else 99)
        d['kaleHava'] = (kh.group(1) if kh and kh.group(1) else None) if kh else (HAVA.get(d['no']) if d['tur'] == 'donus' else None)
        out[k] = d
    return out

def dosyalar(img):
    """gorseli olusturan dosyalar: tek dosya ya da (N269) parcali tuvalin parcalari, soldan saga"""
    if os.path.exists(os.path.join(KOK, 'assets', img + '.webp')): return [img]
    for t in HG.tablolar().values():
        if t['img'] == img and t['parcalar']: return t['parcalar']
    return [img]

def yukle(img, boy=768):
    # N385: parcalar birlestirilir; genis tuvalde olcum alani (dunya 2304x1536) resmin (ex, ey) kosesinden baslayan sw x sh bolumudur
    ims = [Image.open(os.path.join(KOK, 'assets', f + '.webp')).convert('RGB') for f in dosyalar(img)]
    im = ims[0]
    if len(ims) > 1:
        im = Image.new('RGB', (sum(i.width for i in ims), ims[0].height)); x = 0
        for i in ims: im.paste(i, (x, 0)); x += i.width
    t = next((t for t in HG.tablolar().values() if t['img'] == img), None)
    if t and (t['ex'] or t['ey']):
        yog = im.width / (t['sw'] + 2 * t['ex'])   # doku pikseli / mantiksal px
        w, h = round(t['sw'] * yog), round(t['sh'] * yog); x0, y0 = round(t['ex'] * yog), round(t['ey'] * yog)
        im = im.crop((x0, y0, x0 + w, y0 + h))
    return np.asarray(im.resize((boy, boy * im.height // im.width), Image.LANCZOS)).astype(np.float32)

def dpx(x, y, boy=768):
    """dünya -> çalışma pikseli"""
    return TUVAL.px(x, y, boy)

def yol_cizgisi(d, boy=768):
    """TABLO yolunu Catmull-Rom ile yoğunlaştırır; çalışma pikseli (görsel içine kırpılmış)"""
    out = []
    for p in d['paths']:
        pts = TY.catmull(p) if len(p) > 3 else p
        q = [dpx(x, y, boy) for x, y in pts]; out.append(q)
    return out

def yol_maskesi(cizgiler, shape, yaricap):
    m = np.zeros(shape[:2], np.uint8)
    for c in cizgiler:
        cv2.polylines(m, [np.array(c, np.int32).reshape(-1, 1, 2)], False, 255, int(2 * yaricap))
    return m > 0

def hp_gri(a):
    g = a.mean(2)
    return g - cv2.GaussianBlur(g, (0, 0), 4)

def ayna_olc(hp, yol_m, pen=32, ham=False):
    """dikey ve yatay ayna ekseni: eksen boyunca yol üstündeki bantlarda iki yakanın NCC'sinin medyanı (en çok). Doku olmayan bant atlanır."""
    en = (0.0, None)
    for yon in (0, 1):
        h = hp if yon == 0 else hp.T; m = yol_m if yon == 0 else yol_m.T
        Hh, Ww = h.shape; sc = np.zeros((Ww,)); sayi = np.zeros((Ww,)); lst = [[] for _ in range(Ww)]
        for r in range(0, Hh - pen, 16):
            band = h[r:r + pen]; win = np.lib.stride_tricks.sliding_window_view(band, pen, axis=1)  # (pen, Ww-pen+1, pen)
            win = np.transpose(win, (1, 0, 2))  # (n, pen, pen)
            n = win.shape[0]
            for c in range(pen, n):
                # eksen c'de: sol yaka başlangıcı c-pen, sağ yaka c
                if not ham and not m[r + pen // 2, c]: continue
                L = win[c - pen][:, ::-1]; R = win[c]
                sl = math.sqrt(float((L * L).sum())); sr = math.sqrt(float((R * R).sum()))
                if sl < pen * 1.6 or sr < pen * 1.6: continue   # doku yok
                lst[c].append(float((L * R).sum()) / (sl * sr + 1e-6))
        for c in range(Ww):
            if len(lst[c]) >= 3:
                v = float(np.median(lst[c]))
                if v > en[0]: en = (v, (yon, c, len(lst[c])))
    return en

def tekrar_olc(hp, yol_c, pen=32):
    """yol üstü parçaların (pen x pen) görselde başka yerde aynı/aynalı kopyası; kendi çevresi (±2 pen) hariç"""
    hp32 = hp.astype(np.float32); en = 0.0; ay = 0.0
    for c in yol_c:
        pts = np.array(c); n = len(pts)
        for i in range(0, n, 24):
            x, y = int(pts[i][0]), int(pts[i][1])
            if x < pen or y < pen or x > hp.shape[1] - pen or y > hp.shape[0] - pen: continue
            t = hp32[y - pen // 2:y + pen // 2, x - pen // 2:x + pen // 2]
            if t.std() < 1.2: continue
            for v, tt in enumerate((t, t[:, ::-1], t[::-1, :])):
                r = cv2.matchTemplate(hp32, np.ascontiguousarray(tt), cv2.TM_CCOEFF_NORMED)
                y0, x0 = max(0, y - pen // 2 - 2 * pen), max(0, x - pen // 2 - 2 * pen)
                r[y0:y + 2 * pen, x0:x + 2 * pen] = -1
                m = float(r.max())
                if v == 0: en = max(en, m)
                else: ay = max(ay, m)
    return en, ay

def profil_olc(gri, cizgiler, ymask_dis, yar=26):
    """yol kenar sertliği + yol içi/çevre doku + yol sonu karşıtlığı. gri: parlaklık; profiller normal boyunca"""
    g = cv2.GaussianBlur(gri, (0, 0), 0.8); H, W = g.shape
    sert = []; ic = []; dis = []; kont = []   # kont: (s, karşıtlık)
    hpg = gri - cv2.GaussianBlur(gri, (0, 0), 4)
    for c in cizgiler:
        P = np.array(c, np.float32); n = len(P)
        if n < 3: continue
        for i in range(2, n - 2, 2):
            t = P[min(n - 1, i + 2)] - P[i - 2]; ln = np.hypot(*t)
            if ln < 1e-3: continue
            nx, ny = -t[1] / ln, t[0] / ln
            off = np.arange(-yar, yar + 1, 1.0)
            xs = P[i][0] + nx * off; ys = P[i][1] + ny * off
            if xs.min() < 0 or ys.min() < 0 or xs.max() >= W - 1 or ys.max() >= H - 1: continue
            pr = cv2.remap(g, xs.reshape(1, -1).astype(np.float32), ys.reshape(1, -1).astype(np.float32), cv2.INTER_LINEAR)[0]
            ph = cv2.remap(hpg, xs.reshape(1, -1).astype(np.float32), ys.reshape(1, -1).astype(np.float32), cv2.INTER_LINEAR)[0]
            rng = float(pr.max() - pr.min())
            kont.append((i / n, float(np.percentile(pr[yar - 6:yar + 7], 50) - np.percentile(np.r_[pr[:8], pr[-8:]], 50))))
            if rng < 6: continue
            d1 = np.abs(np.diff(pr)); sert.append(float(d1.max()) / rng)
            ic.append(float(np.std(ph[yar - 5:yar + 6]))); dis.append(float(np.std(np.r_[ph[:10], ph[-10:]])))
    sertlik = float(np.median(sert)) if sert else 0.0
    dok = float(np.median(ic)) / (float(np.median(dis)) + 1e-6) if ic else 1.0
    if kont:
        k = np.array(kont); ab = np.abs(k[:, 1]); son = ab[k[:, 0] > 0.75]; ort = ab[k[:, 0] <= 0.75]
        ys = float(np.median(son) / (np.median(ort) + 1e-6)) if len(son) and len(ort) else 1.0
    else: ys = 1.0
    return sertlik, dok, ys

def _dog(g, a, b): return cv2.GaussianBlur(g, (0, 0), a) - cv2.GaussianBlur(g, (0, 0), b)

def _ac(img, cz, yar=70):
    """yolu düzleştirir: her yol noktasında normal boyunca (-yar..yar) örnek; satırlar yol boyunca"""
    out = []
    for c in cz:
        P = np.array(c, np.float32)
        if len(P) < 3: continue
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; ss = np.arange(0, d[-1], 1.0)
        x = np.interp(ss, d, P[:, 0]); y = np.interp(ss, d, P[:, 1]); tx = np.gradient(x); ty = np.gradient(y); ln = np.hypot(tx, ty) + 1e-6
        off = np.arange(-yar, yar + 1)
        X = (x[:, None] + (-ty / ln)[:, None] * off[None]).astype(np.float32); Y = (y[:, None] + (tx / ln)[:, None] * off[None]).astype(np.float32)
        out.append(cv2.remap(img, X, Y, cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=np.nan))
    return np.concatenate(out, 0)

def doku_uyum(d):
    """N186 (göz bulgusuna göre): yol bandı ile yan zemin arasındaki ÇOK ÖLÇEKLİ (DoG, sigma 0,8-12,8 px @1536) doku enerjisi oranı (log). Gabor/DoG eşdeğeri.
    uyum_orta = 3,2-6,4 px ölçeği: düşük (<0,25) = yol çevresinden düz/bulanık/yapıştırma; çok yüksek (>1,1) = yol sahneden kopuk, aşırı karşıtlıklı kesik doku"""
    a = yukle(d['img'], 1536); cz = yol_cizgisi(d, 1536); g = a.mean(2)
    U = [_ac(_dog(g, x, y), cz) for x, y in ((.8, 1.6), (1.6, 3.2), (3.2, 6.4), (6.4, 12.8))]
    t = np.arange(-70, 71); ri = np.abs(t) <= 14; gi = np.abs(t) >= 45; en = []
    for M in U:
        r = M[:, ri]; q = M[:, gi]; r = r[~np.isnan(r)]; q = q[~np.isnan(q)]
        en.append(math.log((math.sqrt(float(np.mean(r ** 2))) + 1e-3) / (math.sqrt(float(np.mean(q ** 2))) + 1e-3)) if len(r) and len(q) else 0.0)
    return en

def simetri_olc(d, W=192):
    """N186: tüm sahnenin kaba (192 px) aynalı özdeşliği: eksen etrafında iki yarının NCC'si (haç/artı ya da kaleydoskop kompozisyonu)"""
    a = yukle(d['img'], W); g = cv2.resize(a.mean(2), (W, W * 2 // 3)); g = g - cv2.GaussianBlur(g, (0, 0), 3); en = 0.0
    for yon in (0, 1):
        G = g if yon == 0 else g.T; ww = G.shape[1]
        for c in range(int(ww * .3), int(ww * .7) + 1):
            n = min(c, ww - c)
            if n < ww * .25: continue
            L = G[:, c - n:c][:, ::-1]; R = G[:, c:c + n]; L = L - L.mean(); R = R - R.mean()
            en = max(en, float((L * R).sum() / np.sqrt((L * L).sum() * (R * R).sum() + 1e-6)))
    return en

def lin(c):
    c = np.asarray(c, np.float32) / 255.0
    return np.where(c <= 0.03928, c / 12.92, ((c + 0.055) / 1.055) ** 2.4)

def luma(rgb):
    l = lin(rgb); return 0.2126 * l[..., 0] + 0.7152 * l[..., 1] + 0.0722 * l[..., 2]

_PLK = {}
def plaka_doku(ad):
    if ad not in _PLK:
        im = np.asarray(Image.open(os.path.join(KOK, 'assets', ad + '.webp')).convert('RGBA')).astype(np.float32)
        _PLK[ad] = im
    return _PLK[ad]

def plaka_olc(a, d, boy=768):
    """her yuva: plaka (kule_zemin / kis, tint) parlaklığı ile çevre zemin halkası parlaklığı WCAG oranı. a: çalışma görseli (RGB)"""
    kh = d['kaleHava']; tx = plaka_doku('kule_zemin_kis' if kh == 'kis' else 'kule_zemin')
    al = tx[..., 3] > 128; rgb = tx[..., :3][al].mean(0)
    # dış kenar bandı (alfa kenarından içeri ~%7): plakanın koyu çerçevesi
    er = cv2.erode(al.astype(np.uint8), np.ones((15, 15), np.uint8)) > 0; kn = al & ~er; rim = tx[..., :3][kn].mean(0) if kn.sum() else rgb
    if kh in TINT:
        t = TINT[kh]; c = np.array([(t >> 16) & 255, (t >> 8) & 255, t & 255]) / 255.0; rgb = rgb * c; rim = rim * c
    Lp = float(luma(rgb)); Lr = float(luma(rim)); f = boy / TUVAL.w; H, W = a.shape[:2]; L = luma(a)
    oran = []
    for (x, y) in d['spots']:
        cx, cy = dpx(x, y + 24, boy)
        # çevre halkası: plaka elipsinin (230x106 dünya birimi) 1,15..1,5 katı
        rx, ry = 115 * f, 53 * f
        yy, xx = np.ogrid[:H, :W]
        e = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
        m = (e > 1.3 ** 2) & (e < 1.8 ** 2)
        if m.sum() < 30: continue
        Lg = float(L[m].mean())
        oran.append(max((max(Lp, Lg) + .05) / (min(Lp, Lg) + .05), (max(Lr, Lg) + .05) / (min(Lr, Lg) + .05)))
    return (min(oran), float(np.median(oran)), sum(1 for o in oran if o < ESIK['plaka']), len(oran)) if oran else (99, 99, 0, 0)

SIN = ('4x3_1024x768', '16x9_960x540', '844x390', '21x9_1000x430')
SIN_AD = {'4x3_1024x768': '4:3', '16x9_960x540': '16:9', '844x390': '19,5:9', '21x9_1000x430': '21:9'}

def kenar_olc(d):
    """her ekran sınıfı: yan düz şerit (px), oyun alanının görüş kenarına payı (% genişlik; eksi = görüş dışı), üst/alt kesik %"""
    out = {}
    xs = [q[0] - 115 for q in d['spots']] + [q[0] + 115 for q in d['spots']]
    for p in d['paths']:
        xs += [q[0] for q in p if 0 < q[0] < 2304 and d['alan'][0] - 80 <= q[1] <= d['alan'][1]]
    if d['ankraj']: xs += [d['ankraj'][0] + 120]
    xmin, xmax = min(xs), max(xs)
    for sn in SIN:
        r = HG.sinif_hesap(sn, d['alan'], d['ex']); z0 = r['z0']; W = r['W']
        yar = W / z0 / 2; sol = 1152 - yar; sag = 1152 + yar
        # görüş haritadan genişse kenar = harita kenarı; oyun alanı (yuvalar+yol+kale) bu aralığın içinde mi
        sol_pay = (xmin - max(sol, 0 - d['ex'] * 1.5)) * z0 / W; sag_pay = (min(sag, 2304 + d['ex'] * 1.5) - xmax) * z0 / W
        out[sn] = dict(yan_px=round(r['yan_px'], 1), pay=round(min(sol_pay, sag_pay) * 100, 1), kesik=round(r['kesik'] * 100, 1))
    return out

def yol_sonu_ankraj(d):
    """ankraj noktasının boyalı yol çizgisine ve yolun bitişine (paths[0][-2]) uzaklığı"""
    p = d['paths'][0]; bit = p[-2]; ank = d['ankraj'] or d['castle']
    yol = TY.catmull(p[:-1]) if len(p) > 3 else p[:-1]
    return round(min(math.dist(ank, q) for q in yol), 1), round(math.dist(ank, bit), 1)

def olc_hepsi(anahtarlar=None, log=print):
    V = veri(); sonuc = {}
    for k, d in V.items():
        if anahtarlar and k not in anahtarlar: continue
        try: a = yukle(d['img'])
        except FileNotFoundError: log(f"UYARI: eksik asset atlandi: {k} ({d['img']})"); continue   # N287: baska haritanin eksik asset'i tum denetimi dusurmesin
        gri = a.mean(2); cz = yol_cizgisi(d); ym = yol_maskesi(cz, a.shape, 28)
        hp = hp_gri(a)
        ay, ay_yer = ayna_olc(hp, ym); tk, tk_ayna = tekrar_olc(hp, cz)
        sert, dok, ys = profil_olc(gri, cz, None)
        pk = plaka_olc(a, d); uy = doku_uyum(d); sm = simetri_olc(d)
        yk, ab = yol_sonu_ankraj(d)
        sonuc[k] = dict(tur=d['tur'], no=d['no'], img=d['img'], ayna=round(ay, 3), ayna_yer=ay_yer, tekrar=round(tk, 3), tekrar_ayna=round(tk_ayna, 3),
                        sertlik=round(sert, 3), dokusuz=round(dok, 3), plaka_min=round(pk[0], 2), plaka_med=round(pk[1], 2), plaka_kotu=pk[2], plaka_n=pk[3],
                        yol_sonu=round(ys, 3), uyum=[round(x, 2) for x in uy], simetri=round(sm, 3), ankraj_yol=yk, ankraj_bit=ab, kenar=kenar_olc(d))
        log(k, {x: sonuc[k][x] for x in ('ayna', 'tekrar', 'sertlik', 'dokusuz', 'plaka_min', 'yol_sonu', 'ankraj_bit')})
    return sonuc

def bulgular(r):
    """tek harita ölçümü -> bulgu kodları"""
    b = []
    if r['ayna'] >= ESIK['ayna'] or r['tekrar_ayna'] >= ESIK['tekrar'] or r['simetri'] >= ESIK['simetri']: b.append('ayna')
    if r['uyum'][2] < ESIK['uyum_alt'] or r['uyum'][2] > ESIK['uyum_ust']: b.append('yapistirma')
    if r['sertlik'] >= ESIK['sertlik']: b.append('sertlik')
    if r['dokusuz'] <= ESIK['dokusuz']: b.append('dokusuz')
    if r['plaka_min'] < ESIK['plaka']: b.append('plaka')
    if r['yol_sonu'] <= ESIK['yol_sonu'] or r['ankraj_bit'] > ESIK['ankraj_bit']: b.append('yol_sonu')
    # 21:9 yalnız uyarı sütunu (HG.KAPI_SINIFLARI gibi); kapı 4:3, 16:9, 19,5:9
    if any(v['yan_px'] > ESIK['yan_px'] or v['pay'] < ESIK['alan_pay'] for s, v in r['kenar'].items() if s != '21x9_1000x430'): b.append('kenar')
    return b

def damga():
    """ölçümün bayatlığı: görsellerin boyutu+mtime yerine içerik özeti + TABLO bloğu + araç sürümü"""
    h = hashlib.sha1(); s = oyun_metni(); i = s.index('var TABLO = {'); h.update(s[i:s.index('var TABLO_VIDEO', i)].encode('utf-8'))
    for k, d in sorted(veri().items()):
        for f in dosyalar(d['img']):
            h.update(open(os.path.join(KOK, 'assets', f + '.webp'), 'rb').read())
    for f in ('kule_zemin', 'kule_zemin_kis'): h.update(open(os.path.join(KOK, 'assets', f + '.webp'), 'rb').read())
    h.update(json.dumps(ESIK, sort_keys=True).encode()); h.update(open(os.path.abspath(__file__), 'rb').read())
    return h.hexdigest()[:16]

def say(sonuc):
    c = {k: 0 for k in BULGU_AD}
    for r in sonuc.values():
        for b in bulgular(r): c[b] += 1
    return c

def rapor_yaz(sonuc):
    L = ['# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)', '',
         'Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.',
         'Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.', '']
    sy = say(sonuc)
    L += ['## Özet (bulgu veren harita sayısı)', '', '| bulgu | toplam | tam | dönüş |', '|---|---|---|---|']
    for k, ad in BULGU_AD.items():
        tm = sum(1 for r in sonuc.values() if r['tur'] == 'tam' and k in bulgular(r)); dn = sum(1 for r in sonuc.values() if r['tur'] == 'donus' and k in bulgular(r))
        L.append(f'| {ad} | {sy[k]} | {tm} | {dn} |')
    L += ['', '## Harita başına (tam ve dönüş ayrı)', '',
          '| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |',
          '|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|']
    sirali = sorted(sonuc.items(), key=lambda kv: (kv[1]['tur'], kv[1]['no']))
    for k, r in sirali:
        kn = r['kenar']; pay = min(v['pay'] for v in kn.values())
        L.append(f"| {k.replace('harita_', '')} | {'tam' if r['tur'] == 'tam' else 'dönüş'} | {r['ayna']} | {r['simetri']} | {r['tekrar']} | {r['tekrar_ayna']} | {r['sertlik']} | {r['dokusuz']} | {r['uyum'][2]} | {r['plaka_min']} ({r['plaka_kotu']}/{r['plaka_n']}) | {r['yol_sonu']} | {r['ankraj_bit']} | "
                 + ' | '.join(str(kn[s]['yan_px']) for s in SIN) + f" | {pay} | {', '.join(BULGU_AD[b] for b in bulgular(r)) or '-'} |")
    # en kötü 5: bulgu sayısı + ağırlıklı normalize sapma
    def kotu(r):
        sk = 0.0; sk += max(0, r['ayna'] - ESIK['ayna']) * 3 + max(0, r['tekrar'] - 0.8) + max(0, r['sertlik'] - ESIK['sertlik']) * 2
        sk += max(0, ESIK['dokusuz'] - r['dokusuz']) * 2 + max(0, ESIK['plaka'] - r['plaka_min']) * 0.5 + max(0, ESIK['yol_sonu'] - r['yol_sonu'])
        return len(bulgular(r)) + sk
    L += ['', '## En kötü 5 (bulgu sayısı + sapma)', '', '| sıra | harita | bulgular |', '|---|---|---|']
    for i, (k, r) in enumerate(sorted(sonuc.items(), key=lambda kv: -kotu(kv[1]))[:5], 1):
        L.append(f"| {i} | {k.replace('harita_', '')} | {', '.join(BULGU_AD[b] for b in bulgular(r)) or '-'} |")
    gz = [('s10/s12/s14 dönüş: aynalı doku dikişi', [10, 12, 14], ('ayna', 'sertlik', 'yapistirma')), ('s1/s7/s8/s15/s16 dönüş: düz dokusuz şerit', [1, 7, 8, 15, 16], ('dokusuz', 'yapistirma')),
          ('s9/s11/s13 dönüş: doku yapıştırma', [9, 11, 13], ('ayna', 'sertlik', 'dokusuz', 'yapistirma'))]
    L += ['', '## İnceleyen gözü ile ölçü karşılaştırması (kalibrasyon)', '', '| göz bulgusu | ölçünün yakaladığı | kaçıran (KÖR NOKTA) |', '|---|---|---|']
    for ad, nolar, kod in gz:
        ok = [n for n in nolar if any(b in kod for b in bulgular(sonuc[f'harita_stage{n}_donus']))]
        L.append(f"| {ad} | {', '.join('s%d' % n for n in ok) or '-'} | {', '.join('s%d' % n for n in nolar if n not in ok) or '-'} |")
    L += ['', 'Sonuç (N186 kalibrasyonu sonrası): kaçıranlar sütunundaki harita ölçüye GÖRÜNMEZ (kör nokta). DÜRÜST SINIR: (1) s10/s12 "ayna" olarak değil, sert kenar ve DoG enerji uyumsuzluğu olarak yakalanır; yol ekseni aynası, boyuna tekrar ve NCC ayna ayırt etmedi (gerçek ayna piksel kopyası değil, yapay doku dikişi). Yalnız s14 (haç, sahne simetrisi 0,24) gerçek ayna olarak görülür. (2) Eşikler bu 11 göz örneği üzerinde ayarlandı, ayrı doğrulama kümesi yok (aşırı uyum riski); tam haritalar olumsuz kontrol: 2 yanlış pozitif (s10 tam, s16 tam, DoG alt eşik). (3) Ölçülemeyen: renk/ışık uyumsuzluğu, kenarın karla kaynaşması (algısal). Mandal gözün YERİNE değil, YANINDA çalışır: yeni görsel gelince önce göz (1:1 kırpık), sonra ölçü.',
          '', '## Okuma notları', '',
          '- **Kalibrasyon (dürüst sınır):** ölçümler sezgiseldir (görseli anlamaz): ayna/tekrar yalnız piksel-düzeyi kopyayı, sertlik yalnız yol kenarının profilini, dokusuz yalnız yüksek-frekans enerjisini ölçer. İnceleyenin 1:1 gözlemiyle (s10/s12/s14 dönüş ayna; s1/7/8/15/16 dönüş düz şerit; s9/11/13 dönüş doku yapıştırma) karşılaştırması aşağıda; ölçü gözle çelişirse GÖZ kazanır ve ölçü düzeltilir.',
          '- **Plaka**: plaka kodla çizilen `kule_zemin` (dönüşte `kule_zemin_kis` + hava tint\'i) sprite\'ıdır, resimde boyalı değildir; oranı plaka ortalama parlaklığı / çevre zemin halkası parlaklığıdır (WCAG göreli parlaklık).',
          '- **Yol sonu**: yolun son çeyreğindeki karşıtlık / yolun geri kalanı; ankraj-bit = kale köprü ayağı ile boyalı yol bitişi arası (N179 kol-kapi çıktısı: ayak yola ≤12 birimde).',
          '- **s7 "yüzen beyaz kule" (N184-4, N186 kesinleşti):** boyalı görselde YOK (sağ üstte beyaza yakın piksel 0). `araclar/harita_nokta.py 13 1200 195` ile bölüm 13 (s7 tam) karesinde (x=1200, y=195, 1280 ölçeği) o noktayı kaplayan nesneler ve 1:1 kırpık (`notlar/inceleme/paket11/11c1/nokta/`):',
          '',
          '  | ekran | nokta (oyun px) | o noktada ne var | sonuç |',
          '  |---|---|---|---|',
          '  | 4:3 / 16:9 (1024x768 -> 16:9 tuval) | (2560, 416) | `tablo_stage7_tam` + canlı video + ışık katmanı (zemin), `kale_buyuk` kutusu [1952,156,2592,796] İÇİNDE, `efekt_duman_bulutu` | kale görselinin SAĞ BURCU (mavi çatılı küçük kule, taş duvarın sağ ucunda) tam o noktada; 1:1 kırpıkta burcun üstünde mavi sancak. Ayrı bir kod sprite\'ı yok. KESİN: kale sağ burcu |',
          '  | 19,5:9 (844x390) | (2374, 386) | yalnız düz ara zemin dikdörtgeni (haritanın dışı) + `efekt_duman_bulutu` (iki sis); kale kutusu [1703,124,2180,601] noktanın SOLUNDA | kule yok; nokta yan düz şeritte. İnceleyenin "yüzen minik kule" 4:3/16:9 karesindeki kale burcuyla örtüşüyor (burç mavi çatılı olduğu için "beyaz" görünüyorsa taş rengi), yoksa 10.4 derlemesinde kale konumu N179 öncesiydi |',
          '',
          '- **Kenar**: açılış ölçeğinde (setupCamera aynası, `harita_genislet.sinif_hesap`) yan düz ara zemin px; pay = oyun alanı (yuva + yol + kale) ile görüş kenarı arası, % ekran genişliği.']
    open(RAPOR, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

def ciz(k, klasor):
    V = veri(); d = V[k]; a = yukle(d['img'], 1536).astype(np.uint8)[..., ::-1].copy(); f = 1536 / TUVAL.w
    for c in yol_cizgisi(d, 1536): cv2.polylines(a, [np.array(c, np.int32).reshape(-1, 1, 2)], False, (0, 255, 255), 2)
    for (x, y) in d['spots']:
        cx, cy = dpx(x, y + 24, 1536); cv2.ellipse(a, (int(cx), int(cy)), (int(115 * f), int(53 * f)), 0, 0, 360, (255, 0, 255), 2)
    os.makedirs(klasor, exist_ok=True); cv2.imwrite(os.path.join(klasor, k + '_ciz.png'), a)

def main():
    global TUVAL
    a = sys.argv[1:]; TUVAL = _TU.arg_tuval(a); a = _TU.dusur(a)
    if '--ciz' in a:
        k = a[a.index('--ciz') + 1]; ciz(k, a[a.index('--ciz') + 2] if len(a) > a.index('--ciz') + 2 else '.'); return
    sonuc = olc_hepsi()
    sy = say(sonuc); print('bulgu sayıları', sy, 'toplam', sum(sy.values()))
    if '--yaz' in a or '--mandal' in a:
        json.dump(dict(damga=damga(), sonuc=sonuc, say=sy), open(OLCUM, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        rapor_yaz(sonuc)
    if '--mandal' in a:
        try: eski = json.load(open(MANDAL, encoding='utf-8'))['say']
        except Exception: eski = None
        yeniden = a[a.index('--yeniden') + 1] if '--yeniden' in a else None
        if eski and not yeniden:
            art = {k: (eski[k], sy[k]) for k in sy if sy[k] > eski.get(k, 0)}
            if art: print('MANDAL ARTIŞI (yazılmadı):', art); sys.exit(1)
        gec = []
        try: gec = json.load(open(MANDAL, encoding='utf-8')).get('gecmis', [])
        except Exception: pass
        if yeniden: gec.append(dict(gerekce=yeniden, eski=eski, yeni=sy))
        json.dump(dict(say=sy, toplam=sum(sy.values()), gecmis=gec), open(MANDAL, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print('mandal yazıldı')

if __name__ == '__main__': main()
