# N183: savaş haritası tablosunu iki yana genişletme (Paket 11c, Çözüm B). SADECE python + PIL + numpy (tarayıcı açmaz).
# Kullanım:
#   python araclar/harita_genislet.py --durum [--yaz]          bölüm/tablo/ekran sınıfı tablosu: hangi tablo yan şerit istiyor, kaç px genişlik
#   python araclar/harita_genislet.py --ref                     referans görseller -> notlar/inceleme/paket11/11c/ref/
#   python araclar/harita_genislet.py --birlestir ORJ YENI CIKTI --ex N [--feather 48] [--hizala]
#   python araclar/harita_genislet.py --sentetik                yeni görsel gelmeden uçtan uca sentetik test (çıkış 1 = başarısız)
# Birleştirme planı: orta alan (orijinal 3072x2048) piksel piksel aynı kalır; yalnız yan şeritler yeni görselden gelir;
# dikiş, orijinalin kenarına bitişik --feather px'lik bantta yumuşak geçişle (orijinal kenar bandı yeni görselle karışır).
# Kodda: TABLO girdisine `ex: N` (mantıksal birim, resim pikseli/2) yazılır; yuva/yol/kale koordinatları DEĞİŞMEZ
# (kamera G.x = -ex*k). Koordinat kaydırma isteyen akış için --kaydir çıktısı da verilir.
import json, os, re, sys, math
from PIL import Image
import numpy as np

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RE_, UE_ = 2304, 1296           # oyun alanı birimi (oyun.js re, ue)
MENU = 110 + 150               # MENU_UST + MENU_ALT (tuval px)
K = RE_ / 1536                 # mantıksal tablo pikseli -> dünya birimi (1.5)
TEX = 2                        # doku pikseli / mantıksal piksel (3072 / 1536)
GH = 1024 * K                  # tablo yüksekliği (dünya birimi) = 1536
# ekran sınıfları: ad -> (css genişlik, css yükseklik, dpr). 21:9 = 1000x430 (2,33:1), 19,5:9 = 844x390
SINIFLAR = {'932x430': (932, 430, 3), '844x390': (844, 390, 3), '21x9_1000x430': (1000, 430, 3), '16x9_960x540': (960, 540, 2), '4x3_1024x768': (1024, 768, 2),
            '667x375': (667, 375, 2), '905x369': (905, 369, 3), '832x750': (832, 750, 2.5), '1194x834': (1194, 834, 2)}
KAPI_SINIFLARI = tuple(SINIFLAR)   # hiçbir ekranda boş şerit olamaz (27 Ara): katlanırlar ve 22:9 dahil
ASGARI_ORAN = 0.12             # her yana en az haritanın %12'si
OZEL_DOSYA = os.path.join(KOK, 'araclar', 'ara_zemin_durumu.json')

def oku(p): return open(os.path.join(KOK, p), encoding='utf-8').read()

def tablolar():
    # N385: her `harita_*` girdisi KENDI kapanisina kadar okunur. Eski desen img ile sw arasinda yalniz birkac satir kabul ediyordu:
    # 34 girdinin 8'ini goruyor, kalanlarin alan/ex alanlarini onceki girdiye yaziyordu. ex ondalikli da olabilir (458.25).
    s = oku('kaynak/oyun.js'); a = s.index('var TABLO = {'); blk = s[a:s.index('var TABLO_VIDEO', a)]
    vid = set(re.findall(r'^\s+(stage\d+_\w+|kizilay_\w+): \[', s[s.index('var TABLO_VIDEO = {'):s.index('var TABLO_VIDEO = {') + 6000], re.M))
    out = {}
    for m in re.finditer(r'(?ms)^  (harita_\w+): \{\r?$(.*?)^  \},?\r?$', blk):
        seg = m.group(2)
        al = lambda ad, desen: re.search(r'(?m)^    ' + ad + r': ' + desen, seg)
        img, sw, sh, y0 = al('img', r'"(\w+)"'), al('sw', r'(\d+)'), al('sh', r'(\d+)'), al('y0', r'(-?\d+)')
        assert img and sw and sh and y0, f'TABLO girdisi okunamadi: {m.group(1)}'
        bant, ex = al('alan', r'\[(-?\d+), (-?\d+)\]'), al('ex', r'([\d.]+)')
        parca = re.search(r'(?m)^    genis_parcalar: \[(.*)\]', seg)
        out[m.group(1)] = dict(img=img.group(1), sw=int(sw.group(1)), sh=int(sh.group(1)), y0=int(y0.group(1)), alan=[int(bant.group(1)), int(bant.group(2))] if bant else None,
                               ex=float(ex.group(1)) if ex else 0, ey=float((al('ey', r'([\d.]+)') or [0, 0])[1]), eyb=float((al('eyb', r'([\d.]+)') or al('ey', r'([\d.]+)') or [0, 0])[1]), video=img.group(1).replace('tablo_', '') in vid,
                               gx=float((al('genis_resim', r'([\d.]+)') or [0, 0])[1]), gy=float((al('genis_resim_y', r'([\d.]+)') or [0, 0])[1]), seritYok=bool(al('seritYok', r'(true)')),
                               parcalar=re.findall(r'img: "(\w+)"', parca.group(1)) if parca else [])
    return out

def sefer():
    s = oku('kaynak/oyun.js'); a = s.index('  SEFER = {'); b = s.index('  ce = [];', a); t = s[a:b]; o = {}
    for m in re.finditer(r'(\d+): \{ ([^}]*)\}', t):
        d = m.group(2); h = re.search(r'\bh: (\d+)', d); v = re.search(r'\bv: (\d+)', d); sc = re.search(r's: \[(\d+), (\d+)\]', d); dd = re.search(r'\bd: (\d+)', d)
        o[int(m.group(1))] = dict(h=int(h.group(1)) if h else None, v=int(v.group(1)) if v else None, s=[int(sc.group(1)), int(sc.group(2))] if sc else None, d=int(dd.group(1)) if dd else None)
    return o

def bolum_tablolari(sf):
    """bölüm -> olası tablo anahtarları (seçime göre değişenler birden çok)."""
    r = {}
    for i, e in sf.items():
        if e['h']: r[i] = [f'harita_stage{e["h"]}_tam']
        elif e['v']: r[i] = [f'harita_stage{e["v"]}_donus']
        elif e['s']: r[i] = [f'harita_stage{x}_donus' for x in e['s']]
        else: r[i] = [f'harita_stage{x}_donus' for x in sf[e['d']]['s']]
    return r

def oyun_boy(cw, ch, dpr):
    """oyun.js Es()/T/q/Ht/Is: tuval boyutu (tuval px)."""
    w, h = max(cw, ch), min(cw, ch); Da = min(dpr, 3)
    T = round(min(max(1080 * w / h, 1920), 2520)); q = min(2.4, max(1, h * Da / 1080))
    return round(T * q), round(1080 * q)

def sinif_hesap(sinif, alan, ex=0):
    """setupCamera tablo dalının aynası: ex (mantıksal) yan genişletme ile açılış ölçeği, yan/üst-alt şerit (tuval px)."""
    cw, ch, dpr = SINIFLAR[sinif]; W, H = oyun_boy(cw, ch, dpr)
    Gw = RE_ + 2 * ex * K
    zc = max(W / Gw, H / GH); sigZ = (H - MENU) / max(1, alan[1] - alan[0]); kesik = 1 - sigZ / zc
    z0 = zc if kesik <= 0.05 else max(zc * 0.8, sigZ)
    yan = max(0, (W / z0 - Gw) / 2 * z0); ust = max(0, (H / z0 - GH) / 2 * z0)
    return dict(W=W, H=H, zc=zc, z0=z0, kesik=max(0, kesik), yan_px=yan, ustalt_px=ust)

def acilis(sinif, t):
    """oyun.js setupCamera'nın bugünkü açılış ölçeği (n260Kapi, N292 kilidi, seritYok dahil) -> görünen boş şerit (tuval px): yan, üst-alt.
    n260 dalında yuva bandı yerine en uzak olası ölçek alınır (en kötü durum)."""
    cw, ch, _ = SINIFLAR[sinif]; js = lambda v: math.floor(v + .5)
    H = js(min(max(1440 * ch / cw, 1080), 1440)); W = js(min(max(H * cw / ch, 1440), 2800))
    Gw = RE_ + 2 * t['ex'] * K; Gh = (t['sh'] + t['ey'] + t['eyb']) * K; zc = max(W / Gw, H / Gh)
    n260 = t['gx'] > 0
    for wx in (W, H * 21 / 9, H * 1050 / 450):
        if not n260: break
        zt = .8 * max(wx / (Gw - 2 * t['gx']), H / (Gh - 2 * t['gy'])); n260 = not (wx / zt + 40 > Gw or H / zt > Gh)
    sigZ = (H - MENU) / max(1, t['alan'][1] - t['alan'][0]); kesik = 1 - sigZ / zc
    z0 = zc if kesik <= .05 or t['seritYok'] else max(zc * .8, sigZ, W / Gw if t['ex'] and not n260 else 0)
    if n260: z0 = max(min(z0, .8 * max(W / (Gw - 2 * t['gx']), H / (Gh - 2 * t['gy']))), W / Gw + .0005)
    return dict(W=W, H=H, z0=z0, yan_px=max(0, (W / z0 - Gw) / 2 * z0), ustalt_px=max(0, (H / z0 - Gh) / 2 * z0))

def gerekli_ex(sinif, alan):
    """yan şeritsiz açılış için gereken ex (mantıksal) ve dikey sınır (z0 >= H/GH altına inilemez)."""
    cw, ch, dpr = SINIFLAR[sinif]; W, H = oyun_boy(cw, ch, dpr)
    sigZ = (H - MENU) / max(1, alan[1] - alan[0]); zmin = max(sigZ, H / GH)
    # kapla sığ: ex=0'da kesik<=%5 ise gerekmez
    s0 = sinif_hesap(sinif, alan, 0)
    if s0['yan_px'] <= 0.5: return 0.0, s0
    gw = W / zmin
    return max(0.0, (gw - RE_) / 2 / K), s0

def durum():
    T = tablolar(); sf = sefer(); bt = bolum_tablolari(sf); kul = {}
    for b, ks in bt.items():
        for k in ks: kul.setdefault(k, []).append(b)
    rows = []; ara = []
    for k, t in T.items():
        if t['alan'] is None: continue
        need = {}; yan = {}
        for sn in SINIFLAR:
            ex, s0 = gerekli_ex(sn, t['alan']); need[sn] = ex
            r = acilis(sn, t); yan[sn] = round(max(r['yan_px'], r['ustalt_px']), 1)
            if yan[sn] > 0.5 and sn in KAPI_SINIFLARI: ara.append(f'{k}:{sn}')
        mx = max(need.values())
        asg = ASGARI_ORAN * 1536 * 1.0 if mx > 0 else 0   # %12 = 184,3 mantıksal px (her yana)
        oner = 0 if mx <= 0 else int(math.ceil(max(mx, asg) / 8) * 8)
        rows.append(dict(tablo=k, img=t['img'], bolumler=sorted(kul.get(k, [])), band=t['alan'][1] - t['alan'][0], ex_mevcut=t['ex'], gerekli_ex=round(mx, 1), oner_ex=oner,
                         oner_genislik_tex=3072 + 2 * oner * TEX, yan_serit_px=yan, video=t['video']))
    return rows, sorted(set(ara))

def durum_yaz(rows, ara):
    print(f'{len(rows)} tablo; ara zemin gereken (tablo:sınıf) = {len(ara)}')
    for r in rows:
        if r['gerekli_ex'] > 0: print(r['tablo'], 'bölüm', r['bolumler'], 'bant', r['band'], 'ex gerekli', r['gerekli_ex'], 'öner', r['oner_ex'], '->', r['oner_genislik_tex'], 'x 2048', 'yan(px)', r['yan_serit_px'], 'VIDEO' if r['video'] else '')

def kaydet_durum(rows, ara):
    d = {'ara_zemin_kullanan': ara, 'tablolar': {r['tablo']: {'gerekli_ex': r['gerekli_ex'], 'ex': r['ex_mevcut']} for r in rows if r['gerekli_ex'] > 0}}
    open(OZEL_DOSYA, 'w', encoding='utf-8').write(json.dumps(d, ensure_ascii=False, indent=1, sort_keys=True) + '\n')

# ------------------------------------------------------------------ referans
def ref_yaz(rows):
    cik = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c', 'ref'); os.makedirs(cik, exist_ok=True); n = []
    for r in rows:
        if r['gerekli_ex'] <= 0: continue
        im = Image.open(os.path.join(KOK, 'assets', r['img'] + '.webp')).convert('RGB').resize((1536, 1024), Image.LANCZOS)
        yol = os.path.join(cik, r['img'] + '.jpg')
        for q in (88, 80, 70): 
            im.save(yol, 'JPEG', quality=q)
            if os.path.getsize(yol) <= 500_000: break
        n.append(r['img'])
    return n

# ------------------------------------------------------------------ birleştirme
def _gri(a): return a.mean(axis=2)

def hizala(orj, yeni, ex_tex):
    """yeni görseli (zaten Wt x H boyutlu) orijinalin orta alanına ince hizala: küçük kayma/ölçek aramasıyla MSE en küçük olanı seç."""
    Wt = yeni.width; H = yeni.height; ow = orj.width
    k = 8
    nz = lambda a: (a - a.mean()) / (a.std() + 1e-3)   # renk/parlaklık farkından bağımsız karşılaştırma
    o = nz(np.asarray(orj.resize((ow // k, H // k), Image.BILINEAR), dtype=np.float32))
    best = (1e18, 0, 0, 1.0); ozdes = None
    # küçük uzayda ara (k kat küçük): ölçek ve kayma birimleri küçük piksel
    ys = yeni.resize((Wt // k, H // k), Image.BILINEAR); sw_, sh_ = ys.size; ow_s = ow // k; ex_s = ex_tex // k
    for sc in (0.98, 0.99, 1.0, 1.01, 1.02):
        for dx in range(-3, 4):
            for dy in range(-2, 3):
                Wc = int(round(sw_ * sc)); Hc = int(round(sh_ * sc)); ims = ys.resize((Wc, Hc), Image.BILINEAR)
                x0 = (Wc - sw_) // 2 + ex_s + dx; y0 = (Hc - sh_) // 2 + dy
                if x0 < 0 or y0 < 0 or x0 + ow_s > Wc or y0 + sh_ > Hc: continue
                c = nz(np.asarray(ims.crop((x0, y0, x0 + ow_s, y0 + sh_)), dtype=np.float32))
                m = float(((c - o[:sh_, :ow_s]) ** 2).mean())
                if sc == 1.0 and dx == 0 and dy == 0: ozdes = m
                if m < best[0]: best = (m, dx * k, dy * k, sc)
    # özdeşlik (kayma yok) yeterince iyiyse onu seç: gürültüye hizalama yapma
    if ozdes is not None and best[0] > 0.85 * ozdes: return (ozdes, 0, 0, 1.0)
    return best

def birlestir(orj_yol, yeni_yol, cikti, ex_tex, feather=48, otomatik_hizala=False):
    orj = Image.open(orj_yol).convert('RGB'); ow, H = orj.size; Wt = ow + 2 * ex_tex
    yeni = Image.open(yeni_yol).convert('RGB').resize((Wt, H), Image.LANCZOS)
    bilgi = {}
    if otomatik_hizala:
        m, dx, dy, sc = hizala(orj, yeni, ex_tex); bilgi['hizala'] = dict(mse=m, dx=dx, dy=dy, olcek=sc)
        Wc, Hc = int(round(Wt * sc)), int(round(H * sc)); big = yeni.resize((Wc, Hc), Image.LANCZOS)
        x0 = (Wc - Wt) // 2 - dx; y0 = (Hc - H) // 2 - dy
        yeni = big.crop((x0, y0, x0 + Wt, y0 + H)) if x0 >= 0 and y0 >= 0 and x0 + Wt <= Wc and y0 + H <= Hc else yeni
    Y = np.asarray(yeni, dtype=np.float32); O = np.asarray(orj, dtype=np.float32)
    # renk eşleme: dikişe bitişik 64 px'lik şeritlerde kanal başına ortalama/sapma yeni -> orijinal (sol ve sağ ayrı)
    def esle(yan_bas, yan_son, orj_sl):
        a = Y[:, yan_bas:yan_son, :].reshape(-1, 3); b = O[:, orj_sl, :].reshape(-1, 3)
        g = (b.std(0) + 1e-3) / (a.std(0) + 1e-3); g = np.clip(g, 0.8, 1.25); off = b.mean(0) - a.mean(0) * g
        return g, off
    gl, ol = esle(max(0, ex_tex - 64), ex_tex, slice(0, 64)); gr, orr = esle(ex_tex + ow, min(Wt, ex_tex + ow + 64), slice(ow - 64, ow))
    # düzeltmeyi dikişten uzaklaştıkça sönümle (uzak şerit yeni görselin kendi rengini korusun)
    xs = np.arange(Wt, dtype=np.float32)
    wl = (np.clip(1 - (ex_tex - xs) / max(1, ex_tex), 0, 1) * (xs < ex_tex + feather))[None, :, None]
    wr = (np.clip(1 - (xs - (ex_tex + ow)) / max(1, ex_tex), 0, 1) * (xs >= ex_tex + ow - feather))[None, :, None]
    Yc = Y + wl * (Y * gl + ol - Y) + wr * (Y * gr + orr - Y)    # renk düzeltilmiş yeni görsel (feather bantlarına da uygulanır)
    out = Yc.copy()
    # orta alan: piksel piksel orijinal; kenarda feather bandı (orijinalin ilk/son `feather` px'i yeni ile karışır)
    out[:, ex_tex:ex_tex + ow, :] = O
    if feather > 0:
        t = (np.arange(feather, dtype=np.float32) + 0.5) / feather; t = t * t * (3 - 2 * t)   # smoothstep: 0 = yeni, 1 = orijinal
        a = t[None, :, None]
        out[:, ex_tex:ex_tex + feather, :] = Yc[:, ex_tex:ex_tex + feather, :] * (1 - a) + O[:, :feather, :] * a
        out[:, ex_tex + ow - feather:ex_tex + ow, :] = O[:, ow - feather:, :] * a[:, ::-1, :] + Yc[:, ex_tex + ow - feather:ex_tex + ow, :] * (1 - a[:, ::-1, :])
    res = Image.fromarray(np.clip(out + 0.5, 0, 255).astype(np.uint8))
    res.save(cikti, **({'quality': 90, 'method': 6} if cikti.lower().endswith('.webp') else {}))
    bilgi.update(genislik=Wt, yukseklik=H, ex_tex=ex_tex, ex_mantiksal=ex_tex / TEX, feather=feather, kaydir_dunya=ex_tex / TEX * K)
    return bilgi

def dikis_olc(yol, ex_tex, ow, genislik=8):
    """dikiş testi: dikişin iki yanındaki sütunların satır-ortalama parlaklık basamağı (gürültü ortalamada söner); mutlak basamak
    (0-255) ve çevredeki komşu basamakların medyanına oranı. Dikiş yoksa basamak ~ komşu gradyanı (oran ~1, mutlak < 2)."""
    A = np.asarray(Image.open(yol).convert('RGB'), dtype=np.float32); out = {}
    for ad, x in (('sol', ex_tex), ('sag', ex_tex + ow)):
        m = A[:, x - genislik - 1:x + genislik + 1, :].mean(axis=(0, 2))
        d = np.abs(np.diff(m)); mid = d[genislik - 1:genislik + 1].max()
        out[ad] = dict(mutlak=float(mid), oran=float(mid / (np.median(d) + 0.05)))
    return out

def sentetik(sessiz=False):
    """yeni görsel gelmeden uçtan uca test: 3072x2048 sentetik orijinal + farklı renk/dokulu 'yeni' görsel."""
    import tempfile
    rng = np.random.default_rng(7); H, ow, ex = 2048, 3072, 384
    yy, xx = np.mgrid[0:H, 0:ow]
    orj = np.stack([90 + 60 * np.sin(xx / 210.0) + 30 * np.sin(yy / 97.0), 120 + 50 * np.sin(xx / 330.0 + 1) + 20 * np.cos(yy / 140.0), 70 + 40 * np.cos(xx / 250.0)], 2) + rng.normal(0, 4, (H, ow, 3))
    yeni_w = ow + 2 * ex; yy2, xx2 = np.mgrid[0:H, 0:yeni_w]
    yeni = np.stack([100 + 55 * np.sin((xx2 - ex) / 210.0) + 30 * np.sin(yy2 / 97.0), 110 + 50 * np.sin((xx2 - ex) / 330.0 + 1) + 20 * np.cos(yy2 / 140.0), 85 + 40 * np.cos((xx2 - ex) / 250.0)], 2) + rng.normal(0, 4, (H, yeni_w, 3))
    d = tempfile.mkdtemp(); po, pn, pc = [os.path.join(d, x) for x in ('o.png', 'n.png', 'c.png')]
    Image.fromarray(np.clip(orj, 0, 255).astype(np.uint8)).save(po); Image.fromarray(np.clip(yeni, 0, 255).astype(np.uint8)).save(pn)
    b = birlestir(po, pn, pc, ex, 48, otomatik_hizala=True)
    C = np.asarray(Image.open(pc).convert('RGB')); O = np.asarray(Image.open(po).convert('RGB')); hata = []
    orta = C[:, ex + 48:ex + ow - 48, :]; ref = O[:, 48:ow - 48, :]
    if not np.array_equal(orta, ref): hata.append('orta alan orijinalle piksel piksel aynı değil')
    if C.shape[1] != ow + 2 * ex: hata.append(f'genişlik {C.shape[1]}')
    di = dikis_olc(pc, ex, ow)
    if max(v['mutlak'] for v in di.values()) > 2.0: hata.append(f'dikiş görünür ({di})')
    if not sessiz: print('sentetik:', 'TEMİZ' if not hata else hata, 'dikiş basamağı (parlaklık)', {k: round(v['mutlak'], 2) for k, v in di.items()}, 'hizala', b.get('hizala'))
    return 1 if hata else 0

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--sentetik' in a: sys.exit(sentetik())
    if '--ref' in a:
        rows, ara = durum(); print('referans:', ref_yaz(rows)); sys.exit(0)
    if '--birlestir' in a:
        i = a.index('--birlestir'); orj, yeni, cik = a[i + 1:i + 4]; ex = int(a[a.index('--ex') + 1]) * TEX
        f = int(a[a.index('--feather') + 1]) if '--feather' in a else 48
        print(json.dumps(birlestir(orj, yeni, cik, ex, f, '--hizala' in a), ensure_ascii=False)); sys.exit(0)
    rows, ara = durum(); durum_yaz(rows, ara)
    if '--yaz' in a: kaydet_durum(rows, ara); print('yazıldı:', OZEL_DOSYA)
