# N303: TEK HARITA KONTROL ARACI. 8 maddeyi tek komutla olcer (tarayicisiz, statik; RAM hafif).
# Kullanim: python -X utf8 -E araclar/n303_kontrol.py <harita> [--paket KLASOR] [--yuva dosya.json] [--rapor kontrol_raporu.md]
#   <harita>: stage10_tam | harita_stage10_tam | h10t (kisa ad). --yuva: yuva listesini deneme icin degistirir ([[x,y],...] dunya birimi; kalici TABLO YAZMAZ).
#   --paket: madde 8 icin istek/isaretli resim + istem.txt klasoru (yoksa n303/<harita>/, e_paketi_v2/<harita>/, e_paketi/<kisa>/ aranir).
# Cikti: notlar/inceleme/n303/<harita>_kontrol.json + _kontrol.md ; satir: "N. madde -> YESIL/KIRMIZI/OLCULEMEDI + neden". Cikis 0 = hepsi YESIL.
# Maddeler: 1 plakalar (N280) 2 SERT+UYARI (N300 dy>=150 ciftleri) 3 avlu + hayalet kilidi (N299) 4 kopru ayagi (N298 dE onbellegi)
# N329 NOT: F kutusu disindaki turuncu birlesik bilesen esigi 50 px; sentetik test (dolu kare): 60 px KIRMIZI, 120 px KIRMIZI, 200 px KIRMIZI; 150 esiginde 120 px kaciyordu (en kucuk yakalanan ~60 px; gercek h09d lav kipirtilari <=13 px, YESIL)
#           5 bant + HUD (N260/N257 B+ modeli) 6 G8h 7 E kenar uzatma (3:2, genis_resim, e_sablon_kok) 8 istek/isaretli resim + istem.txt bolumleri
import sys, os, re, json, math, subprocess, glob, unicodedata
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yuva_yarar as Y, harita_denetim as HD, harita_paket_f78 as HF, bplus_model as BM, e_paketi_uret as E
import n280_kapsama as K280, duzeltme_olc as DO
KOK = HD.KOK; CIKTI = os.path.join(KOK, 'notlar', 'inceleme', 'n303')
PY = [sys.executable, '-X', 'utf8', '-E']
KISA = {'t': 'tam', 'd': 'donus'}
def ad_coz(a):
    m = re.fullmatch(r'h(\d+)([td])', a)
    if m: return 'stage%d_%s' % (int(m.group(1)), KISA[m.group(2)])
    return re.sub(r'^harita_', '', a)
def kisa(k):
    m = re.fullmatch(r'stage(\d+)_(tam|donus)', k); return 'h%02d%s' % (int(m.group(1)), m.group(2)[0]) if m else k
def fold(s): return unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
def sub(args, tmo=300):
    r = subprocess.run(PY + args, cwd=KOK, capture_output=True, text=True, timeout=tmo); return r.returncode, (r.stdout + r.stderr).strip()
def yesil(ok, neden): return ('YESIL' if ok else 'KIRMIZI', neden)
def kontrol(k, paket=None, yuva_dosya=None):
    hk = 'harita_' + k; dd = HD.veri(); R = {}
    if hk not in dd: raise SystemExit('harita yok: ' + hk)
    d = dict(dd[hk]);
    if yuva_dosya: d['spots'] = [tuple(q) for q in json.load(open(yuva_dosya, encoding='utf-8'))]
    spots = [tuple(q) for q in d['spots']]; mines = set(d.get('mines') or []); pl = [q for i, q in enumerate(spots) if i not in mines]
    # 1 plakalar (N280)
    try:
        mr = Y.menziller(); yas = json.load(open(os.path.join(KOK, 'araclar', 'tablo_yasak.json'), encoding='utf-8')).get(hk, [])
        a = K280.analiz(d, mr, yas); o = a['ozet']; n = o['yuva']
        # yigilma: elips (PLAKA_W+PAY, PLAKA_H+PAY) icinde baska plaka
        kum = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if math.hypot((pl[i][0] - pl[j][0]) / (Y.PLAKA_W + Y.PAY), (pl[i][1] - pl[j][1]) / (Y.PLAKA_H + Y.PAY)) < 1.0]
        menzil_disi = [y['no'] for y in a['yuvalar'] if y['kapsama_pct'] <= 0 or y['yola_uzaklik'] > K280.YOL_UZAK]
        sor = []
        if n < 9: sor.append('plaka %d < 9' % n)
        for kp in a['korumasiz']:
            gor = kp['uzunluk'] * max(0.0, min(1.0, (max(kp['x0'], kp['x1']) - max(0, min(kp['x0'], kp['x1']))) / max(1, abs(kp['x1'] - kp['x0']))))
            if gor >= K280.KORUMASIZ_MIN: sor.append('korumasiz yol parcasi (%d,%d)->(%d,%d): %d br, ekran ici ~%d br (G8a giris payi 270 br; ilk plakaya kadar giris koridoru ise bilgi)' % (kp['x0'], kp['y0'], kp['x1'], kp['y1'], kp['uzunluk'], gor))
        if kum: sor.append('yigilma %s' % kum)
        if menzil_disi: sor.append('menzil disi/yola uzak yuva %s' % menzil_disi)
        ger = [g['no'] for g in a['gereksiz_aday'] if any(('dusuk kapsama' in x or 'yol disi' in x) for x in g['nedenler'])]
        if ger: sor.append('gereksiz (dusuk kapsama/yol disi) %s' % ger)
        ort = [g['no'] for g in a['gereksiz_aday'] if g['no'] not in ger]
        bilgi = ('; bilgi: yedekli/ortusen aday %s (kirmizi sayilmaz)' % ort) if ort else ''
        R[1] = dict(zip(('durum', 'neden'), yesil(not sor, ('; '.join(sor) or 'plaka %d, kapsama min %%%s ort %%%s, korumasiz 0, yigilma 0' % (n, o['kapsama_min'], o['kapsama_ort'])) + bilgi)), olcum=dict(yuva=n, kapsama_min=o['kapsama_min'], kapsama_ort=o['kapsama_ort']))
    except Exception as e: R[1] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 2 SERT + UYARI (N300): |dx|<60 -> |dy|>=150-24|dx|/60 ; UYARI |dx|<80 -> |dy|>=180-54|dx|/80
    sert, uyari = [], []
    for i in range(len(pl)):
        for j in range(i + 1, len(pl)):
            dx = abs(pl[i][0] - pl[j][0]); dy = abs(pl[i][1] - pl[j][1])
            if dx < 60 and dy < 150 - 24 * dx / 60: sert.append((i + 1, j + 1, round(dx), round(dy)))
            elif dx < 80 and dy < 180 - 54 * dx / 80: uyari.append((i + 1, j + 1, round(dx), round(dy)))
    R[2] = dict(durum='KIRMIZI' if sert else 'YESIL', neden=('SERT %s' % sert if sert else 'SERT 0') + ('; UYARI %d cift %s' % (len(uyari), uyari) if uyari else '; UYARI 0'), sert=sert, uyari=uyari)
    # 3 avlu + hayalet kilidi (N299)
    try:
        avlu_var = bool(re.search(r'avlu:', next(t['t'] for kk, t in E.tablo().items() if kk == hk)))
    except Exception: avlu_var = False
    if not avlu_var: R[3] = dict(durum='YESIL', neden='avlu bagli degil (kapsam disi); hayalet kilidi uygulanmaz')
    else:
        c1, o1 = sub(['araclar/avlu_kilit.py']); satir = [l for l in o1.splitlines() if k in l and ('BULGU' in l or 'KIRMIZI' in l or 'kale' in l.lower() or 'kapi' in l.lower())]
        c2, o2 = sub(['araclar/n299_hayalet_kilit.py', k]); gercek = os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'n299', 'cerceve', k + '.json'))
        bul = [l for l in o1.splitlines() if l.startswith(k + ':')]
        ok = (c1 == 0 or not bul) and c2 == 0
        R[3] = dict(durum='YESIL' if ok else 'KIRMIZI', neden=('avlu_kilit %s; hayalet kilidi %s (%s)' % ('temiz' if not bul else bul[:2], 'temiz' if c2 == 0 else o2[-200:], 'GERCEK cerceve' if gercek else 'sentetik cerceve: tautoloji, kol A gercek cerceve JSON verene kadar kesin degil')))
    # N315 madde 3b: kale ayak izi BOYALI avlu zemininde mi (>=%90 icinde, zemin >=%60 dolu, kopru ucu zemin siniri <=20 br)
    if R[3]['durum'] != 'YESIL' or 'avlu bagli degil' not in R[3]['neden']:
        try:
            sys.path.insert(0, os.path.join(KOK, 'araclar')); import n315_kilit as _N315
            ok3b, tx3b = _N315.kontrol(k)
            R[3]['neden'] += ' | 3b boyali zemin: ' + tx3b + (' TEMIZ' if ok3b else ' BULGU')
            if not ok3b: R[3]['durum'] = 'KIRMIZI'
        except Exception as ex_: R[3]['neden'] += ' | 3b hata: %s' % ex_
    # 4 kopru ayagi (N306): kol A'nin olctugu kopru ayagi noktasi (n299/kopru_ayagi/<kisa>.json, 1536x1024 px) -> rampa kontrolu + resimden dE kirpmasi
    R[4] = madde4(k, d)
    # 5 bant + HUD (N260/N257 B+ modeli, 3 ekran)
    try:
        T = E.tablo(); r = BM.tum(T, hk, spots=pl); kot = []
        for ad, v in r.items():
            if v['bad']: kot.append('%s plaka %s tasiyor' % (ad, v['bad']))
            if v['m3px'] > 0: kot.append('%s kale alt HUD girdisi %spx' % (ad, v['m3px']))
        # N335 m5 ek kosul: portre/buyu/hizlandir-duraklat/dalga dugmesi+rozeti kutulari x yuva plakasi (+-125x63) ve kule silueti (200x300, %10) - cevrimdisi kutu tablosu araclar/n335_hud_kutu.json
        try:
            _hk = json.load(open(os.path.join(KOK, 'araclar', 'n335_hud_kutu.json'), encoding='utf-8')); _hud = []
            _m = re.search(r'stage(\d+)_(tam|donus)', k); _kisa = ('h%02d%s' % (int(_m.group(1)), 't' if _m.group(2) == 'tam' else 'd')) if _m else ''
            _cam = os.path.join(KOK, 'araclar', 'hud_cam', 'hud_cam_%s.json' % _kisa); _C = json.load(open(_cam, encoding='utf-8')) if os.path.exists(_cam) else None   # kol A kaydi: gercek oyun kamerasi + gercek Hud kutulari (varsa B+ modeli yerine)
            for ad, v in r.items():
                hd = _hk[ad]; s_ = hd['H'] / 1080.0; z = v['z0r'] * s_
                if _C and ad in _C:   # gercek kamera: css px; z = c.zoom*s, nokta = (x-vx)*cz*s
                    _c = _C[ad]; hd = dict(_c['hud'], o=[tuple(o_) for o_ in _c['hud']['o'] if not (o_[0] == 'container' and abs(o_[3] - o_[4]) < 3 and 0.163 < o_[3] / _c['hud']['H'] < 0.186)]); v = dict(v, vl=_c['v']['vx'], vt=_c['v']['vy'], z0r=_c['v']['cz']); s_ = _c['v']['s']; z = v['z0r'] * s_
                for i, q in enumerate(pl):
                    px, py = (q[0] - v['vl']) * v['z0r'] * s_, (q[1] + 22 - v['vt']) * v['z0r'] * s_
                    sil = (px - 100 * z, py - 260 * z, px + 100 * z, py + 40 * z); plk = (px - 125 * z, py - 63 * z, px + 125 * z, py + 63 * z)
                    for (n, x, y, ww, h2) in hd['o']:
                        ix = max(0, min(sil[2], x + ww) - max(sil[0], x)); iy = max(0, min(sil[3], y + h2) - max(sil[1], y)); ar = ix * iy / max(1, (sil[2] - sil[0]) * (sil[3] - sil[1]))
                        ip = max(0, min(plk[2], x + ww) - max(plk[0], x)) * max(0, min(plk[3], y + h2) - max(plk[1], y)) / max(1, (plk[2] - plk[0]) * (plk[3] - plk[1]))
                        if ip > 0.02 or ar > 0.10: _hud.append('%s G%d %s plaka %.0f%% kule %.0f%%' % (ad, i + 1, n, ip * 100, ar * 100))
                    for j, q2 in enumerate(pl):   # kule Gi, ustundeki plaka Gj'yi ortmesin (|dx|<80, 20<dy<200; kol A n335_hud_eval kurali)
                        qx, qy = (q2[0] - v['vl']) * v['z0r'] * s_, (q2[1] + 22 - v['vt']) * v['z0r'] * s_
                        if j != i and abs(qx - px) < 80 * z and 20 * z < py - qy < 200 * z: _hud.append('%s kule G%d plaka G%d ustunu orter' % (ad, i + 1, j + 1))
            if _hud: kot.append('HUD kutusu/kule-plaka (n335 m5 ek): ' + '; '.join(_hud[:6]) + (' ...(%d)' % len(_hud) if len(_hud) > 6 else ''))
            else: _hudok = ' HUD kutulari (portre/buyu/dalga dugmesi+rozeti) x plaka+kule: 0 carpisma.'
        except Exception as ex_: kot.append('HUD kutu olcumu hata: %s' % repr(ex_)[:80])
        R[5] = dict(durum='KIRMIZI' if kot else 'YESIL', neden='; '.join(kot) or 'B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom %s).%s' % ({a: v['z0'] for a, v in r.items()}, locals().get('_hudok', '')), olcum=r)
    except Exception as e: R[5] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 6 G8h
    try:
        yol = {}
        for i, p in enumerate(d['paths']):
            c = Y.TY.catmull(p) if len(p) > 3 else p; out = []
            for a, b in zip(c, c[1:]):
                n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
            yol[i] = out + [tuple(c[-1])]
        kb = None
        if d.get('ankraj'):
            G = d.get('kale') or 440; ax, ay = d['ankraj']; kb = (ax - 0.115 * G, ay - 0.915 * G, ax + 0.885 * G, ay + 0.085 * G)
        ring = None
        _tk = [x for x in sys.argv if x.startswith('--takim')]
        if _tk and d.get('ankraj'):   # N330: takim modeli (kale+avlu halkasi, n325_tablo.halka); --takim[=G] (varsayilan G = max(kale, 946))
            import n325_tablo as _T25
            _G = float(_tk[0].split('=')[1]) if '=' in _tk[0] else max(float(d.get('kale') or 0), 946.0)
            ring = _T25.halka(d['ankraj'], _G); kb = None
        bos = DO.g8h(pl, yol, kb, (), ring)
        R[6] = dict(durum='KIRMIZI' if bos else 'YESIL', neden=('iki kol arasi bos yuva yeri %d aday, ornek %s' % (len(bos), bos[:3])) if bos else 'iki kol arasinda bos yuva yeri yok')
    except Exception as e: R[6] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 7 E kenar uzatma
    try:
        tx = E.tablo()[hk]; t = tx['t']; gr = re.search(r'genis_resim: ?(-?\d+(?:\.\d+)?)', t); img = tx['img']
        p = os.path.join(KOK, 'assets', img + '.webp'); sor = []
        # N306: iki mod. ZIP ONCESI (TABLO.genis_resim yok): E genisletme dönen resimden sonra; burada yalniz istemde E isi + kenar referansi/sablon planı var mi. RESIM SONRASI (genis_resim var): tam kontrol.
        if (not gr or float(gr.group(1)) <= 0) and '--e-modu=sonra' not in sys.argv:
            pk = (paketler(k, paket) or [None])[0]; ek = []
            if pk and os.path.exists(os.path.join(pk, 'istem.txt')):
                tt = open(os.path.join(pk, 'istem.txt'), encoding='utf-8').read()
                has_job = bool(re.search(r'EXTEND THE FRAME', tt)); has_ref = os.path.exists(os.path.join(pk, '2_kenar_referansi.png')) and os.path.exists(os.path.join(pk, '1_sablon.png'))
                sift = None
                if has_job and has_ref:   # N307: sablon ortasi (1202x802 @167,111) <-> TABLO asset SIFT kok assert (e_sablon_kok.esle_rapor)
                    try:
                        import e_sablon_kok as ESK
                        Aa = ESK.yukle_asset(dict(img=tx['img'])); sb = Image.open(os.path.join(pk, '1_sablon.png')).convert('RGBA'); bg = Image.new('RGBA', sb.size, (0, 0, 0, 255)); bg.alpha_composite(sb)
                        r_ = ESK.esle_rapor(Aa, np.array(bg.convert('RGB'))); bek = 1202.0 / Aa.shape[1]
                        ok_ = r_['oran'] >= 0.90 and abs(r_['olcek'] - bek) <= 0.02 and abs(r_['donme']) < 0.1 and abs(r_['kayma'][0] - 167) <= 4 and (abs(r_['kayma'][1] - 111) <= 4 or abs(Aa.shape[0] * bek - 802) > 6)
                        sift = (ok_, r_, bek)
                    except SystemExit as e_: sift = (False, str(e_), None)
                    except Exception as e_: sift = (False, repr(e_)[:120], None)
                if has_job and has_ref and sift and sift[0]: R[7] = dict(durum='YESIL', neden='E ayni istemde (ZIP ONCESI modu): EXTEND THE FRAME + 1_sablon + 2_kenar_referansi var; SIFT kok assert GECTI: oran %s olcek %s (beklenen %.3f) kayma %s; genis_resim/3:2 kontrolu RESIM SONRASI (--e-modu=sonra)' % (sift[1]['oran'], sift[1]['olcek'], sift[2], sift[1]['kayma']))
                elif has_job and has_ref: R[7] = dict(durum='KIRMIZI', neden='E plani var ama SIFT kok assert BASARISIZ: %s' % (sift[1] if sift else '?'))
                elif False: R[7] = dict(durum='ZIP_ONCESI', neden='MOD ZIP ONCESI: E genisletme resim dondukten sonra (TABLO.genis_resim yok beklenen). Plan var: istemde EXTEND THE FRAME isi + 1_sablon.png + 2_kenar_referansi.png; SIFT kok testi (e_sablon_kok.py) ve 3:2/genis_resim kontrolu RESIM SONRASI (--e-modu=sonra). KARAR: inceleyen')
                else: R[7] = dict(durum='KIRMIZI', neden='TABLO.genis_resim yok ve paket E plani eksik (EXTEND THE FRAME %s, sablon+kenar referansi %s): ZIP ONCESI sayilamaz' % ('var' if has_job else 'YOK', 'var' if has_ref else 'YOK'))
            else: R[7] = dict(durum='ZIP_ONCESI', neden='MOD ZIP ONCESI: TABLO.genis_resim yok; kol A paketi (istem) bulunamadi, plan kontrol edilemedi. KARAR: inceleyen')
            raise StopIteration
        if os.path.exists(p):
            w, h = Image.open(p).size; o = w / h
            if abs(o - 1.5) > 0.015: sor.append('resim orani %.3f (3:2 degil, %dx%d)' % (o, w, h))
        else: sor.append('asset yok: ' + img)
        if not gr or float(gr.group(1)) <= 0: sor.append('TABLO.genis_resim yok/0 (E bagli degil)')
        kk = None
        if not sor:
            c, o_ = sub(['araclar/e_sablon_kok.py', k]); kk = o_.splitlines()[-1][:160] if o_ else ''
            if c != 0: sor.append('e_sablon_kok: ' + kk)
        R[7] = dict(durum='KIRMIZI' if sor else 'YESIL', neden='; '.join(sor) or 'E bagli: 3:2, genis_resim %s; e_sablon_kok %s' % (gr.group(1), kk or 'gecti'))
    except StopIteration: pass
    except Exception as e: R[7] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 8 istek/isaretli resim + istem.txt (N306: sertlestirildi; tek kaynak = kol A paketleri)
    R[8] = madde8(k, paket)
    R[9] = madde9(k, d, pl, paket)
    R[10] = madde10(k, d, hk)
    return R

RENK = {'kirmizi': (255, 0, 0), 'yesil': (0, 220, 0), 'mavi': (0, 90, 255), 'sari': (255, 255, 0), 'turuncu': (255, 140, 0)}
ESKI_RENK = {'camgobegi': (0, 220, 255), 'camgobegi2': (15, 216, 255)}
KATMAN_MIN = 150
SAY = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6}
def paketler(k, paket=None):
    """kol A paketleri: ko10/teslim/tek/<kisa> + e_paketi_v2/kullanici/*harita<NN>_<tur>*. --paket ile tek klasor."""
    if paket: return [paket]
    m = re.fullmatch(r'stage(\d+)_(tam|donus)', k); out = []
    ko = os.environ.get('KOL_A', os.path.join(os.path.dirname(KOK), 'ko10'))
    tek = os.path.join(ko, 'teslim', 'tek', kisa(k))
    if os.path.isdir(tek): return [tek]
    if m:   # tek yoksa kullanici paketlerinin EN YENISI (en buyuk numara)
        g = sorted(glob.glob(os.path.join(ko, 'teslim', 'e_paketi_v2', 'kullanici', '*_harita%02d_%s*' % (int(m.group(1)), m.group(2)))), key=lambda x: int(re.match(r'\d+', os.path.basename(x)).group()))
        if g: return [g[-1]]
    return []
def madde8_paket(kl):
    sor = []; ok = []; png = glob.glob(os.path.join(kl, '*.png')) + glob.glob(os.path.join(kl, '*.jpg'))
    isr = [f for f in png if re.search(r'isaret', fold(os.path.basename(f))) and not f.endswith('.oncesi')]
    ist_r = [f for f in png if f not in isr and re.match(r'(1_|2_)', os.path.basename(f))]
    if not ist_r: sor.append('istek resmi (1_*) yok')
    it = os.path.join(kl, 'istem.txt')
    if not os.path.exists(it): sor.append('istem.txt yok'); return sor, ok
    t = open(it, encoding='utf-8').read(); tf = fold(t)
    # bolumler
    ana = re.split(r'\n(?=(?:INPUTS|TASK|REMOVE\b|ADD\b|BRIDGE FOOT|FORBIDDEN|OUTPUT FILE NAME|GHOST|EXTEND)[^\n]*)', '\n' + t)
    bol = [b.strip('\n') for b in ana if b.strip()]
    bas = [re.match(r'([A-Z ]+)', b).group(1).strip() for b in bol]
    # FORBIDDEN en sonda (yalniz OUTPUT FILE NAME ondan sonra olabilir)
    if 'FORBIDDEN' not in bas: sor.append('FORBIDDEN bolumu yok')
    else:
        i = bas.index('FORBIDDEN'); son = [x for x in bas[i + 1:] if x != 'OUTPUT FILE NAME']
        if son: sor.append('FORBIDDEN en sonda degil (sonra: %s)' % son)
    # isaretli resim: renk katmanlari
    rg = {}; kirmizi_xy = []
    if not isr: sor.append('isaretli resim (3_*isaretli*) yok')
    else:
        a = np.asarray(Image.open(isr[0]).convert('RGB')).astype(int)
        # N329: renk sayimi 1_sablon'a gore EKLENEN piksellerde (resmin kendi turuncusu/lavi/atesi sayilmaz; ekleme dis F kutusunda turuncu yine KIRMIZI)
        ekl = None
        sb = [f for f in png if os.path.basename(f).startswith('1_')]
        if sb:
            try:
                b0 = np.asarray(Image.open(sb[0]).convert('RGB')).astype(int)
                if b0.shape == a.shape: ekl = (np.abs(a - b0).max(2) > 12)
            except Exception: ekl = None
        for ad, c in list(RENK.items()) + list(ESKI_RENK.items()):
            mk = (np.abs(a - np.array(c)) <= 12).all(2)
            if ad == 'turuncu' and ekl is not None: mk = mk & ekl
            rg[ad] = int(mk.sum())
            if ad == 'kirmizi' and rg[ad] >= KATMAN_MIN:
                import cv2
                n, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(mk.astype(np.uint8), np.ones((9, 9), np.uint8)))
                kirmizi_xy = [tuple(map(int, cen[i])) for i in range(1, n) if st[i, 4] >= 150]
            if ad == 'turuncu' and rg[ad] >= KATMAN_MIN:
                ys, xs = np.nonzero(mk); tur_bb = (int(xs.min()), int(ys.min()), int(xs.max()), int(ys.max())); tur_mask = mk
        # renk sozlugu: istemde anlatilan renk <-> resimdeki katman
        sozluk = [('kirmizi', r'\bred\b', 'kirmizi X = kaldirilacak plaka'), ('yesil', r'\bgreen\b', 'yesil daire = yeni plaka'), ('mavi', r'\bblue\b', 'mavi cerceve = hayalet/alan'), ('sari', r'\byellow\b', 'SARI ince cizgi = mevcut avlu cizgisi'), ('turuncu', r'\borange\b', 'turuncu = YALNIZ F/rampa')]
        for ad, rx, anl in sozluk:
            var = rg.get(ad, 0) >= (60 if ad == 'sari' else KATMAN_MIN); an = bool(re.search(rx, t, re.I))
            if var and not an: sor.append('resimde %s katman var (%d px) ama istemde anlatilmiyor (%s)' % (ad, rg[ad], anl))
            if an and not var and ad in ('mavi', 'sari', 'turuncu'): sor.append('istem %s katmanini anlatiyor ama resimde yok (%s)' % (ad, anl))
        for ad in ESKI_RENK:
            if rg.get(ad, 0) >= KATMAN_MIN: sor.append('sozluk disi renk: cam gobegi katman %d px (avlu cizgisi SARI olmali)' % rg[ad]); break
        if re.search(r'(thin )?orange outline\s*=\s*the current', t, re.I) or re.search(r'cyan outline', t, re.I) and rg.get('sari', 0) < KATMAN_MIN: sor.append('istem avlu cizgisini turuncu/cyan diye tanimliyor; SARI ince cizgi olmali')
        if rg.get('turuncu', 0) >= KATMAN_MIN:
            m = re.search(r'ORANGE rectangle[^(]*\((\d+), ?(\d+)\)\s*to\s*\((\d+), ?(\d+)\)', t)
            if not m: sor.append('turuncu katman var ama istemde F dikdortgeni koordinati yok')
            else:
                x0, y0, x1, y1 = map(int, m.groups()); ys, xs = np.nonzero(tur_mask); disk = ~((xs >= x0 - 6) & (xs <= x1 + 6) & (ys >= y0 - 6) & (ys <= y1 + 6))
                # N329: F kutusu disindaki turuncu yalniz BIRLESIK bilesen (dilate 9x9) >=50 px ise (en kucuk yakalanan: 60 px test isareti; 150 esiginde 120 px kacıyordu) sayilir (resmin kendi lav/ates kipirtilari ve serpinti pikselleri sayilmaz; eklenen daire/dikdortgen buyuktur)
                import cv2
                _o = np.zeros(tur_mask.shape, np.uint8); _o[ys[disk], xs[disk]] = 1
                _n, _l, _st, _c = cv2.connectedComponentsWithStats(cv2.dilate(_o, np.ones((9, 9), np.uint8)))
                dis = int(sum(int(((_l == i) & (_o > 0)).sum()) for i in range(1, _n) if int(((_l == i) & (_o > 0)).sum()) >= 50))
                if dis > 40: sor.append('turuncu katmanin %d px F/rampa dikdortgeninin (%d,%d)-(%d,%d) DISINDA (turuncu YALNIZ F/rampa)' % (dis, x0, y0, x1, y1))
    # REMOVE paragraflari
    rem = [b for b in bol if b.startswith('REMOVE')]
    for b in rem:
        xy = re.findall(r'\((\d+), ?(\d+)\)', b)
        if not xy: sor.append('REMOVE basligi koordinatsiz: "%s"' % b[:60])
        if not re.search(r'repaint|plain ground|natural ground', b, re.I): sor.append('REMOVE paragrafinda doldur (repaint ... plain ground) cumlesi yok: "%s"' % b[:60])
        if not re.search(r'removed|remove', b, re.I): sor.append('REMOVE paragrafinda kaldirma cumlesi yok')
    ref = [(int(x), int(y)) for b in rem for x, y in re.findall(r'RED X at Image 3 \((\d+), ?(\d+)\)', b)]
    if isr:
        # N306: bagli bilesen sayimi iki halka birbirine degince birlesir -> REMOVE koordinatlarindan (r=45) talep et, kalan kirmizi bilesenler = istemde olmayan X
        a_ = np.asarray(Image.open(isr[0]).convert('RGB')).astype(int); mk = (np.abs(a_ - np.array(RENK['kirmizi'])).max(2) <= 12); yy_, xx_ = np.mgrid[0:mk.shape[0], 0:mk.shape[1]]
        eslesen = 0; kalan = mk.copy()
        for q in ref:
            yak = (xx_ - q[0]) ** 2 + (yy_ - q[1]) ** 2 <= 80 ** 2
            if int((mk & yak).sum()) >= 100: eslesen += 1
            else: sor.append('REMOVE (%d,%d) cevresinde (80 px) kirmizi X pikseli yok' % q)
            kalan &= ~yak
        import cv2
        n_, lab_, st_, _c = cv2.connectedComponentsWithStats(cv2.dilate(kalan.astype(np.uint8), np.ones((9, 9), np.uint8))); fazla = [(int(_c[i][0]), int(_c[i][1])) for i in range(1, n_) if st_[i, 4] >= 150]
        if fazla: sor.append('resimde istemde olmayan %d kirmizi X/halka: %s' % (len(fazla), fazla[:4]))
        kirmizi_xy = ref[:eslesen] + fazla
    # TASK is sayisi
    tk = next((b for b in bol if b.startswith('TASK')), None)
    if not tk: sor.append('TASK bolumu yok')
    else:
        mm = re.match(r'TASK \(([a-z]+) jobs?', tk, re.I); ilan = SAY.get(mm.group(1).lower()) if mm else None
        liste = len(re.findall(r'(?m)^\d+\.', tk)) + sum(1 for b in bol if re.match(r'(REMOVE|ADD|BRIDGE FOOT|GHOST)', b))
        if ilan is None: sor.append('TASK baslikta is sayisi (one/two/three jobs) yok')
        elif ilan != liste: sor.append('TASK %d is diyor, listelenen is %d (numarali %d + REMOVE/ADD/BRIDGE FOOT paragraflari)' % (ilan, liste, len(re.findall(r'(?m)^\d+\.', tk))))
    # kopru ayagi / hayalet / E
    if not re.search(r'BRIDGE FOOT', t): sor.append('BRIDGE FOOT bolumu yok')
    if re.search(r'GHOST', t, re.I) is None and os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'n299', 'cerceve', os.path.basename(kl) + '.json')): sor.append('hayalet bolumu yok')
    if os.path.exists(os.path.join(kl, '2_kenar_referansi.png')) and not re.search(r'EXTEND THE FRAME', t): sor.append('E: kenar referansi var ama "EXTEND THE FRAME" isi yok')
    # N327 (kullanici kurali): 'YOUR ARTISTIC JUDGEMENT' bolumu + haritaya/parcaya ozel LOCKED listesi + 'AFTER THE IMAGE' (Turkce <=5 satir) OUTPUT'tan hemen once; yoksa KIRMIZI
    mj = re.search(r'(?m)^YOUR ARTISTIC JUDGEMENT[^\n]*$', t)
    TESLIM = os.path.basename(kl.rstrip('/\\')).replace('_onhazirlik','') in ('h04d','h10t','h10d','h07d','h09t','h11t','h15t') or re.search(r'n303zip_\w+[/\\](h04d|h10t|h10d|h07d|h09t|h11t|h15t)$', kl.replace('\\','/'))
    if not mj and TESLIM: ok.append('N327: TESLIM EDILDI (kural oncesi): yeni kural uygulanmaz')
    elif not mj: sor.append('N327: "YOUR ARTISTIC JUDGEMENT" bolumu yok')
    else:
        alt = t[mj.end():]; mo = re.search(r'(?m)^(OUTPUT FILE NAME|OUTPUT\b|FORBIDDEN)', alt)
        bolge = alt[:mo.start()] if mo else alt
        ml = re.search(r'(?im)^LOCKED[^\n]*', bolge)
        if not ml: sor.append('N327: JUDGEMENT icinde "LOCKED" listesi yok')
        else:
            lk = fold(bolge[ml.start():])
            parca = bool(re.search(r'transparen|alpha', t, re.I)) and not re.search(r'REMOVE|BRIDGE FOOT', t)
            kal = ['outline', 'position', 'scale', 'transparen'] if parca else ['path', 'plate', 'castle', 'frame', 'size', 'file name']
            esk = {'path': ('path', 'road'), 'plate': ('plate', 'build spot', 'platform'), 'castle': ('castle', 'courtyard', 'empty'), 'frame': ('frame', 'border', 'edge'), 'size': ('size', 'resolution', 'px'), 'file name': ('file name', 'filename')}
            yok = [x for x in kal if not any(w in lk for w in esk.get(x, (x,)))]
            if yok: sor.append('N327: LOCKED listesinde eksik kalem: %s (%s istemi)' % (yok, 'parca' if parca else 'harita'))
        if 'in Turkish' not in bolge and 'Turkish' not in bolge: sor.append('N327: "AFTER THE IMAGE" Turkce yazim talimati yok (<=5 satir)')
        elif not re.search(r'at most 5|max(imum)? 5|5 (short )?lines', bolge, re.I): sor.append('N327: Turkce notun <=5 satir siniri yok')
    if not sor: ok.append('istem %d bolum, renk katmanlari %s, kirmizi X %d (hepsi eslesti + doldur), FORBIDDEN en sonda' % (len(bol), {a: n for a, n in rg.items() if n >= KATMAN_MIN}, len(kirmizi_xy)))
    return sor, ok
def madde9(k, d, pl, paket=None):
    """N330: plaka yerlesimi (oyuncu gozu). (a) plaka elipsi yol seridine DEGMEZ (yol ortasi/elips normalize mesafe >= 1.1; 1.5 onayli haritalari da kirmizi yapiyordu, yarim-plaka boslugu olculuyor ama esik gevsek);
    (b) plaka + kule silueti (120 br yukari) kale halkasini ortmez; (c) plaka kale halkasina >= 20 br; (d) paket varsa: 1_sablon'da plaka altinda ates/lav (turuncu-kirmizi parlak >%3) ya da cok koyu zemin (>%50) yok.
    NOT: (d) heuristik (kratar/kapi ici/dikili tas icin dogrudan sinif yok); kirmizi birim testleri yalniz geometri + ates icin dogrulandi."""
    try:
        sp = list(pl); pk = None
        if paket:
            pk = (paketler(k, paket) or [None])[0]
            if pk and os.path.exists(os.path.join(pk, 'yuva_dunya.json')): sp = [tuple(q) for q in json.load(open(os.path.join(pk, 'yuva_dunya.json'), encoding='utf-8'))]
        yol = []
        for p in d['paths']:
            c = Y.TY.catmull(p) if len(p) > 3 else p
            for a, b in zip(c, c[1:]):
                n = max(1, int(math.dist(a, b) // 10)); yol += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
        yol = np.array(yol); W, Hh = Y.PLAKA_W / 2, Y.PLAKA_H / 2; sor = []
        ring = None
        if d.get('ankraj'):
            import n325_tablo as _T25
            ring = _T25.halka(d['ankraj'], max(float(d.get('kale') or 0), 946.0)); _rp = DO._HP(ring)
        th = np.linspace(0, 2 * np.pi, 48, endpoint=False)
        for i, (x, y) in enumerate(sp, 1):
            dm = float((np.hypot((yol[:, 0] - x) / W, (yol[:, 1] - y) / Hh)).min())
            if dm < 1.1: sor.append('G%d yola DEGIYOR: yol ortasi elips kenarina normalize %.2f (<1.1; onayli haritalar 1.13-1.5 araliginda; 1.0 = elips kenari)' % (i, dm))
            if ring is not None:
                e = np.c_[x + W * np.cos(th), y + Hh * np.sin(th)]
                if _rp.contains_points(e).any(): sor.append('G%d kale halkasinin ICINDE/uzerinde' % i)
                else:
                    dr = float(min(np.hypot(*(ring - q).T).min() for q in e))
                    if dr < 20: sor.append('G%d kale halkasina %.0f br (>=20 gerekli)' % (i, dr))
                    bx = np.array([[x + W * a, y - Hh * b] for a in (-1, 0, 1) for b in (0, 1.0, 2.13)])   # kule silueti ~120 br yukari
                    if _rp.contains_points(bx).any(): sor.append('G%d + kule silueti kale halkasini ortuyor' % i)
        if pk and os.path.exists(os.path.join(pk, '1_sablon.png')) and os.path.exists(os.path.join(pk, 'yuva.json')):
            import cv2
            yp = json.load(open(os.path.join(pk, 'yuva.json'), encoding='utf-8'))['yuva_px']; sb = Image.open(os.path.join(pk, '1_sablon.png')).convert('RGBA'); bg = Image.new('RGBA', sb.size, (0, 0, 0, 255)); bg.alpha_composite(sb)
            A = np.asarray(bg.convert('RGB')).astype(float); g = cv2.cvtColor(A.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(float)
            for i, (x3, y3) in enumerate(yp, 1):
                m = np.zeros(g.shape, np.uint8); cv2.ellipse(m, (int(x3 * 1203 / 1536 + 166), int(y3 * 802 / 1024 + 111)), (36, 20), 0, 0, 360, 1, -1); m = m > 0
                fire = ((A[..., 0] > 190) & (A[..., 1] > 60) & (A[..., 1] < 170) & (A[..., 2] < 90))[m].mean(); dark = (g < 45)[m].mean()
                if fire > 0.03: sor.append('G%d altinda ates/lav benzeri parlak turuncu %%%.0f' % (i, 100 * fire))
                if dark > 0.5: sor.append('G%d altinda cok koyu zemin (krater/cukur/duvar golgesi?) %%%.0f' % (i, 100 * dark))
        return dict(durum='KIRMIZI' if sor else 'YESIL', neden='; '.join(sor[:8]) + (' (+%d)' % (len(sor) - 8) if len(sor) > 8 else '') if sor else '%d plaka: yola >=yarim plaka, kale halkasina >=20 br, kule silueti halkayi ortmuyor%s' % (len(sp), ', altinda ates/koyu zemin yok' if pk else ''))
    except Exception as e: return dict(durum='OLCULEMEDI', neden=repr(e)[:160])
def madde10(k, d, hk, yol_basi=None):
    """N333: dogus noktasi (yol basi) iki olcu. (a) oyun alani (0..2304 x 0..1296 dunya) DISINDA mi (icerideyse KIRMIZI). (b) 3 ekranda (667x375, 844x390, 1050x450) B+ acilis kamerasinin (bplus_model.acilis: vl,vt,z0r) GORUNEN dikdortgeninin disinda mi; ustteki menu bandi (110) ve alt HUD bandi (150) gorunen sayilmaz; icerideyse UYARI olarak kac br ICERIDE oldugu yazilir (durum a'ya gore). Kol A kendi ekran basina kadraj olcumu yapar; E bagli haritalarda B+ acilisi E resminin tamamini gosterir (gorunen ~3678 br) => (b) onayli haritalarda da icerde cikar."""
    try:
        sor = []; uy = []
        bas = yol_basi or [p[0] for p in d['paths']]
        for i, (x, y) in enumerate(bas):
            if 0 <= x <= 2304 and 0 <= y <= 1296: sor.append('(a) yol %d basi (%.0f,%.0f) oyun alani ICINDE' % (i + 1, x, y))
        try:
            v = BM.veri(E.tablo(), hk)
            for ad, w, h in BM.SC:
                W = 1080.0 * w / h; a = BM.acilis(v['tb'], v['spots'], v['castle'], v['alan'], W, 1080.0); z = a['z0r']; vl, vt = a['vl'], a['vt']; vr, vb = vl + W / z, vt + 1080.0 / z
                for i, (x, y) in enumerate(bas):
                    if vl < x < vr and vt + 110 / z < y < vb - 150 / z:
                        ic_ = min(x - vl, vr - x, y - vt - 110 / z, vb - 150 / z - y); uy.append('(b) %s yol %d basi gorunen alanda, kenardan %.0f br icerde' % (ad, i + 1, ic_))
        except Exception as e_: uy.append('(b) olculemedi: ' + repr(e_)[:80])
        n = '; '.join(sor[:4]) if sor else '(a) %d yol basi oyun alani disinda' % len(bas)
        n += ' | ' + ('; '.join(uy[:5]) + (' (+%d)' % (len(uy) - 5) if len(uy) > 5 else '') if uy else '(b) 3 ekranda gorunen alanin disinda')
        return dict(durum='KIRMIZI' if sor else 'YESIL', neden=n)
    except Exception as e: return dict(durum='OLCULEMEDI', neden=repr(e)[:160])
def madde8(k, paket=None):
    pk = paketler(k, paket)
    if not pk: return dict(durum='KIRMIZI', neden='kol A paketi bulunamadi (aranan: ko10/teslim/tek/%s, teslim/e_paketi_v2/kullanici/*harita*)' % kisa(k))
    tum = []; kirmizi = False
    for kl in pk:
        sor, ok = madde8_paket(kl); ad = os.path.relpath(kl, os.path.dirname(KOK)).replace('\\', '/')
        tum.append('[%s] %s' % (ad, ('KIRMIZI: ' + ' | '.join(sor)) if sor else 'YESIL: ' + ' '.join(ok)))
        kirmizi |= bool(sor)
    return dict(durum='KIRMIZI' if kirmizi else 'YESIL', neden=' ;; '.join(tum))

def lab_(rgb):
    c = np.array(rgb, float) / 255; c = np.where(c > 0.04045, ((c + 0.055) / 1.055) ** 2.4, c / 12.92)
    M = np.array([[0.4124, 0.3576, 0.1805], [0.2126, 0.7152, 0.0722], [0.0193, 0.1192, 0.9505]]); xyz = M @ c / np.array([0.95047, 1, 1.08883])
    f = np.where(xyz > 0.008856, np.cbrt(xyz), 7.787 * xyz + 16 / 116); return np.array([116 * f[1] - 16, 500 * (f[0] - f[1]), 200 * (f[1] - f[2])])
def madde4(k, d):
    ko = os.environ.get('KOL_A', os.path.join(os.path.dirname(KOK), 'ko10'))
    f = next((p for p in (os.path.join(ko, 'notlar', 'inceleme', 'n299', 'kopru_ayagi', kisa(k) + '.json'), os.path.join(KOK, 'notlar', 'inceleme', 'n299', 'kopru_ayagi', kisa(k) + '.json')) if os.path.exists(p)), None)
    if not f: return dict(durum='OLCULEMEDI', neden='kol A kopru ayagi olcumu yok: notlar/inceleme/n299/kopru_ayagi/%s.json' % kisa(k))
    j = json.load(open(f, encoding='utf-8')); F = j['kopru_ayagi_resim_px']; tol = j.get('tolerans_px', 15); sor = []; bil = []
    yy = j.get('tablo_yol_sonu_px')
    if yy:
        dd = math.hypot(F[0] - yy[0], F[1] - yy[1]); bil.append('F-yol sonu %.0f px' % dd)
        if dd > 40: sor.append('kopru ayagi F (%d,%d) TABLO yol sonundan (%d,%d) %.0f px uzak (>40): rampa/yol ucu tutmuyor' % (F[0], F[1], yy[0], yy[1], dd))
    # resimden dE: yol rengi (yol sonundan ~40 dunya birimi geri) <-> F zemini (stat; tarayici/kale sprite'i yok)
    try:
        pk = os.path.join(ko, 'teslim', 'tek', kisa(k), '1_resim.png'); im = None
        if os.path.exists(pk): im = Image.open(pk).convert('RGB')
        else:
            tb = E.tablo()['harita_' + k]; pa = os.path.join(KOK, 'assets', tb['img'] + '.webp')
            if os.path.exists(pa):
                im = Image.open(pa).convert('RGB')
                if abs(im.width / im.height - 1.5) > 0.02: im = None
                else: im = im.resize((1536, 1024))
        if im is None or not yy: bil.append('dE: resim/yol sonu yok (olculmedi)')
        else:
            if im.size != (1536, 1024): im = im.resize((1536, 1024))
            a = np.asarray(im).astype(float); ends = [pp[-1] for pp in d['paths']]; e0 = min(ends, key=lambda q: math.hypot((q[0] + 288) / 1.875 - yy[0], (q[1] + 432) / 1.875 - yy[1]))
            sh = (yy[0] - (e0[0] + 288) / 1.875, yy[1] - (e0[1] + 432) / 1.875); pth = [p for p in d['paths'] if p[-1] == e0][0]
            # yol: sondan ~70 dunya birimi geri nokta
            acc = 0; q = pth[-1]
            for i in range(len(pth) - 1, 0, -1):
                acc += math.dist(pth[i], pth[i - 1]); q = pth[i - 1]
                if acc >= 70: break
            qx, qy = (q[0] + 288) / 1.875 + sh[0], (q[1] + 432) / 1.875 + sh[1]
            def yama(x, y, r=5): X, Y = int(x), int(y); return a[max(0, Y - r):Y + r, max(0, X - r):X + r].reshape(-1, 3).mean(0)
            de = float(np.linalg.norm(lab_(yama(qx, qy)) - lab_(yama(F[0], F[1]))))
            bil.append('dE yol(70 br geri)-F zemini %.1f (esik 12; resim kirpmasi, kale sprite yok)' % de)
            if de > 12: sor.append('dE yol-F zemini %.1f > 12 (yol ile kopru ayagi zemini renk/doku olarak uyumsuz: tas gecis boyanmali)' % de)
    except Exception as e: bil.append('dE olculemedi: %r' % e)
    return dict(durum='KIRMIZI' if sor else 'YESIL', neden=('; '.join(sor) + ' | ' if sor else '') + 'F=(%d,%d) tol %s px (%s); %s' % (F[0], F[1], tol, os.path.relpath(f, os.path.dirname(KOK)).replace('\\', '/') , '; '.join(bil)))

def bot_ozet(klasor, sid):
    """N307 (c2): bot telemetrisi (bot32 --tel): 3 tohum normal; giris sizmasi = kacak (kaleye varan yer duskani) toplami; k_min = kol B n301 min_normal (varsa)."""
    fs = sorted(glob.glob(os.path.join(klasor, '*_b%d_z1.0_t*_d1.json' % sid)))
    if not fs: return None
    ucan = set(re.findall(r'"id": "([a-zA-Z0-9]+)"[^\n]*?"flying": ?(?:!0|true)', open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()))
    o = dict(kosu=len(fs), gecti=0, kale=[], kacak=0, kacak_hava=0, kale_hasar_yer=0, kale_hasar_hava=0, sizan_dalga=0)
    for f in fs:
        d = json.load(open(f, encoding='utf-8')); sn = d.get('sonuc', {}); o['kale'].append('%s/%s' % (sn.get('kale'), sn.get('kaleMax'))); o['gecti'] += int(sn.get('kale', 0) > 0 and sn.get('dalga', 0) >= len(d.get('dalga', [])) - 1)
        for tur, v in (d.get('dusman') or {}).items():
            o['kacak_hava' if tur in ucan else 'kacak'] += v.get('kacak', 0)
            if v.get('kaleHasar', 0): o['kale_hasar_hava' if tur in ucan else 'kale_hasar_yer'] += v['kaleHasar']
        o['sizan_dalga'] += sum(w.get('sizan', 0) for w in d.get('dalga', []))
    kmin = None
    for f in glob.glob(os.path.join(os.path.dirname(klasor), '..', 'n301', 'b%d_sonuc.json' % sid)) + glob.glob(os.path.join(os.path.dirname(klasor), 'n301', 'b%d_sonuc.json' % sid)):
        kmin = json.load(open(f, encoding='utf-8')).get('min_normal'); break
    o['k_min'] = kmin; return o
AD = {10: 'dogus noktasi kadraj disi (N333)', 9: 'plaka yerlesimi (N330 oyuncu gozu)', 1: 'plakalar (N280)', 2: 'SERT+UYARI (N300)', 3: 'avlu + hayalet kilidi (N299)', 4: 'kopru ayagi (N298)', 5: 'bant + HUD (N260/N257)', 6: 'G8h', 7: 'E kenar uzatma', 8: 'istek/isaretli resim + istem.txt'}
def main():
    a = [x for x in sys.argv[1:]]; paket = yuva = None
    if '--paket' in a: i = a.index('--paket'); paket = a[i + 1]; del a[i:i + 2]
    rapor = None; bot = None; zipf = None
    if '--zip' in a: i = a.index('--zip'); zipf = a[i + 1]; del a[i:i + 2]
    if '--bot' in a: i = a.index('--bot'); bot = (a[i + 1], int(a[i + 2])); del a[i:i + 3]
    if '--rapor' in a: i = a.index('--rapor'); rapor = a[i + 1]; del a[i:i + 2]
    if '--yuva' in a: i = a.index('--yuva'); yuva = a[i + 1]; del a[i:i + 2]
    if not a: raise SystemExit(__doc__)
    k = ad_coz(a[0]); zip_sor = []
    if zipf:   # N309 kural: kullanici ZIP'ine yalniz ChatGPT girdileri (png/jpg + istem.txt); kontrol_raporu.md / kol_a_olcum_notu.md ZIP'e girmez (klasorde ayri)
        import zipfile, tempfile
        z = zipfile.ZipFile(zipf); ad_ = [os.path.basename(n) for n in z.namelist() if not n.endswith('/')]
        yasak = [n for n in ad_ if not re.search(r'\.(png|jpg|jpeg)$', n, re.I) and n != 'istem.txt']
        if yasak: zip_sor.append('ZIP icinde ChatGPT girdisi olmayan dosya: %s (yalniz png/jpg + istem.txt)' % yasak)
        if paket is None:
            tmp = tempfile.mkdtemp(prefix='n303zip_'); z.extractall(tmp); paket = tmp
            alt = [d for d in os.listdir(tmp) if os.path.isdir(os.path.join(tmp, d))]
            if alt and not os.path.exists(os.path.join(tmp, 'istem.txt')): paket = os.path.join(tmp, alt[0])
    R = kontrol(k, paket, yuva); os.makedirs(CIKTI, exist_ok=True)
    if zip_sor: R[8] = dict(durum='KIRMIZI', neden=' | '.join(zip_sor) + ' | ' + R[8]['neden'])
    elif zipf: R[8]['neden'] += ' | ZIP icerigi yalniz ChatGPT girdileri (png/jpg + istem.txt)'
    # N309: onayli G8h istisnasi (inceleyen/kullanici karari; arac yalniz gerekce satirini yazar)
    G8H_IST = {'stage11_tam': 'kripta catisi yuva alamaz (G8h bos yer kripta catisinda); bot 3/3 kale 30/30'}
    if R.get(6, {}).get('durum') == 'KIRMIZI' and k in G8H_IST: R[6] = dict(durum='ISTISNA', neden='madde 6 G8h istisna ONAYLI: %s | ham bulgu: %s' % (G8H_IST[k], R[6]['neden']))
    if bot:
        bo = bot_ozet(*bot)
        if bo is None: R[1]['neden'] += ' | bot verisi yok (%s)' % bot[0]
        else:
            ok_b = bo['kosu'] >= 3 and bo['gecti'] == bo['kosu'] and bo['kacak'] == 0 and bo['kale_hasar_yer'] == 0
            R[1]['bot'] = bo
            if R[1]['durum'] == 'KIRMIZI' and ok_b:
                R[1]['durum'] = 'ISTISNA'; R[1]['neden'] = 'madde 1 istisna: bot sizinti 0, k_min=%s (%d tohum normal gecti, kale %s, yer kacak %d, yer-duskani kale hasari %d, ucan (kapi/yol disi) kacak %d hasar %d); yerlesim bulgusu: %s' % (bo['k_min'] if bo['k_min'] is not None else 'n301 yok', bo['kosu'], bo['kale'], bo['kacak'], bo['kale_hasar_yer'], bo['kacak_hava'], bo['kale_hasar_hava'], R[1]['neden'][:260])
            else: R[1]['neden'] += ' | bot: %d tohum, gecti %d, kacak %d, yer hasari %d (istisna KOSULU YOK)' % (bo['kosu'], bo['gecti'], bo['kacak'], bo['kale_hasar_yer'])
    json.dump(dict(harita=k, yuva_override=yuva, maddeler={str(i): dict(ad=AD[i], **R[i]) for i in R}), open(os.path.join(CIKTI, k + '_kontrol.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    L = ['# N303 kontrol: %s%s' % (k, ' (yuva deneme: %s)' % yuva if yuva else ''), '', '| madde | durum | neden |', '|---|---|---|'] + ['| %d. %s | %s | %s |' % (i, AD[i], R[i]['durum'], R[i]['neden'].replace('|', '/')) for i in sorted(R)]
    open(os.path.join(CIKTI, k + '_kontrol.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    if rapor: open(rapor, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    for i in sorted(R): print('%d. %s -> %s: %s' % (i, AD[i], R[i]['durum'], R[i]['neden']))
    sys.exit(0 if all(R[i]['durum'] in ('YESIL', 'ZIP_ONCESI', 'ISTISNA') for i in R) else 1)
if __name__ == '__main__': main()
