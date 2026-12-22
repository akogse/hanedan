# N184 / Paket 11c-1: ChatGPT'den dönen yeniden boyanmış harita PNG'sini oyuna bağlama hazırlığı. SADECE python + PIL + numpy + cv2 (tarayıcı açmaz).
# Kullanım:
#   python -E araclar/harita_baglama.py --resimden RECETE.json [anahtar]   'resimden çıkar' kipi (N195): resimden ölçülmüş yol/plaka/ankraj (1536x1024 px; sabit 1,5 birim/px, y + GY) -> dünya birimi paths/spots + G8 ölçümü (harita_g8.olc)
#   (N209) her komuta `--tuval 21x9` eklenebilir: YENİ 21:9 tuval kroki resimleri (dünya x -288..2592, y -432..1488; 0,5333 px/birim; orta bant %80). Varsayılan 3x2 = eski ölçek (1,5 birim/px), bozulmaz. Bkz. araclar/tuval.py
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
import tablo_yerlesim as TY
import harita_tuval as TV
import tuval as TU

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

def yol_ekseni(img, yollar, aralik=40.0, yar=75, f=None):
    """boyalı yolun ekseninin kılavuz yoldan yanal sapması. img: RGB PIL; yollar: [[(x,y) doku px,...],...]. Yol rengi kılavuz çevresinin
    medyan rengidir; her normal profilde yol renginde (ΔE küçük) ve kılavuza en yakın bitişik parça (30-150 px) bulunur, merkezi sapmadır.
    Dönüş: dünya birimi cinsinden (medyan, p90, azami), örnek sayısı, örneklerin listesi [(yol, i, sapma_px)]"""
    f = f or F; kk = f / F; aralik = aralik * kk; yar = int(round(yar * kk))     # N209: px/birim tuvale göre (3x2 3072 px'te F); aralık/pencere/yol genişlik sınırları orantılı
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
            if not 30 * kk <= r - l + 1 <= 150 * kk: continue
            ornek.append((ci, i, (l + r) / 2.0 - yar))
    if len(ornek) < 3: return None
    m = np.abs([o[2] for o in ornek]) / f
    return dict(medyan=float(np.median(m)), p90=float(np.percentile(m, 90)), azami=float(m.max()), n=len(ornek), ornek=ornek)

def plaka_merkezleri(img, merkezler, boy=None, pencere=None, f=None):
    """beklenen plaka merkezleri (doku px) çevresinde oyundaki `kule_zemin` plaka sprite'ının gradyan şablonunu arar; döner: [(dx_px, dy_px, skor)]"""
    f = f or F; boy = boy or (int(round(230 * f)), int(round(106 * f))); pencere = pencere or int(round(110 * f / F))    # N209: plaka 230x106 birim; 3x2'de (307,141)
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
    f = duzen.get('f', F)
    yol = yol_ekseni(img, [[tuple(q) for q in c] for c in duzen['yol_yogun']], f=f)
    pl = plaka_merkezleri(img, duzen['plaka_px'], f=f)
    pm = [math.hypot(dx, dy) / f for dx, dy, s in pl]
    r = dict(yol=None if yol is None else {k: round(v, 2) if isinstance(v, float) else v for k, v in yol.items() if k != 'ornek'},
             plaka=dict(medyan=round(float(np.median(pm)), 2), azami=round(max(pm), 2), asan=[i + 1 for i, m in enumerate(pm) if m > TOL_PLAKA],
                        zayif_eslesme=[i + 1 for i, (_, _, s) in enumerate(pl) if s < 0.35], sapmalar=[(round(dx / f, 1), round(dy / f, 1), round(s, 2)) for dx, dy, s in pl]))
    r['yol_tolerans_ici'] = bool(yol and yol['p90'] <= TOL_YOL)
    r['plaka_tolerans_ici'] = not r['plaka']['asan']
    r['yol_ornek'] = None if yol is None else yol['ornek']
    return r

def duzen_yukle(anahtar, T=None, d=None):
    """T: tuval (araclar/tuval.py; varsayılan 3x2 = eski). d verilirse (paket duzen.json'dan kurulan) TABLO aranmaz. Piksel = 3072 genişlikli tuval."""
    T = TU.al(T); d = d or HD.veri()[anahtar]; W = BOYUT[0]
    yol = [[T.px(*q, W) for q in (TY.catmull(p) if len(p) > 3 else p)] for p in d['paths']]
    return dict(anahtar=anahtar, d=d, yol_yogun=yol, plaka_px=[T.px(x, y + 24, W) for x, y in d['spots']], f=T.birim_px(W), tuval=T)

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

def uygula_yaz(anahtar, gelen, yaz=False, klasor=KLASOR, T=None):
    T = TU.al(T); duzen = duzen_yukle(anahtar, T); im = Image.open(gelen); out, orapor = oturt(im)
    r = olc(out, duzen); tg = tablo_girdisi(duzen, r); ht = hedef_tablosu(anahtar)
    rapor = dict(anahtar=anahtar, tuval=T.ad, gelen=os.path.basename(gelen), oturtma=orapor, olcum={k: v for k, v in r.items() if k != 'yol_ornek'}, tablo=tg, hedef=ht)
    if yaz:
        os.makedirs(klasor, exist_ok=True); d = duzen['d']
        out.save(os.path.join(KOK, 'assets', d['img'] + '.webp.yeni'), 'WEBP', quality=88, method=6)
        w, h = out.size; bx0, bx1 = T.orta_bant_px(w); bx0, bx1 = int(round(bx0)), int(round(bx1)); ch = int((bx1 - bx0) * 9 / 16); y0 = (h - ch) // 2     # küçük önizleme: orta bant (21:9'da %80) 16:9 merkez kırpık
        out.crop((bx0, y0, bx1, y0 + ch)).resize(KUCUK, Image.LANCZOS).save(os.path.join(KOK, ht['kucuk'].split()[0] + '.yeni'), 'WEBP', quality=82, method=6)
        json.dump(rapor, open(os.path.join(klasor, f'baglama_{anahtar}.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        L = [f'# Bağlama raporu: {anahtar}', '', f'Gelen: {rapor["gelen"]}, kaynak {orapor["kaynak"]}, kırpma %{orapor["kirpma_yuzde"]}, ölçek x{orapor["olcek"]}' + (f' ({orapor["uyari"]})' if orapor['uyari'] else ''), '',
             f'- Yol ekseni sapması (dünya birimi): {r["yol"]} (tolerans p90 <= {TOL_YOL:g}) -> {"İÇİNDE" if r["yol_tolerans_ici"] else "DIŞINDA"}',
             f'- Plaka merkezi: medyan {r["plaka"]["medyan"]}, azami {r["plaka"]["azami"]} (tolerans {TOL_PLAKA:g}); aşan yuvalar {r["plaka"]["asan"]}; zayıf eşleşme (elle bak) {r["plaka"]["zayif_eslesme"]} -> {"İÇİNDE" if r["plaka_tolerans_ici"] else "DIŞINDA"}',
             '', '## TABLO girdisi', '', tg['metin'], ''] + ([tg['yol_notu'], ''] + tg['plan'] if tg['degisiklik'] == 'var' else []) + ['', '## Hedef dosyalar (KIRP/KTX tablosu)', ''] + [f'- {k}: {v}' for k, v in ht.items()]
        open(os.path.join(klasor, f'baglama_{anahtar}.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    return rapor

# ---- sentetik test (gerçek görsel yok) ----
def _sentetik_resim(d, dyol_b, dplaka_b, boy=(3072, 2048), tohum=3, T=None):
    """yapay 'dönen' görsel (tuval T): gürültülü zemin + kılavuz yolun (dyol_b DÜNYA BİRİMİ, normal yönünde) kaydırılmış şeridi + plaka sprite'ı (dplaka_b birim (dx,dy) ya da liste)"""
    T = TU.al(T); f = T.birim_px(boy[0]); rng = np.random.default_rng(tohum)
    ki = rng.normal(0, 1, (boy[1] // 8, boy[0] // 8)).astype(np.float32)
    base = cv2.resize(ki, boy, interpolation=cv2.INTER_CUBIC)[..., None] * np.array([10, 11, 12], np.float32) + np.array([150, 160, 172], np.float32)
    ince = cv2.resize(rng.normal(0, 1, (boy[1] // 2, boy[0] // 2)).astype(np.float32), boy)[..., None] * 5
    im = Image.fromarray(np.clip(base + ince, 0, 255).astype(np.uint8)); dr = ImageDraw.Draw(im)
    for c in [[T.px(*q, boy[0]) for q in (TY.catmull(p) if len(p) > 3 else p)] for p in d['paths']]:
        P = np.array(c, np.float32); n = len(P)
        for i in range(n):
            t = P[min(n - 1, i + 2)] - P[max(0, i - 2)]; ln = float(np.hypot(*t))
            if ln < 1e-3: continue
            nx, ny = -t[1] / ln, t[0] / ln; x, y = P[i][0] + nx * dyol_b * f, P[i][1] + ny * dyol_b * f; r = TV.YOL_GEN * f / F / 2
            dr.ellipse((x - r, y - r, x + r, y + r), fill=(112, 88, 62))
    sp = Image.open(os.path.join(KOK, 'assets', 'kule_zemin.webp')).convert('RGBA'); sw_, sh_ = int(round(230 * f)), int(round(106 * f)); sp = sp.resize((sw_, sh_), Image.LANCZOS)
    for i, (x, y) in enumerate(d['spots']):
        cx, cy = T.px(x, y + 24, boy[0]); ox, oy = dplaka_b[i] if isinstance(dplaka_b, list) else dplaka_b
        im.paste(sp, (int(cx - sw_ / 2 + ox * f), int(cy - sh_ / 2 + oy * f)), sp)
    return im

def sentetik(sessiz=False, tuvaller=('3x2', '21x9')):
    """her tuval kipinde: A) tolerans içi, B) tolerans dışı (spots düzeltilir), C) oturt kırpma, R) resimden: kılavuz yol/yuva piksele çevrilip geri dünyaya çıkarılır (koordinat doğruluğu)"""
    import tempfile
    hata = []
    def yaz(*a):
        if not sessiz: print(*a)
    anahtar = 'harita_stage12_donus'; d = HD.veri()[anahtar]
    for tn in tuvaller:
        T = TU.al(tn); f = T.birim_px(BOYUT[0]); tol = 3.0 if T.ad == '3x2' else 4.5      # 21:9'da 1536 px'te 1 px = 1,9 birim: ölçüm toleransı gevşek
        # A) yol 9 birim, plaka (+6,-4); 1536x1024 kaynak (ölçek büyütme yolu)
        im = _sentetik_resim(d, 9, (6, -4), T=T); kucuk = im.resize((1536, 1024), Image.LANCZOS)
        t = os.path.join(tempfile.gettempdir(), 'n184_sentetik_A.png'); kucuk.save(t)
        r = uygula_yaz(anahtar, t, T=T)
        yaz(T.ad, 'A', r['olcum']['yol'], r['olcum']['plaka']['medyan'], r['olcum']['plaka']['azami'], r['oturtma']['uyari'])
        if r['olcum']['yol'] is None or abs(r['olcum']['yol']['medyan'] - 9) > tol: hata.append('%s A: yol ekseni sapması 9 birim beklenirdi: %s' % (T.ad, r['olcum']['yol']))
        if not (7.2 - tol <= r['olcum']['plaka']['medyan'] <= 7.2 + tol): hata.append('%s A: plaka sapması ~7,2 birim beklenirdi: %s' % (T.ad, r['olcum']['plaka']['medyan']))
        if not r['olcum']['yol_tolerans_ici'] or not r['olcum']['plaka_tolerans_ici']: hata.append('%s A: tolerans içi sayılmalıydı' % T.ad)
        if r['tablo']['degisiklik'] != 'yok': hata.append('%s A: TABLO değişmez beklenirdi' % T.ad)
        # B) tolerans dışı: yol 30 birim, plaka (+22,+10)
        im = _sentetik_resim(d, 30, (22, 10), T=T); t = os.path.join(tempfile.gettempdir(), 'n184_sentetik_B.png'); im.save(t)
        r = uygula_yaz(anahtar, t, T=T)
        yaz(T.ad, 'B', r['olcum']['yol'], r['olcum']['plaka']['medyan'], r['olcum']['plaka']['azami'], r['tablo']['degisiklik'])
        if r['olcum']['yol_tolerans_ici']: hata.append('%s B: yol tolerans dışı sayılmalıydı' % T.ad)
        if r['olcum']['plaka_tolerans_ici']: hata.append('%s B: plaka tolerans dışı sayılmalıydı' % T.ad)
        if r['tablo']['degisiklik'] != 'var': hata.append('%s B: ayrı veri beklenirdi' % T.ad)
        elif 'spots: [' not in r['tablo']['metin']: hata.append('%s B: spots metni yok' % T.ad)
        else:
            x0, y0 = d['spots'][0]; ilk = r['tablo']['metin'].split('b(')[1].split(')')[0].split(', ')
            if abs(int(ilk[0]) - (x0 + 22)) > tol or abs(int(ilk[1]) - (y0 + 10)) > tol: hata.append('%s B: yeni spot[0] (+22,+10) beklenirdi: %s' % (T.ad, ilk))
        # R) resimden: kılavuz -> 1536 px reçete -> dünya (tuval dönüşümünün gidiş-dönüş doğruluğu + yol/yuva sayısı)
        rc = recete_dunyadan(d, T); d2, _ = resimden(rc, anahtar, T)
        e0 = d['paths'][0]; yol0 = TY.catmull(e0) if len(e0) > 3 else e0
        sap = max(min(math.dist(q, w) for w in yol0) for q in d2['paths'][0][5:-5])
        ssap = max(math.dist(a_, b_) for a_, b_ in zip(d['spots'], d2['spots']))
        yaz(T.ad, 'R', 'yol azami sapma %.1f birim' % sap, 'yuva azami sapma %.1f birim' % ssap, 'ankraj', d2['ankraj'], d['ankraj'])
        if sap > 6 or ssap > 1.5 * 1.875 or math.dist(d2['ankraj'], d['ankraj']) > 2 * 1.875: hata.append('%s R: resimden dönüşümü kılavuzdan saptı: yol %.1f yuva %.1f' % (T.ad, sap, ssap))
        if T.ad == '21x9' and d2.get('ex_oneri') != 192: hata.append('21x9 R: ex önerisi 192 beklenirdi: %s' % d2.get('ex_oneri'))
        if T.ad == '3x2' and d2.get('ex_oneri') not in (0, None): hata.append('3x2 R: ex 0 beklenirdi')
    # C) oturt: geniş kaynak 16:9 -> 3:2 merkez kırpma (tuvalden bağımsız)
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

def recete_dunyadan(d, T):
    """TEST/yardımcı: dünya verisinden (paths/spots/ankraj) tuval T'de 1536 px reçete (resimden'in tersi)"""
    kol = {}
    for i, p in enumerate(d['paths']):
        pts = TY.catmull(p) if len(p) > 3 else list(p)
        kol['ust' if i == 0 else 'k%d' % i] = [list(T.px(x, y, 1536)) for x, y in pts]
    pl = [list(T.px(x, y + 24, 1536)) + [round(230 * T.birim_px(1536)), round(106 * T.birim_px(1536)), 1.0] for x, y in d['spots']]
    return dict(kollar_px=kol, plakalar_px=pl, ankraj_px=list(T.px(*(d['ankraj'] or d['castle']), 1536)))

GIRIS_KENAR_ESIK = 8.0   # N214: yol ucu resim kenarina en cok bu kadar px (1536 olcegi) uzakta olmali; yoksa RED

def giris_kenar_px(img, rc, adim=2.0, tol=26.0):
    """N214 'giris_kenar_px': resimden olculen GIRIS yolu ucunun resim (tuval) kenarina uzakligi, 1536 px olceginde.
    Her kolun kale ankrajindan uzak ucu = giris ucu. Yol rengi = kolun o ucundan 30-90 px iceri bolgesinin Lab medyani. Kol ekseni boyunca
    (iceriden disariya, ucun otesine, ayni dogrultuda resim kenarina kadar) 5x5 yama Lab uzakligi < tol ise yol sayilir (en cok 3 yama bosluk);
    yol ucu = son yol yamasi. Donus: {kol: dict(baslangic_px, yol_ucu_px, kenar_px, red)}; kenar_px = ucun 4 kenara en yakin uzakligi."""
    import cv2
    a = np.asarray(img.convert('RGB').resize((1536, 1024), Image.LANCZOS)); lab = cv2.cvtColor(a, cv2.COLOR_RGB2LAB).astype(np.float32); H, W = lab.shape[:2]
    an = np.array(rc['ankraj_px'], float); out = {}
    def yama(x, y):
        xi, yi = int(round(x)), int(round(y))
        if xi < 2 or yi < 2 or xi > W - 3 or yi > H - 3: return None
        return lab[yi - 2:yi + 3, xi - 2:xi + 3].reshape(-1, 3).mean(0)
    for ad, kol in rc['kollar_px'].items():
        P = np.array(kol, float)
        if len(P) < 60: continue
        if np.hypot(*(P[0] - an)) < np.hypot(*(P[-1] - an)): P = P[::-1]   # giris ucu = ankrajdan uzak uc, P[0] olsun
        dy = P[0] - P[min(len(P) - 1, 10)]; dn = float(np.hypot(*dy)) or 1.0; dy = dy / dn
        ref = [yama(*P[i]) for i in range(min(len(P) - 1, 50), min(len(P), 110), 4)]; ref = [r for r in ref if r is not None]
        if not ref: continue
        ref = np.median(np.array(ref), 0)
        # tarama dizisi: kol noktalari (indeks 30 -> 0), sonra ayni dogrultuda resim kenarina kadar (2 px adim); en cok 3 yama (6 px) yol disi kalirsa yol bitti
        ic = P[min(len(P) - 1, 50)::-1]; dizi = []
        for u, v in zip(ic[:-1], ic[1:]):
            n = max(1, int(np.hypot(*(v - u)) // adim)); dizi += [u + (v - u) * t / n for t in range(n)]
        dizi += [P[0] + dy * adim * k for k in range(0, 3000)]
        son = P[min(len(P) - 1, 50)].copy(); bos = 0
        for q in dizi:
            if q[0] < 0 or q[1] < 0 or q[0] > W - 1 or q[1] > H - 1: son = np.clip(q, [0, 0], [W - 1, H - 1]); break
            c = yama(*q)
            if c is None: break
            if float(np.linalg.norm(c - ref)) < tol: son = q.copy(); bos = 0
            else:
                bos += 1
                if bos > 20: break
        # kilavuz yoldan yanal kayik resimde yol kenara degiyor olabilir: giris dogrultusundaki kenarda (kilavuz basi +-160 px) yol rengi en az 14 px kesintisiz mi?
        hit = None
        if dy[0] < -0.5: kx = [(0, y) for y in range(int(max(2, P[0][1] - 160)), int(min(H - 3, P[0][1] + 160)))]
        elif dy[0] > 0.5: kx = [(W - 3, y) for y in range(int(max(2, P[0][1] - 160)), int(min(H - 3, P[0][1] + 160)))]
        elif dy[1] < 0: kx = [(x, 2) for x in range(int(max(2, P[0][0] - 160)), int(min(W - 3, P[0][0] + 160)))]
        else: kx = [(x, H - 3) for x in range(int(max(2, P[0][0] - 160)), int(min(W - 3, P[0][0] + 160)))]
        run = 0
        for (x, y) in kx:
            c = yama(x + (2 if x < 3 else 0), y)
            run = run + 1 if (c is not None and float(np.linalg.norm(c - ref)) < tol) else 0
            if run >= 14: hit = (x, y); break
        if hit is not None: son = np.array(hit, float)
        kenar = float(min(son[0], W - 1 - son[0], son[1], H - 1 - son[1]))
        out[ad] = dict(baslangic_px=[round(float(P[0][0]), 1), round(float(P[0][1]), 1)], yol_ucu_px=[round(float(son[0]), 1), round(float(son[1]), 1)], kenar_px=round(kenar, 1), red=bool(kenar > GIRIS_KENAR_ESIK))
    return out

def resimden(recete, anahtar='harita_stage12_donus', T=None, taban=None):
    """recete (json yolu ya da sözlük): kollar_px {ad: [[x,y]..]} (yol ekseni; 1536x1024 resim pikseli), plakalar_px [[cx,cy,w,h,skor]..], ankraj_px.
    T: tuval (varsayılan 3x2: dünya=(x*1,5, y*1,5-240); 21x9: dünya=(x/0,5333-288, y/0,5333-432)). taban: TABLO'da olmayan (paket) haritalar için taban veri sözlüğü.
    Dönüş: d (paths/spots resimden; spot y = plaka merkezi y - 24) + harita_g8 ölçümü. G8 orta bant (ex değişmeden) üzerinden ölçülür; d['ex_oneri'] / d['ey_oneri'] = tuvalin yan/dikey manzara payı (mantıksal px)."""
    import copy, harita_g8 as G8, yuva_yarar as Y
    T = TU.al(T)
    r = json.load(open(recete, encoding='utf-8')) if isinstance(recete, str) else recete
    d = copy.deepcopy(taban or HD.veri()[anahtar])
    cv = lambda x, y: tuple(round(v) for v in T.dunya(x, y, 1536))
    K = {k: duzelt(v) for k, v in r['kollar_px'].items()}; ana = K['ust']
    kollar = [ana] + [birlestir(ana, v) or v for k, v in K.items() if k != 'ust']
    d['paths'] = [[cv(x, y) for x, y in c] for c in kollar]
    def sp(p): wx, wy = T.dunya(p[0], p[1], 1536); return (round(wx), round(wy - 24))
    d['spots'] = [sp(p) for p in r['plakalar_px']]
    ax, ay = cv(*r['ankraj_px']); d['ankraj'] = (ax, ay); d['castle'] = (ax, ay); d['mines'] = []
    g8 = G8.olc(anahtar, d, Y.menziller())
    d['ex_oneri'], d['ey_oneri'], d['tuval'] = T.ex, T.ey, T.ad
    return d, g8

def recete_oto(img, d, T=None, W=BOYUT[0], plaka_esik=0.35):
    """OTOMATİK reçete: kılavuz (kroki; d: paths/spots/ankraj dünya) etrafında resimden ölçülen yol ekseni sapması + plaka şablon sapması -> reçete (1536 px). img: PIL RGB, genişlik W (oturt çıktısı).
    Yol: kılavuz boyunca 40 px'te bir dik kesitte yol rengi bitişik parçanın merkezi; ölçülemeyen yerlerde komşu sapma enterpolasyonu (kapsama oranı döner). Plaka: gradyan şablonu; skor < eşik ise kılavuz yeri.
    Dönüş: reçete, bilgi (yol kapsama, ölçülemeyen yuvalar)"""
    from scipy.ndimage import median_filter, gaussian_filter1d
    T = TU.al(T); f = T.birim_px(W); k = 1536.0 / W
    yollar = [[T.px(*q, W) for q in (TY.catmull(p) if len(p) > 3 else p)] for p in d['paths']]
    yo = yol_ekseni(img, yollar, f=f); bilgi = dict(yol_olcum=None if yo is None else {a: round(b, 2) for a, b in yo.items() if a != 'ornek'}, kapsama=[])
    kol = {}
    for ci, c in enumerate(yollar):
        P = np.array(c, np.float64); n = len(P); off = np.zeros(n); ok = False
        if yo is not None:
            o = [(i, v) for (cj, i, v) in yo['ornek'] if cj == ci]
            if len(o) >= 3:
                ii = np.array([x[0] for x in o]); vv = np.array([x[1] for x in o]); vv = median_filter(vv, 3, mode='nearest')
                off = np.interp(np.arange(n), ii, vv); off = gaussian_filter1d(off, max(2.0, 25 * f / F)); ok = True
        bilgi['kapsama'].append(round(len([1 for (cj, i, v) in (yo['ornek'] if yo else []) if cj == ci]) * 40 * f / F / max(1.0, float(np.sum(np.hypot(*np.diff(P, axis=0).T)))), 2))
        Q = P.copy()
        for i in range(n):
            t = P[min(n - 1, i + 3)] - P[max(0, i - 3)]; ln = float(np.hypot(*t))
            if ln > 1e-3: Q[i] += np.array([-t[1], t[0]]) / ln * off[i]
        kol['ust' if ci == 0 else 'k%d' % ci] = (Q[::2] * k).tolist() + ([(Q[-1] * k).tolist()] if (n - 1) % 2 else [])
    merk = [T.px(x, y + 24, W) for x, y in d['spots']]; pl = plaka_merkezleri(img, merk, f=f); pls = []; zay = []
    for i, ((cx, cy), (dx, dy, s)) in enumerate(zip(merk, pl)):
        if s < plaka_esik: dx = dy = 0.0; zay.append(i + 1)
        pls.append([(cx + dx) * k, (cy + dy) * k, round(230 * f * k), round(106 * f * k), round(s, 2)])
    bilgi['zayif_plaka'] = zay
    return dict(kollar_px=kol, plakalar_px=pls, ankraj_px=list(np.array(T.px(*(d['ankraj'] or d['castle']), W)) * k)), bilgi

def main():
    a = sys.argv[1:]; T = TU.arg_tuval(a); a = TU.dusur(a)
    if '--resimden' in a:
        i = a.index('--resimden'); d, o = resimden(a[i + 1], a[i + 2] if len(a) > i + 2 and not a[i + 2].startswith('--') else 'harita_stage12_donus', T)
        print(json.dumps(dict(paths=d['paths'], spots=d['spots'], ankraj=d['ankraj'], ex_oneri=d['ex_oneri'], ey_oneri=d['ey_oneri'], g8=o), ensure_ascii=False, default=str)); return
    if '--sentetik' in a: sys.exit(1 if sentetik(tuvaller=(('3x2', '21x9') if '--tuval' not in sys.argv and not any(x.startswith('--tuval=') for x in sys.argv) else (T.ad,))) else 0)
    if '--taban' in a:
        i = a.index('--taban'); anahtar = a[i + 1] if len(a) > i + 1 else 'harita_stage12_donus'
        duzen = duzen_yukle(anahtar, T); im = Image.open(os.path.join(KOK, 'assets', duzen['d']['img'] + '.webp')).convert('RGB')
        r = olc(im, duzen); print(json.dumps({k: v for k, v in r.items() if k != 'yol_ornek'}, ensure_ascii=False, indent=1)); return
    pos = [x for x in a if not x.startswith('--')]
    if not pos: print(__doc__); return
    r = uygula_yaz(pos[1] if len(pos) > 1 else 'harita_stage12_donus', pos[0], '--yaz' in a, T=T)
    print(json.dumps(r, ensure_ascii=False, indent=1))

if __name__ == '__main__': main()
