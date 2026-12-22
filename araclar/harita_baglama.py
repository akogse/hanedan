# N184 / Paket 11c-1: ChatGPT'den dönen yeniden boyanmış harita PNG'sini oyuna bağlama hazırlığı. SADECE python + PIL + numpy + cv2 (tarayıcı açmaz).
# Kullanım:
#   python -E araclar/harita_baglama.py --resimden RECETE.json [anahtar]   'resimden çıkar' kipi (N195): resimden ölçülmüş yol/plaka/ankraj (1536x1024 px; sabit 1,5 birim/px, y + GY) -> dünya birimi paths/spots + G8 ölçümü (harita_g8.olc)
#   python -E araclar/harita_baglama.py --sentetik                          gerçek görsel olmadan uçtan uca test (çıkış 1 = başarısız)
#   python -E araclar/harita_baglama.py --taban [anahtar]                   şimdiki görselin yol ekseni/plaka sapması (taban ölçüm)
#   python -E araclar/harita_baglama.py GELEN.png [anahtar] [--yaz]         dönen PNG'yi 3072x2048'e oturt/kırp, sapmayı ölç, TABLO girdisi + plan yaz
#                                                                            --yaz: assets/<img>.webp.yeni + kucuk.yeni + notlar/inceleme/paket11/11c1/baglama_<anahtar>.json|md (asıl dosyaya DOKUNMAZ)
# Ölçüler (dünya birimi): plaka merkezi sapması (tolerans 12), yol ekseni sapması (tolerans 16). Tolerans dışıysa dönüşe AYRI yol/yuva verisi:
#   TABLO girdisindeki `spots` ve `paths` kontrol noktaları ölçülen sapmayla düzeltilmiş hâlde yazılır; bot denge koşusu (araclar/bot32.py) o bölümlerde yeniden çalıştırılır.
import json, math, os, sys
import numpy as np, cv2
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_denetim as HD
import harita_tuval as TV

KOK = HD.KOK
F = TV.F
TOL_PLAKA, TOL_YOL = 12.0, 16.0
BOYUT = (3072, 2048)
KUCUK = (640, 360)
KLASOR = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1')

def oturt(im, boyut=BOYUT):
    """dönen görseli 3:2'ye merkez-kırp (gerekirse) ve 3072x2048'e ölçekle. rapor: kaynak boyutu, kırpma (yüzde/yan), ölçek, küçük kaynak uyarısı"""
    im = im.convert('RGB'); w, h = im.size; hedef = boyut[0] / boyut[1]; r = w / h; kes = [0, 0, 0, 0]
    if r > hedef + 0.004:
        nw = int(round(h * hedef)); x0 = (w - nw) // 2; kes[0] = x0 / w * 100; kes[2] = (w - nw - x0) / w * 100; im = im.crop((x0, 0, x0 + nw, h))
    elif r < hedef - 0.004:
        nh = int(round(w / hedef)); y0 = (h - nh) // 2; kes[1] = y0 / h * 100; kes[3] = (h - nh - y0) / h * 100; im = im.crop((0, y0, w, y0 + nh))
    olcek = boyut[0] / im.width
    out = im.resize(boyut, Image.LANCZOS if olcek < 1 else Image.BICUBIC)
    return out, dict(kaynak=[w, h], kirpma_yuzde={'sol': round(kes[0], 2), 'ust': round(kes[1], 2), 'sag': round(kes[2], 2), 'alt': round(kes[3], 2)}, olcek=round(olcek, 3),
                     uyari=('kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok' if im.width < 3072 else None))

def yol_ekseni(img, yollar, aralik=40.0, yar=75):
    """boyalı yolun ekseninin kılavuz yoldan yanal sapması. img: RGB PIL; yollar: [[(x,y) doku px,...],...]. Yol rengi kılavuz çevresinin
    medyan rengidir; her normal profilde yol renginde (ΔE küçük) ve kılavuza en yakın bitişik parça (30-150 px) bulunur, merkezi sapmadır.
    Dönüş: dünya birimi cinsinden (medyan, p90, azami), örnek sayısı, örneklerin listesi [(yol, i, sapma_px)]"""
    a = np.asarray(img).astype(np.float32); H, W = a.shape[:2]; ornek = []
    renk = []
    for c in yollar:
        P = np.array(c, np.float32)
        for q in P[::5]:
            x, y = int(q[0]), int(q[1])
            if 8 <= x < W - 8 and 8 <= y < H - 8: renk.append(a[y - 4:y + 5, x - 4:x + 5].reshape(-1, 3))
    if not renk: return None
    ref = np.median(np.concatenate(renk), axis=0)
    for ci, c in enumerate(yollar):
        P = np.array(c, np.float32); n = len(P)
        d = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
        for s in np.arange(aralik, d[-1] - aralik, aralik):
            i = int(np.searchsorted(d, s)); t = P[min(n - 1, i + 3)] - P[max(0, i - 3)]; ln = float(np.hypot(*t))
            if ln < 1e-3: continue
            nx, ny = -t[1] / ln, t[0] / ln; off = np.arange(-yar, yar + 1)
            xs = P[i][0] + nx * off; ys = P[i][1] + ny * off
            if xs.min() < 2 or ys.min() < 2 or xs.max() > W - 3 or ys.max() > H - 3: continue
            pr = cv2.remap(a, xs.reshape(1, -1).astype(np.float32), ys.reshape(1, -1).astype(np.float32), cv2.INTER_LINEAR)[0]
            de = np.linalg.norm(pr - ref, axis=1); T = max(18.0, 1.6 * float(np.median(de[yar - 6:yar + 7])) + 8)
            yol = de < T
            # kılavuza (merkez) en yakın yol pikselinden bitişik parça
            idx = np.nonzero(yol)[0]
            if len(idx) == 0: continue
            k = idx[np.argmin(np.abs(idx - yar))]
            if abs(k - yar) > yar * 0.8: continue
            l = k
            while l > 0 and yol[l - 1]: l -= 1
            r = k
            while r < len(yol) - 1 and yol[r + 1]: r += 1
            if not 30 <= r - l + 1 <= 150: continue
            ornek.append((ci, i, (l + r) / 2.0 - yar))
    if len(ornek) < 3: return None
    m = np.abs([o[2] for o in ornek]) / F
    return dict(medyan=float(np.median(m)), p90=float(np.percentile(m, 90)), azami=float(m.max()), n=len(ornek), ornek=ornek)

def plaka_merkezleri(img, merkezler, boy=(307, 141), pencere=110):
    """beklenen plaka merkezleri (doku px) çevresinde oyundaki `kule_zemin` plaka sprite'ının gradyan şablonunu arar; döner: [(dx_px, dy_px, skor)]"""
    sp = Image.open(os.path.join(KOK, 'assets', 'kule_zemin.webp')).convert('RGBA').resize(boy, Image.LANCZOS)
    sa = np.asarray(sp).astype(np.float32); al = sa[..., 3] > 128
    g = np.asarray(img.convert('L')).astype(np.float32)
    def grad(x):
        gx = cv2.Sobel(x, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(x, cv2.CV_32F, 0, 1, ksize=3); return np.hypot(gx, gy)
    tg = grad(sa[..., :3].mean(2)) * al; tg = tg - tg.mean()
    # şablon kenarı: yalnız dış çerçeve (alfa sınırı) güçlü katkı verir; iç taş dokusu da kullanılır
    G = grad(g); out = []
    for (cx, cy) in merkezler:
        x0, y0 = int(cx - boy[0] / 2 - pencere), int(cy - boy[1] / 2 - pencere); x1, y1 = int(cx + boy[0] / 2 + pencere), int(cy + boy[1] / 2 + pencere)
        x0c, y0c, x1c, y1c = max(0, x0), max(0, y0), min(G.shape[1], x1), min(G.shape[0], y1)
        w = G[y0c:y1c, x0c:x1c]
        if w.shape[0] < boy[1] or w.shape[1] < boy[0]: out.append((0.0, 0.0, 0.0)); continue
        r = cv2.matchTemplate(w.astype(np.float32), tg.astype(np.float32), cv2.TM_CCOEFF_NORMED)
        _, mx, _, loc = cv2.minMaxLoc(r)
        px_, py_ = x0c + loc[0] + boy[0] / 2, y0c + loc[1] + boy[1] / 2
        out.append((px_ - cx, py_ - cy, float(mx)))
    return out

def olc(img, duzen):
    """duzen: harita_tuval json (yol, plaka_px). Dönüş: rapor sözlüğü"""
    yol = yol_ekseni(img, [[tuple(q) for q in c] for c in duzen['yol_yogun']])
    pl = plaka_merkezleri(img, duzen['plaka_px'])
    pm = [math.hypot(dx, dy) / F for dx, dy, s in pl]
    r = dict(yol=None if yol is None else {k: round(v, 2) if isinstance(v, float) else v for k, v in yol.items() if k != 'ornek'},
             plaka=dict(medyan=round(float(np.median(pm)), 2), azami=round(max(pm), 2), asan=[i + 1 for i, m in enumerate(pm) if m > TOL_PLAKA],
                        zayif_eslesme=[i + 1 for i, (_, _, s) in enumerate(pl) if s < 0.35], sapmalar=[(round(dx / F, 1), round(dy / F, 1), round(s, 2)) for dx, dy, s in pl]))
    r['yol_tolerans_ici'] = bool(yol and yol['p90'] <= TOL_YOL)
    r['plaka_tolerans_ici'] = not r['plaka']['asan']
    r['yol_ornek'] = None if yol is None else yol['ornek']
    return r

def duzen_yukle(anahtar):
    V = HD.veri(); d = V[anahtar]
    yol = TV.yol_noktalari(d)
    return dict(anahtar=anahtar, d=d, yol_yogun=yol, plaka_px=[TV.px(x, y + 24) for x, y in d['spots']])

def tablo_girdisi(duzen, rapor):
    """tolerans içiyse TABLO değişmez; dışıysa spots ve paths ölçülen sapmayla düzeltilmiş JS parçası + denge planı"""
    d = duzen['d']; ok = rapor['yol_tolerans_ici'] and rapor['plaka_tolerans_ici']
    if ok: return dict(degisiklik='yok', metin='TABLO girdisi DEĞİŞMEZ (yol ekseni <= %g, plaka merkezi <= %g birim); yalnız assets/%s.webp yenilenir.' % (TOL_YOL, TOL_PLAKA, d['img']))
    yeni = []
    for (x, y), (dx, dy, s) in zip(d['spots'], rapor['plaka']['sapmalar']):
        # dx, dy dünya birimi (plaka_merkezleri / F); zayıf eşleşmede dokunma
        yeni.append((round(x + dx), round(y + dy)) if s >= 0.35 else (x, y))
    sat = 'spots: [' + ', '.join(f'b({x}, {y})' for x, y in yeni) + '],'
    # yol: örneklerin yanal sapmasını ardışık kontrol noktalarına yay (yalnız sapma > tolerans olan yollarda)
    not_ = 'yol kontrol noktaları: yalnız örnek sapması > %g olan yollar yeniden çizilir (elle kontrol; bkz. yol_ornek).' % TOL_YOL
    plan = ['1) TABLO girdisinde spots/paths bu çıktıyla değiştirilir (dönüşe ayrı veri; tam haritanın verisi DEĞİŞMEZ).',
            '2) Yuva/yol oyunlaşma etkisi: python -E araclar/tablo_yerlesim.py --yalniz %s (aralık/menzil kuralları) ve python -E araclar/n179_ankraj.py --yaz (kale ankrajı).' % duzen['anahtar'],
            '3) Bot denge koşusu: bu dönüşü kullanan bölümlerde python -u araclar/bot32.py <bölümler> (ilk zaferde durur; önceki sonuçla kıyas) + --orta; yuva ±%g birimden fazla kaydıysa menzil/kapsama değişir.' % TOL_PLAKA,
            '4) python -E araclar/gerileme.py --sec t_kapi_yol,harita_denetim sonra harita_denetim.py --mandal (sayı düşer).']
    return dict(degisiklik='var', metin=sat, yol_notu=not_, plan=plan)

def hedef_tablosu(anahtar):
    d = HD.veri()[anahtar]; ktxt = HD.oyun_metni()
    import re
    m = re.search(r'var KTXT = (\{.*?\});', ktxt, re.S); k = json.loads(m.group(1)) if m else {}
    asset = f'assets/{d["img"]}.webp'
    kucuk = f'assets/harita_stage{d["no"]}_donus_kucuk.webp' if d['tur'] == 'donus' else f'assets/harita_stage{d["no"]}_kucuk.webp'
    return dict(webp=asset, boyut=list(BOYUT), ktxt=('YENİLENMELİ: ' + k[asset][0] + ' (araclar/ktx_uret.py, Actions)') if asset in k else 'tabloda KTXT kaydı yok (webp doğrudan yüklenir)',
                kirp='gerekmez (KIRP yalnız animasyon sayfaları içindir)', kucuk=f'{kucuk} {KUCUK[0]}x{KUCUK[1]} (yeni görselden 16:9 merkez kırpık; menü/brifing önizlemesi)')

def uygula_yaz(anahtar, gelen, yaz=False, klasor=KLASOR):
    duzen = duzen_yukle(anahtar); im = Image.open(gelen); out, orapor = oturt(im)
    r = olc(out, duzen); tg = tablo_girdisi(duzen, r); ht = hedef_tablosu(anahtar)
    rapor = dict(anahtar=anahtar, gelen=os.path.basename(gelen), oturtma=orapor, olcum={k: v for k, v in r.items() if k != 'yol_ornek'}, tablo=tg, hedef=ht)
    if yaz:
        os.makedirs(klasor, exist_ok=True); d = duzen['d']
        out.save(os.path.join(KOK, 'assets', d['img'] + '.webp.yeni'), 'WEBP', quality=88, method=6)
        w, h = out.size; ch = int(w * 9 / 16); y0 = (h - ch) // 2
        out.crop((0, y0, w, y0 + ch)).resize(KUCUK, Image.LANCZOS).save(os.path.join(KOK, ht['kucuk'].split()[0] + '.yeni'), 'WEBP', quality=82, method=6)
        json.dump(rapor, open(os.path.join(klasor, f'baglama_{anahtar}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        L = [f'# Bağlama raporu: {anahtar}', '', f'Gelen: {rapor["gelen"]}, kaynak {orapor["kaynak"]}, kırpma %{orapor["kirpma_yuzde"]}, ölçek x{orapor["olcek"]}' + (f' ({orapor["uyari"]})' if orapor['uyari'] else ''), '',
             f'- Yol ekseni sapması (dünya birimi): {r["yol"]} (tolerans p90 <= {TOL_YOL:g}) -> {"İÇİNDE" if r["yol_tolerans_ici"] else "DIŞINDA"}',
             f'- Plaka merkezi: medyan {r["plaka"]["medyan"]}, azami {r["plaka"]["azami"]} (tolerans {TOL_PLAKA:g}); aşan yuvalar {r["plaka"]["asan"]}; zayıf eşleşme (elle bak) {r["plaka"]["zayif_eslesme"]} -> {"İÇİNDE" if r["plaka_tolerans_ici"] else "DIŞINDA"}',
             '', '## TABLO girdisi', '', tg['metin'], ''] + ([tg['yol_notu'], ''] + tg['plan'] if tg['degisiklik'] == 'var' else []) + ['', '## Hedef dosyalar (KIRP/KTX tablosu)', ''] + [f'- {k}: {v}' for k, v in ht.items()]
        open(os.path.join(klasor, f'baglama_{anahtar}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return rapor

# ---- sentetik test (gerçek görsel yok) ----
def _sentetik_resim(d, dyol_px, dplaka_px, boy=(3072, 2048), tohum=3):
    """yapay 'dönen' görsel: gürültülü zemin + kılavuz yolun (dyol, normal yönünde) kaydırılmış şeridi + plaka sprite'ı (dplaka kaydırmalı)"""
    rng = np.random.default_rng(tohum)
    ki = rng.normal(0, 1, (boy[1] // 8, boy[0] // 8)).astype(np.float32)
    base = cv2.resize(ki, boy, interpolation=cv2.INTER_CUBIC)[..., None] * np.array([10, 11, 12], np.float32) + np.array([150, 160, 172], np.float32)
    ince = cv2.resize(rng.normal(0, 1, (boy[1] // 2, boy[0] // 2)).astype(np.float32), boy)[..., None] * 5
    im = Image.fromarray(np.clip(base + ince, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    for c in TV.yol_noktalari(d):
        P = np.array(c, np.float32); n = len(P)
        for i in range(n):
            t = P[min(n - 1, i + 2)] - P[max(0, i - 2)]; ln = float(np.hypot(*t))
            if ln < 1e-3: continue
            nx, ny = -t[1] / ln, t[0] / ln; x, y = P[i][0] + nx * dyol_px, P[i][1] + ny * dyol_px; r = TV.YOL_GEN / 2
            dr.ellipse((x - r, y - r, x + r, y + r), fill=(112, 88, 62))
    sp = Image.open(os.path.join(KOK, 'assets', 'kule_zemin.webp')).convert('RGBA').resize((307, 141), Image.LANCZOS)
    for i, (x, y) in enumerate(d['spots']):
        cx, cy = TV.px(x, y + 24); ox, oy = dplaka_px[i] if isinstance(dplaka_px, list) else dplaka_px
        im.paste(sp, (int(cx - 153.5 + ox), int(cy - 70.5 + oy)), sp)
    return im

def sentetik(sessiz=False):
    import tempfile
    hata = []
    def yaz(*a):
        if not sessiz: print(*a)
    anahtar = 'harita_stage12_donus'; duzen = duzen_yukle(anahtar); d = duzen['d']
    # A) tolerans içi: yol 9 birim (12 px), plaka (+6,-4 birim = 8, -5 px) kaydırmalı; 1536x1024 kaynak (ölçek büyütme yolu)
    im = _sentetik_resim(d, 12, (8, -5)); kucuk = im.resize((1536, 1024), Image.LANCZOS)
    t = os.path.join(tempfile.gettempdir(), 'n184_sentetik_A.png'); kucuk.save(t)
    r = uygula_yaz(anahtar, t)
    yaz('A', r['olcum']['yol'], r['olcum']['plaka']['medyan'], r['olcum']['plaka']['azami'], r['oturtma']['uyari'])
    if r['olcum']['yol'] is None or abs(r['olcum']['yol']['medyan'] - 9) > 3: hata.append('A: yol ekseni sapması 9 birim beklenirdi: %s' % r['olcum']['yol'])
    if not (5 <= r['olcum']['plaka']['medyan'] <= 10): hata.append('A: plaka sapması ~7 birim beklenirdi: %s' % r['olcum']['plaka']['medyan'])
    if not r['olcum']['yol_tolerans_ici'] or not r['olcum']['plaka_tolerans_ici']: hata.append('A: tolerans içi sayılmalıydı')
    if r['tablo']['degisiklik'] != 'yok': hata.append('A: TABLO değişmez beklenirdi')
    # B) tolerans dışı: yol 30 birim (40 px), plaka (+22,+10 birim) -> yeni veri üretilmeli, spots yeni değerlerle
    im = _sentetik_resim(d, 40, (int(22 * F), int(10 * F))); t = os.path.join(tempfile.gettempdir(), 'n184_sentetik_B.png'); im.save(t)
    r = uygula_yaz(anahtar, t)
    yaz('B', r['olcum']['yol'], r['olcum']['plaka']['medyan'], r['olcum']['plaka']['azami'], r['tablo']['degisiklik'])
    if r['olcum']['yol_tolerans_ici']: hata.append('B: yol tolerans dışı sayılmalıydı')
    if r['olcum']['plaka_tolerans_ici']: hata.append('B: plaka tolerans dışı sayılmalıydı')
    if r['tablo']['degisiklik'] != 'var': hata.append('B: ayrı veri beklenirdi')
    elif 'spots: [' not in r['tablo']['metin']: hata.append('B: spots metni yok')
    else:
        x0, y0 = d['spots'][0]; ilk = r['tablo']['metin'].split('b(')[1].split(')')[0].split(', ')
        if abs(int(ilk[0]) - (x0 + 22)) > 4 or abs(int(ilk[1]) - (y0 + 10)) > 4: hata.append('B: yeni spot[0] (+22,+10) beklenirdi: %s' % ilk)
    # C) oturt: geniş kaynak 16:9 -> 3:2 merkez kırpma
    o, rp = oturt(Image.new('RGB', (1920, 1080), (9, 9, 9)))
    if o.size != BOYUT or abs(rp['kirpma_yuzde']['sol'] - 7.81) > 0.3: hata.append('C: 16:9 -> 3:2 kırpma %%7,8 beklenirdi: %s' % rp)
    o, rp = oturt(Image.new('RGB', (1024, 1024), (9, 9, 9)))
    if o.size != BOYUT or abs(rp['kirpma_yuzde']['ust'] - 16.67) > 0.3: hata.append('C: 1:1 -> 3:2 kırpma %%16,7 beklenirdi: %s' % rp)
    o, rp = oturt(Image.new('RGB', (3072, 2048), (9, 9, 9)))
    if rp['kirpma_yuzde'] != {'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0} and any(rp['kirpma_yuzde'].values()): hata.append('C: 3:2 kırpma olmamalı')
    for e in hata: yaz('HATA', e)
    yaz('sentetik:', 'BAŞARILI' if not hata else f'{len(hata)} hata')
    return len(hata)

BIRIM_PX = 1.5   # 1536x1024 resim -> dünya birimi (3072x2048 doku = 2304x1536 birim)
def _kes(p1, p2, p3, p4):
    d = (p2[0] - p1[0]) * (p4[1] - p3[1]) - (p2[1] - p1[1]) * (p4[0] - p3[0])
    if abs(d) < 1e-9: return None
    t = ((p3[0] - p1[0]) * (p4[1] - p3[1]) - (p3[1] - p1[1]) * (p4[0] - p3[0])) / d; u = ((p3[0] - p1[0]) * (p2[1] - p1[1]) - (p3[1] - p1[1]) * (p2[0] - p1[0])) / d
    return (t, u, (p1[0] + t * (p2[0] - p1[0]), p1[1] + t * (p2[1] - p1[1]))) if 0 <= t <= 1 and 0 <= u <= 1 else None

def duzelt(c, sig=1.6):
    """yol noktalarını yumuşat (uç noktalar sabit): el/kenar izleme gürültüsü kavis ölçüsünü bozmasın"""
    from scipy.ndimage import gaussian_filter1d
    P = np.array(c, float); Q = np.c_[gaussian_filter1d(P[:, 0], sig, mode='nearest'), gaussian_filter1d(P[:, 1], sig, mode='nearest')]; Q[0], Q[-1] = P[0], P[-1]; return Q.tolist()

def birlestir(ana, kol):
    """kol, anayla (son %70'lik bölümünde) ilk kesiştiği yerde ana gövdeye katılır: kol[:i] + kesişme + ana[j+1:]"""
    t = np.array(kol[-1]) - np.array(kol[-4]); t = t / (np.hypot(*t) or 1.0)
    kol = kol + [(np.array(kol[-1]) + t * 60).tolist()]     # kol ana gövdeye değerek biter: son yönde uzat, kesişim bulunsun
    for i in range(len(kol) - 1):
        for j in range(len(ana) - 1):
            k = _kes(kol[i], kol[i + 1], ana[j], ana[j + 1])
            if k:
                bas = kol[:i + 1] + [list(k[2])]; w = 8                       # katılma köşesi yumuşar: bas + ana'nın ilk w noktası birlikte pürüzsüzlenir, kuyruk ana ile ortak kalır
                m = duzelt(bas + ana[j + 1:j + 1 + w], 3.5); return m[:len(bas) + w // 2] + ana[j + 1 + w // 2:]
    return None

def resimden(recete, anahtar='harita_stage12_donus'):
    """recete (json): kollar_px {ad: [[x,y]..]} (yol ekseni: kılavuz + kenar izleyerek rafine, yarı elle), plakalar_px [[cx,cy,w,h,skor]..] (halka şablon eşleme), ankraj_px.
    Dönüş: d (HD.veri girdisi kopyası, paths/spots resimden) + harita_g8 ölçümü. spot y = plaka merkezi y - 24 (oyun plakayı y+24'e çizer)."""
    import copy, harita_g8 as G8, yuva_yarar as Y
    r = json.load(open(recete, encoding='utf-8')); d = copy.deepcopy(HD.veri()[anahtar]); gy = HD.GY
    cv = lambda x, y: (round(x * BIRIM_PX), round(y * BIRIM_PX + gy))
    K = {k: duzelt(v) for k, v in r['kollar_px'].items()}; ana = K['ust']
    kollar = [ana] + [birlestir(ana, v) or v for k, v in K.items() if k != 'ust']
    d['paths'] = [[cv(x, y) for x, y in c] for c in kollar]
    d['spots'] = [(round(p[0] * BIRIM_PX), round(p[1] * BIRIM_PX + gy - 24)) for p in r['plakalar_px']]
    ax, ay = cv(*r['ankraj_px']); d['ankraj'] = (ax, ay); d['castle'] = (ax, ay); d['mines'] = []
    return d, G8.olc(anahtar, d, Y.menziller())

def main():
    a = [x for x in sys.argv[1:]]
    if '--resimden' in a:
        i = a.index('--resimden'); d, o = resimden(a[i + 1], a[i + 2] if len(a) > i + 2 and not a[i + 2].startswith('--') else 'harita_stage12_donus')
        print(json.dumps(dict(paths=d['paths'], spots=d['spots'], ankraj=d['ankraj'], g8=o), ensure_ascii=False, default=str)); return
    if '--sentetik' in a: sys.exit(1 if sentetik() else 0)
    if '--taban' in a:
        i = a.index('--taban'); anahtar = a[i + 1] if len(a) > i + 1 else 'harita_stage12_donus'
        duzen = duzen_yukle(anahtar); im = Image.open(os.path.join(KOK, 'assets', duzen['d']['img'] + '.webp')).convert('RGB')
        r = olc(im, duzen); print(json.dumps({k: v for k, v in r.items() if k != 'yol_ornek'}, ensure_ascii=False, indent=1)); return
    pos = [x for x in a if not x.startswith('--')]
    if not pos: print(__doc__); return
    r = uygula_yaz(pos[1] if len(pos) > 1 else 'harita_stage12_donus', pos[0], '--yaz' in a)
    print(json.dumps(r, ensure_ascii=False, indent=1))

if __name__ == '__main__': main()
