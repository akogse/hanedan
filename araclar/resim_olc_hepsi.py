# N209: gelen harita resminin TÜM ölçümü tek komutla (N205 adımları), insan adımsız; oyun deposuna/TABLO'ya/assets'e YAZMAZ (salt okunur):
#   oyun içi adımlar için resim + TABLO verisi bellekte bir KAPLAMA sunucusunda (index.html yamalı kopya + assets/<img>.webp yerine gelen resim) sunulur.
# Kullanım: python -X utf8 -E araclar/resim_olc_hepsi.py <harita> <resim.png> [--tuval 21x9] [--duzen duzen.json] [--recete r.json] [--sid=N]
#                                                         [--cikti klasor] [--atla=oyun,bot,tint] [--bot=normal|orta|yok]
#   <harita>: TABLO anahtarı (harita_stage12_donus) | kısa ad s12d / s1t / s3_tam / s3_donus | paket klasörü adı (s3_tam: --duzen yoksa notlar/inceleme/paket11/<ad>/duzen.json aranır)
#   --tuval 21x9: yeni 21:9 tuval krokili resim (araclar/tuval.py); yoksa eski 3x2 (s12d, s1t eski resimler bozulmaz)
#   --duzen: kroki kılavuzu (harita_paket duzen.json: yol{ad:[[x,y]]} yuvalar ankraj, DÜNYA birimi); yoksa kılavuz = TABLO'daki şimdiki yol/yuva
#   --alan=a,b: kamera bandı (TABLO.alan) yaması (yeni krokide yuva/kule tepesi üst çubuğa girerse ust_guvenli ihlalini giderecek değeri denemek için; varsayılan TABLO'daki)
#   --recete: elle/önceden çıkarılmış reçete (harita_baglama.resimden); yoksa OTOMATİK reçete (kılavuz çevresinde resimden ölçülen yol ekseni + plaka şablonu)
# Adımlar (hepsi baglama_sonuc_<harita>.md'ye): 1 oturt + reçete + resimden yol/yuva/ankraj  2 G8 (harita_g8)  3 yapılabilirlik (yuva sayısı/aralık/kenar payı 4 oran, kale yerleşimi)
#   4 resim denetimi (plaka karşıtlığı, yol sonu)  5 kroki-resim fark tablosu  6 oyun içi: güvenli alan (ust_guvenli_olc, 4 oran)  7 oyun içi savaş karesi 19,5:9 + 4:3 (yeni4_kare)
#   8 kale_tint (kale/çevre luminansı önerisi)  9 bot32 (normal, ilk zaferde durur).  Tek tarayıcı, sıralı, BelowNormal; adımlardan biri çökerse diğerleri sürer.
# Sınırlar: bkz. araclar/tuval.py ve rapor sonundaki "Sınırlar".
import copy, functools, json, math, os, re, subprocess, sys, tempfile, threading, time
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import tuval as TU
import harita_denetim as HD, harita_baglama as BG, harita_g8 as G8, harita_tuval as TV, tablo_yerlesim as TY, yuva_yarar as Y, harita_genislet as HG
import kalite_gecidi as K
try:
    import ctypes; ctypes.windll.kernel32.SetPriorityClass(ctypes.windll.kernel32.GetCurrentProcess(), 0x4000)
except Exception: pass
KOK = K.KOK; PY = [sys.executable, '-X', 'utf8', '-E']; ARAC = os.path.join(KOK, 'araclar'); T0 = time.time()

def log(*a): print('[%4ds]' % (time.time() - T0), *a, flush=True)
def bayrak(ad, v=None, a=None):
    a = sys.argv[1:] if a is None else a
    for i, x in enumerate(a):
        if x == '--' + ad and i + 1 < len(a): return a[i + 1]
        if x.startswith('--' + ad + '='): return x.split('=', 1)[1]
    return v

# ---------- harita adı / sefer bölümü çözümü ----------
def coz(ad):
    """-> (anahtar, tur, no). s12d/s1t/s3_tam/s3_donus/harita_stage3_tam/ stage3_tam"""
    m = re.match(r'^(?:harita_)?(?:stage|s)(\d+)[_]?(t|tam|d|donus)$', ad)
    if not m: raise SystemExit('harita adı anlaşılmadı: %r (s12d, s1t, s3_tam, harita_stage12_donus)' % ad)
    no = int(m.group(1)); tur = 'tam' if m.group(2) in ('t', 'tam') else 'donus'
    return 'harita_stage%d_%s' % (no, tur), tur, no

def sefer_tablosu():
    s = HD.oyun_metni(); a = s.index('SEFER = {'); blk = s[a:s.index('ce = [];', a)]
    out = {}
    for m in re.finditer(r'^\s+(\d+): \{([^}]*)\}', blk, re.M):
        t = m.group(2); h = re.search(r'\bh: (\d+)', t); v = re.search(r'\bv: (\d+)', t); sl = re.search(r's: \[(\d+), (\d+)\]', t); d = re.search(r'\bd: (\d+)', t)
        out[int(m.group(1))] = dict(h=int(h.group(1)) if h else None, v=int(v.group(1)) if v else None, s=[int(sl.group(1)), int(sl.group(2))] if sl else None, d=int(d.group(1)) if d else None)
    return out

def sid_secim(no, tur):
    """oyun içi bölüm numarası + dönüş için seçim ({çatal: seçilen}; dönüş haritası = çatalın seçilmeyen yarısı)"""
    S = sefer_tablosu()
    if tur == 'tam':
        for k, v in S.items():
            if v['h'] == no: return k, {}
        raise SystemExit('tam harita %d için sefer bölümü yok' % no)
    for f, v in S.items():
        if v['s'] and no in v['s']:
            for k, w in S.items():
                if w['d'] == f: return k, {f: [x for x in v['s'] if x != no][0]}
    if os.environ.get('OLC_SID_ZORLA'): return int(os.environ['OLC_SID_ZORLA']), {}   # N250: cataldan donmeyen donus resmi (s7d/s15d): olcum icin tam harita sid'i
    raise SystemExit('dönüş harita %d için çatal yok (yalnız çatal haritalarının dönüşü olur)' % no)

# ---------- kılavuz (kroki) ----------
def kilavuz(anahtar, duzen_yolu, T):
    """kılavuz d: TABLO girdisi (taban) + varsa kroki duzen.json (dünya birimi; yol{ad:[[x,y]]}, yuvalar, ankraj, kale)"""
    V = HD.veri()
    if anahtar not in V: raise SystemExit('TABLO\'da %s yok (taban girdi gerekli)' % anahtar)
    d = copy.deepcopy(V[anahtar]); kaynak = 'TABLO (şimdiki yol/yuva)'
    if duzen_yolu:
        j = json.load(open(duzen_yolu, encoding='utf-8')); yol = j['yol']
        d['paths'] = [[tuple(q) for q in yol[k]] for k in yol] if isinstance(yol, dict) else [[tuple(q) for q in c] for c in yol]
        d['spots'] = [tuple(q) for q in j['yuvalar']]; d['ankraj'] = tuple(j['ankraj']); d['castle'] = tuple(j['ankraj'])
        if j.get('kale'): d['kale'] = j['kale']
        kaynak = 'kroki ' + os.path.relpath(duzen_yolu, KOK) if duzen_yolu.startswith(KOK) else 'kroki ' + duzen_yolu
    return d, kaynak

# ---------- kaplama sunucusu ----------
class Kaplama(K.Sessiz):
    OVR = {}
    def do_GET(self):
        p = self.path.split('?')[0]
        if p in self.OVR:
            b, ct = self.OVR[p]; self.send_response(200); self.send_header('Content-Type', ct); self.send_header('Content-Length', str(len(b))); self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(b); return
        super().do_GET()

def b_(pts): return '[' + ', '.join('b(%d, %d)' % (round(x), round(y)) for x, y in pts) + ']'

def bos_zemin_oran(img, orta=(153.6, 1382.4), esik=5.5, pencere=15, uyari=15.0):
    """N218: yerel varyansi dusuk (15x15 pencere luminans std < esik, 1536x1024 olcekte) piksel orani, % : tum / merkez bant / yan seritler (orta = tuval orta bant px). > uyari = UYARI: genis bos zemin."""
    import cv2
    g = np.asarray(img.convert('L').resize((1536, 1024), Image.LANCZOS), np.float32); m = cv2.blur(g, (pencere, pencere)); v = np.sqrt(np.maximum(cv2.blur(g * g, (pencere, pencere)) - m * m, 0))
    d = (v < esik).astype(np.float32); a, b = int(orta[0]), int(orta[1])
    r = dict(tum=100 * float(d.mean()), merkez=100 * float(d[:, a:b].mean()), yan=100 * float(np.concatenate([d[:, :a], d[:, b:]], 1).mean()))
    r = {k: round(v_, 1) for k, v_ in r.items()}; r['uyari'] = bool(max(r['tum'], r['merkez'], r['yan']) > uyari); return r

def yamala(html, anahtar, d, ex, img_ad, secim, alan=None):
    i = html.index('\n  %s: {\n' % anahtar); j = html.index('\n  },', i) + 5; seg = html[i:j]
    def degis(ad, yeni, seg):
        n = len(re.findall(r'\n    %s: [^\n]*' % ad, seg)); assert n == 1, (ad, n)
        return re.sub(r'\n    %s: [^\n]*' % ad, lambda m: '\n    %s: %s,' % (ad, yeni), seg)
    seg = degis('paths', '[' + ', '.join(b_(c) for c in d['paths']) + ']', seg)
    seg = degis('spots', b_(d['spots']), seg)
    seg = degis('castle', 'b(%d, %d)' % tuple(d['castle']), seg); seg = degis('ankraj', 'b(%d, %d)' % tuple(d['ankraj']), seg)
    if alan:
        seg = re.sub(r'\n    alan: \[-?\d+, -?\d+\],', '\n    alan: [%d, %d],' % tuple(alan), seg) if re.search(r'\n    alan: \[', seg) else re.sub(r'(\n    y0: -?\d+,)', r'\1\n    alan: [%d, %d],' % tuple(alan), seg, 1)
    if ex:
        if re.search(r'\n    ex: \d+,', seg): seg = re.sub(r'\n    ex: \d+,', '\n    ex: %d,' % ex, seg)
        else: seg = re.sub(r'(\n    y0: -?\d+,)', r'\1\n    ex: %d,' % ex, seg, 1)
    html = html[:i] + seg + html[j:]
    html = re.sub(r'"assets/%s\.webp\?v=\w+":\[[^\]]*\],?' % re.escape(img_ad), '', html)       # KTX kaydı: webp doğrudan yüklensin
    return html.replace('<head>', '<head><script>window.__OLC_SECIM=%s</script>' % json.dumps(secim), 1)

def oyun_gorseli(out, T):
    """oyuna verilecek doku: 3x2 = 3072x2048 aynen; 21x9 = tuval 3072x2048'in YATAY orta kesiti (dünya y -240..1296; oyunda dikey pay `ey` yok) ve ex = T.ex yan manzara"""
    if T.ad == '3x2': return out, 0
    W, H = out.size; f = T.birim_px(W); y0 = int(round((-240 - T.y0) * f)); y1 = int(round((1296 - T.y0) * f))
    return out.crop((0, y0, W, y1)), T.ex

def sunucu_baslat(html_yeni, img_ad, webp_bytes):
    Kaplama.OVR = {'/index.html': (html_yeni.encode('utf-8'), 'text/html; charset=utf-8'), '/assets/%s.webp' % img_ad: (webp_bytes, 'image/webp')}
    srv = K.Sunucu(('127.0.0.1', 0), functools.partial(Kaplama, directory=KOK)); threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, 'http://127.0.0.1:%d' % srv.server_address[1]

def alt(cmd, env_url, zaman=900):
    e = dict(os.environ, OLC_URL=env_url, PYTHONIOENCODING='utf-8')
    try:
        p = subprocess.run(PY + cmd, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=zaman, env=e, cwd=KOK, creationflags=0x4000)
        return p.returncode, (p.stdout or '') + (p.stderr or '')
    except subprocess.TimeoutExpired as ex: return 124, 'ZAMAN AŞIMI %ds\n%s' % (zaman, (ex.stdout or b'')[-500:] if isinstance(ex.stdout, (bytes, str)) else '')

# ---------- ölçüm adımları ----------
def adim_resimden(img, d_kil, anahtar, T, recete_yolu):
    r = dict()
    if recete_yolu:
        rc = json.load(open(recete_yolu, encoding='utf-8')); r['recete'] = 'elle: ' + recete_yolu; r['bilgi'] = {}
    else:
        rc, bilgi = BG.recete_oto(img, d_kil, T); r['recete'] = 'OTOMATİK (kılavuz çevresinde ölçüm)'; r['bilgi'] = bilgi
    d, g8 = BG.resimden(rc, anahtar, T, taban=copy.deepcopy(d_kil))
    r.update(d=d, g8=g8, rc=rc); return r

def yol_fark(d_kil, d_res):
    """kılavuz yoluna göre resim yolu: her resim noktasının kılavuza uzaklığı (dünya birimi); yalnız yol gövdesi (uçlardan 5 nokta atılır)"""
    out = []
    for pk, pr in zip(d_kil['paths'], d_res['paths']):
        kd = TY.catmull(pk) if len(pk) > 3 else list(pk); kd = np.array(kd, float)
        for q in pr[5:-5]: out.append(float(np.min(np.hypot(*(kd - np.array(q, float)).T))))
    if not out: return None
    return dict(medyan=round(float(np.median(out)), 1), p90=round(float(np.percentile(out, 90)), 1), azami=round(max(out), 1), n=len(out))

def yapilabilirlik(d, T):
    """resimden çıkan veri: yuva sayısı (>=12), yuva-yuva aralığı, yuva-yol uzaklığı, kenar payı (4 oran; HD.kenar_olc), kale kutusu tuval içinde/yuva çakışması"""
    s = []; sp = d['spots']; ok = True
    mind = min(math.dist(a, b) for i, a in enumerate(sp) for b in sp[i + 1:]) if len(sp) > 1 else 999
    yol = [np.array(TY.catmull(p) if len(p) > 3 else p, float) for p in d['paths']]
    uz = [min(float(np.min(np.hypot(*(y - np.array([x, yy + 24], float)).T))) for y in yol) for x, yy in sp]
    s.append(('yuva sayısı', len(sp), '>= 12', len(sp) >= 12)); s.append(('en yakın iki yuva (birim)', round(mind), '>= 120 (gösterge: plaka 230x106 çakışmasın)', mind >= 120))
    s.append(('yuva-yol uzaklığı min/max (birim)', '%d / %d' % (min(uz), max(uz)), '40-260 (gösterge: menzil)', min(uz) >= 40 and max(uz) <= 260))
    dk = dict(d); dk['ex'] = T.ex if T.ad != '3x2' else d.get('ex', 0)
    try:
        ken = HD.kenar_olc(dk)
        for sn, v in ken.items(): s.append(('kenar payı ' + HD.SIN_AD[sn], '%s%% (yan şerit %s px)' % (v['pay'], v['yan_px']), '>= %g%%' % HD.ESIK['alan_pay'], v['pay'] >= HD.ESIK['alan_pay']))
    except Exception as e: s.append(('kenar payı', 'ölçülemedi: %s' % str(e)[:60], '', None))
    G = d.get('kale') or 440; ax, ay = d['ankraj']; kb = (ax - TV.KALE_KOP[0] * G, ay - TV.KALE_KOP[1] * G, ax + (1 - TV.KALE_KOP[0]) * G, ay + (1 - TV.KALE_KOP[1]) * G)
    pay = 60; ic = kb[0] >= T.x0 - pay and kb[2] <= T.x0 + T.w + pay and kb[1] >= T.y0 - pay and kb[3] <= T.y0 + T.h + pay    # küçük taşma (<60) eski haritalarda var
    s.append(('kale kutusu tuval içinde', 'x %d..%d y %d..%d' % (kb[0], kb[2], kb[1], kb[3]), 'tuval x %d..%d y %d..%d (+-%d pay)' % (T.x0, T.x0 + T.w, T.y0, T.y0 + T.h, pay), ic))
    cak = [i + 1 for i, (x, y) in enumerate(sp) if kb[0] - 100 < x < kb[2] + 100 and kb[1] - 60 < y + 24 < kb[3] + 60]
    s.append(('kale kutusu ile çakışan yuva', cak or 'yok', 'yok', not cak))
    try: yk, ab = HD.yol_sonu_ankraj(d); s.append(('ankraj-yol uzaklığı / yol bitişi (birim)', '%s / %s' % (yk, ab), '<= %g' % HD.ESIK['ankraj_bit'], yk <= HD.ESIK['ankraj_bit']))
    except Exception as e: s.append(('ankraj-yol', 'ölçülemedi %s' % str(e)[:50], '', None))
    return s

def resim_denetimi(img, d, T):
    """plaka-zemin karşıtlığı (WCAG; HD.plaka_olc, tuval kipine göre dpx), yol sonu"""
    HD.TUVAL = T
    try:
        a = np.asarray(img.resize((768, int(768 * img.height / img.width)), Image.LANCZOS)).astype(np.float32)
        kh = d.get('kaleHava'); dd = dict(d); dd['kaleHava'] = kh
        mn, med, kotu, n = HD.plaka_olc(a, dd)
        return dict(plaka_min=round(mn, 2), plaka_medyan=round(med, 2), plaka_3_alti=kotu, n=n)
    finally: HD.TUVAL = TU.T32

def md_tablo(satirlar, bas): return ['| ' + ' | '.join(bas) + ' |', '|' + '---|' * len(bas)] + ['| ' + ' | '.join(str(x) for x in s) + ' |' for s in satirlar]

def main():
    pos = [x for x in TU.dusur(sys.argv[1:]) if not x.startswith('--')]
    a = TU.dusur(sys.argv[1:]); poz = []; atla_v = False
    for i, x in enumerate(a):
        if atla_v: atla_v = False; continue
        if x in ('--duzen', '--recete', '--cikti', '--sid', '--bot', '--atla', '--alan'): atla_v = True; continue
        if x.startswith('--'): continue
        poz.append(x)
    if len(poz) < 2: print(__doc__); sys.exit(2)
    ad, resim_yolu = poz[0], poz[1]; T = TU.arg_tuval()
    atla = set((bayrak('atla', '') or '').split(',')) - {''}; bot_kip = bayrak('bot', 'normal')
    anahtar, tur, no = coz(ad); sid, secim = sid_secim(no, tur); sid = int(bayrak('sid', sid))
    duzen_yolu = bayrak('duzen'); 
    if not duzen_yolu:
        for k in (os.path.join(KOK, 'notlar', 'inceleme', 'paket11', ad, 'duzen.json'),):
            if os.path.exists(k) and re.match(r's\d+_(tam|donus)$', ad): duzen_yolu = k
    cikti = bayrak('cikti') or os.path.join(KOK, 'notlar', 'inceleme', 'paket11', 'olc_' + ad); os.makedirs(cikti, exist_ok=True)
    rel = lambda p: os.path.relpath(p, KOK).replace('\\', '/')
    L = ['# Resim ölçüm raporu: %s (%s, tuval %s)' % (ad, anahtar, T.ad), '', 'Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `%s`. Oyun içi bölüm %d%s.' % (resim_yolu, sid, ', dönüş seçimi %s' % secim if secim else ''), '']
    sonuc = dict(ad=ad, anahtar=anahtar, tuval=T.ad, sid=sid, adimlar={}); hatalar = []
    def adim(ad_, f):
        t = time.time()
        try: r = f(); sonuc['adimlar'][ad_] = 'tamam (%ds)' % (time.time() - t); log(ad_, 'tamam', '%ds' % (time.time() - t)); return r
        except SystemExit: raise
        except Exception as e:
            import traceback; sonuc['adimlar'][ad_] = 'HATA: %s' % str(e)[:150]; hatalar.append((ad_, traceback.format_exc()[-600:])); log(ad_, 'HATA', str(e)[:120]); return None
    # 1) oturt + reçete + resimden
    im0 = Image.open(resim_yolu); img, orapor = BG.oturt(im0); d_kil, kil_kaynak = kilavuz(anahtar, duzen_yolu, T)
    L += ['## 1. Resim + resimden yol/yuva/ankraj', '', '- Gelen %s -> 3072x2048 (kırpma %%%s, ölçek x%s%s). Tuval %s: %s.' % (orapor['kaynak'], orapor['kirpma_yuzde'], orapor['olcek'], ', ' + orapor['uyari'] if orapor['uyari'] else '', T.ad, 'dünya x %d..%d y %d..%d, %.4f px/birim, orta bant px %s' % (T.x0, T.x0 + T.w, T.y0, T.y0 + T.h, T.birim_px(), tuple(round(v, 1) for v in T.orta_bant_px()))), '- Kılavuz: %s.' % kil_kaynak]
    R = adim('1 resimden', lambda: adim_resimden(img, d_kil, anahtar, T, bayrak('recete')))
    if not R: print('resimden başarısız; kalan adımlar yapılamaz'); L += ['', 'ÇÖKTÜ: ' + hatalar[-1][1]]; yaz(L, cikti, ad, sonuc); sys.exit(1)
    d = R['d']; g8 = R['g8']
    L += ['- Reçete: %s. %s' % (R['recete'], ('Yol ölçümü %s, kapsama (ölçülen yol oranı) %s, zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) %s.' % (R['bilgi'].get('yol_olcum'), R['bilgi'].get('kapsama'), R['bilgi'].get('zayif_plaka'))) if R['bilgi'] else '')]
    L += ['- Sonuç: %d yol (%d nokta), %d yuva, ankraj %s. Önerilen TABLO `ex` = %d (yan manzara payı, mantıksal px), dikey pay `ey` = %d (oyunda henüz YOK).' % (len(d['paths']), sum(len(p) for p in d['paths']), len(d['spots']), d['ankraj'], d['ex_oneri'], d['ey_oneri']),
          '', '```', 'spots: [' + ', '.join('b(%d, %d)' % q for q in d['spots']) + '],', 'ankraj: b(%d, %d), castle: b(%d, %d)' % (tuple(d['ankraj']) + tuple(d['castle'])), '```', '']
    json.dump(dict(paths=d['paths'], spots=d['spots'], ankraj=d['ankraj'], ex=d['ex_oneri'], ey=d['ey_oneri'], tuval=T.ad), open(os.path.join(cikti, 'resimden_%s.json' % ad), 'w', encoding='utf-8'))
    json.dump(R['rc'], open(os.path.join(cikti, 'recete_%s.json' % ad), 'w', encoding='utf-8'))
    bz = adim('4b bos_zemin_oran', lambda: bos_zemin_oran(img, T.orta_bant_px(1536)))
    sonuc['bos_zemin_oran'] = bz
    L += ['### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)', ''] + (['- tüm %s%%, merkez bant %s%%, yan şeritler %s%% -> %s' % (bz['tum'], bz['merkez'], bz['yan'], 'UYARI: geniş boş zemin' if bz['uyari'] else 'tamam')] if bz else ['(ölçülemedi)']) + ['']
    # N214: giris yolu ucu resim kenarina kac px (<= 8 olmali; degilse RED)
    gk = adim('1b giris_kenar_px', lambda: BG.giris_kenar_px(img, R['rc']))
    sonuc['giris_kenar_px'] = gk
    L += ['### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= %g px)' % BG.GIRIS_KENAR_ESIK, ''] + (['- kol `%s`: kılavuz başı %s, yol ucu %s, **kenara %s px -> %s**' % (k_, v_['baslangic_px'], v_['yol_ucu_px'], v_['kenar_px'], 'RED (yol başı resmin içinde bitiyor)' if v_['red'] else 'TAMAM') for k_, v_ in gk.items()] if gk else ['(ölçülemedi)']) + ['']
    # 2) G8
    ih = g8.get('ihlal', {}); L += ['## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)', '', '- ' + ', '.join('%s %s' % (k, v) for k, v in g8.items() if k not in ('ihlal', 'tur')), '- İhlaller: %s -> toplam %s' % ({k: v for k, v in ih.items() if v}, g8.get('toplam')), '']
    # 3) yapılabilirlik + 4) resim denetimi
    yp = adim('3 yapilabilirlik', lambda: yapilabilirlik(d, T))
    L += ['## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)', ''] + (md_tablo([(a_, b__, c_, {True: 'TAMAM', False: 'İHLAL', None: '?'}[e_]) for a_, b__, c_, e_ in yp], ['ölçü', 'değer', 'kural', 'sonuç']) if yp else ['(ölçülemedi)']) + ['']
    rd = adim('4 resim denetimi', lambda: resim_denetimi(img, dict(d_kil, spots=d['spots']), T))
    L += ['## 4. Resim denetimi', '', '- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): %s' % rd, '']
    # 5) kroki-resim fark tablosu
    def fark():
        rows = []; esik = BG.TOL_PLAKA
        for i, (k, q) in enumerate(zip(d_kil['spots'], d['spots'])):
            dx, dy = q[0] - k[0], q[1] - k[1]; rows.append((i + 1, tuple(k), tuple(q), '%+d' % dx, '%+d' % dy, '%.0f' % math.hypot(dx, dy), 'AŞIYOR' if math.hypot(dx, dy) > esik else 'tamam'))
        return rows, yol_fark(d_kil, d), math.dist(d_kil['ankraj'], d['ankraj'])
    F_ = adim('5 fark', fark)
    if F_:
        rows, yf, ad_ = F_
        L += ['## 5. Kroki - resim fark tablosu (birim; yuva tolerans %g, yol p90 tolerans %g)' % (BG.TOL_PLAKA, BG.TOL_YOL), '', '- Yol (resim yolu - kılavuz yolu uzaklığı): %s' % yf, '- Ankraj kayması: %.1f birim' % ad_, ''] + md_tablo(rows, ['yuva', 'kroki', 'resim', 'dx', 'dy', '|d|', 'sonuç']) + ['']
        if not duzen_yolu and not bayrak('recete'): L += ['(Kılavuz = TABLO şimdiki verisi; yeni krokinin duzen.json\'u verilmedi: `--duzen` ile verirseniz tablo gerçek kroki farkını gösterir.)', '']
    # 6-9) oyun içi adımlar: kaplama sunucusu
    oyun = {'oyun', 'bot', 'tint'} - atla
    if oyun:
        og, ex = oyun_gorseli(img, T); webp = os.path.join(cikti, '_oyun_doku.webp'); og.save(webp, 'WEBP', quality=88, method=4); wb = open(webp, 'rb').read(); os.remove(webp)
        html = yamala(HD.oyun_metni_html() if hasattr(HD, 'oyun_metni_html') else open(os.path.join(KOK, 'index.html'), encoding='utf-8').read(), anahtar, d, ex, d['img'], secim, [int(x) for x in bayrak('alan').split(',')] if bayrak('alan') else None)
        srv, url = sunucu_baslat(html, d['img'], wb); os.environ['OLC_URL'] = url; log('kaplama sunucusu', url, 'doku', og.size, 'ex', ex)
        L += ['## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)', '', '- Oyuna verilen doku %dx%d%s; TABLO yamaları: paths/spots/castle/ankraj%s.' % (og.size[0], og.size[1], ' (21:9 tuvalin yatay orta kesiti: dünya y -240..1296)' if T.ad != '3x2' else '', ', ex: %d' % ex if ex else ''), '']
        if 'oyun' not in atla:
            def guvenli():
                yj = os.path.join(cikti, 'ust_guvenli.json'); rc_, o = alt([os.path.join(ARAC, 'ust_guvenli_olc.py'), str(sid), '--yaz=' + yj], url, 600)
                if not os.path.exists(yj): raise RuntimeError('ust_guvenli_olc çıktı yok: ' + o[-300:])
                return json.load(open(yj, encoding='utf-8'))
            g = adim('6 guvenli alan', guvenli)
            if g:
                L += ['### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)', ''] + md_tablo([(k, round(v['zoom'], 3), v['yuva'], v['alan'], v['en_kotu_marj'], v['ihlal'] or 'yok') for k, v in g.items()], ['oran', 'zoom', 'yuva', 'alan', 'en kötü marj', 'ihlalli yuva (i, spot, marj)']) + ['']
            def kare():
                kd = 'notlar/inceleme/paket11/olc_%s/ekran' % ad; rc_, o = alt([os.path.join(ARAC, 'yeni4_kare.py'), 'olc_' + ad, str(sid), kd], url, 900)
                return o, kd
            kr = None if 'kare' in atla else adim('7 savas karesi', kare)   # --atla=kare: yalniz guvenli alan (hizli alan denemesi)
            if kr:
                o, kd = kr; L += ['### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)', ''] + ['- ' + x.strip()[:300] for x in o.splitlines() if x.strip() and ('pageerror' in x or 'canli' in x)] + ['- Kareler: `%s/olc_%s_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_%s_kale_yakin_844x390.jpg`' % (kd, ad, ad), '']
        if 'tint' not in atla:
            def tint():
                import kale_tint as KT
                KT.SID = str(sid); KT.GEO = os.path.join(cikti, '_kale_tint_geo.json'); tmp = KT.yukle
                KT.yukle = lambda n: og.convert('RGBA') if n == d['img'] else tmp(n)
                gs = KT.geo_olc(); sat = []
                for gg in gs:
                    r = KT.analiz(gg)
                    if r: sat.append((gg['img'], round(r['once'], 2), round(r['p90_once'], 2), '0x%06x' % r['tint'], round(r['sonra'], 2)))
                return sat
            kt = adim('8 kale tint', tint)
            L += ['### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)', ''] + (md_tablo(kt, ['doku', 'kale/çevre (önce)', 'p90 oranı', 'önerilen kaleTint', 'sonra']) if kt else ['(ölçülemedi)']) + ['']
        if 'bot' not in atla and bot_kip != 'yok':
            def bot():
                bj = os.path.join(cikti, 'bot.json'); cmd = [os.path.join(ARAC, 'bot32.py'), str(sid), '--json', bj] + (['--orta'] if bot_kip == 'orta' else [])
                rc_, o = alt(cmd, url, 1500)
                if not os.path.exists(bj): raise RuntimeError('bot çıktı yok: ' + o[-400:])
                return json.load(open(bj, encoding='utf-8')), o
            bt = adim('9 bot', bot)
            L += ['### 9. Bot (bot32 %s; ilk zaferde durur)' % bot_kip, '']
            if bt:
                bj, o = bt
                for k, den in bj.items():
                    for i, r in enumerate(den): L.append('- deneme %d: %s' % (i + 1, json.dumps(r, ensure_ascii=False)[:260]))
                L += ['- Sonuç: %s' % ('ZAFER' if any(r.get('gecti') for den in bj.values() for r in den) else 'GEÇİLEMEDİ'), ''] + ['- HATA paneli/pageerror: ' + x.strip()[:200] for x in o.splitlines() if 'pageerror' in x][:5]
            else: L += ['(çalışmadı)', '']
        srv.shutdown()
    L += ['## Sınırlar', '', '- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.', '- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).', '- Plaka şablonu oyunun `kule_zemin` sprite\'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").', '- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.', '']
    if hatalar: L += ['## Çöken adımlar', ''] + ['- %s: `%s`' % (a_, e_.replace('\n', ' | ')[-300:]) for a_, e_ in hatalar]
    L += ['', 'Süre: %d sn. Adımlar: %s' % (time.time() - T0, sonuc['adimlar'])]
    yaz(L, cikti, ad, sonuc)

def yaz(L, cikti, ad, sonuc):
    p = os.path.join(cikti, 'baglama_sonuc_%s.md' % ad); open(p, 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    json.dump(sonuc, open(os.path.join(cikti, 'baglama_sonuc_%s.json' % ad), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); log('rapor', p)

if __name__ == '__main__': main()
