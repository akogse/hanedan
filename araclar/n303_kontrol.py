# N303: TEK HARITA KONTROL ARACI. 8 maddeyi tek komutla olcer (tarayicisiz, statik; RAM hafif).
# Kullanim: python -X utf8 -E araclar/n303_kontrol.py <harita> [--paket KLASOR] [--yuva dosya.json]
#   <harita>: stage10_tam | harita_stage10_tam | h10t (kisa ad). --yuva: yuva listesini deneme icin degistirir ([[x,y],...] dunya birimi; kalici TABLO YAZMAZ).
#   --paket: madde 8 icin istek/isaretli resim + istem.txt klasoru (yoksa n303/<harita>/, e_paketi_v2/<harita>/, e_paketi/<kisa>/ aranir).
# Cikti: notlar/inceleme/n303/<harita>_kontrol.json + _kontrol.md ; satir: "N. madde -> YESIL/KIRMIZI/OLCULEMEDI + neden". Cikis 0 = hepsi YESIL.
# Maddeler: 1 plakalar (N280) 2 SERT+UYARI (N300 dy>=150 ciftleri) 3 avlu + hayalet kilidi (N299) 4 kopru ayagi (N298 dE onbellegi)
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
    # 4 kopru ayagi (N298 dE onbellegi)
    f = os.path.join(KOK, 'notlar', 'inceleme', 'n298', 'koprü_ayagi', k + '.json')
    if os.path.exists(f):
        j = json.load(open(f, encoding='utf-8')); de = j.get('dE_yol_kopru')
        R[4] = dict(durum='YESIL' if de is not None and de <= 12 else 'KIRMIZI', neden='dE yol-kopru %s (esik 12; N298 onbellek %s, kopru yeni resimde yenilenmeli)' % (de, os.path.relpath(f, KOK)), dE=de)
    else: R[4] = dict(durum='OLCULEMEDI', neden='n298 onbellegi yok: araclar/n298_koprü_ayagi.py ile (tarayici, RAM<%85) uretilmeli')
    # 5 bant + HUD (N260/N257 B+ modeli, 3 ekran)
    try:
        T = E.tablo(); r = BM.tum(T, hk, spots=pl); kot = []
        for ad, v in r.items():
            if v['bad']: kot.append('%s plaka %s tasiyor' % (ad, v['bad']))
            if v['m3px'] > 0: kot.append('%s kale alt HUD girdisi %spx' % (ad, v['m3px']))
        R[5] = dict(durum='KIRMIZI' if kot else 'YESIL', neden='; '.join(kot) or 'B+ acilis 3 ekran: plaka tasmasi 0, kale HUD girdisi 0 (zoom %s)' % {a: v['z0'] for a, v in r.items()}, olcum=r)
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
        bos = DO.g8h(pl, yol, kb, ())
        R[6] = dict(durum='KIRMIZI' if bos else 'YESIL', neden=('iki kol arasi bos yuva yeri %d aday, ornek %s' % (len(bos), bos[:3])) if bos else 'iki kol arasinda bos yuva yeri yok')
    except Exception as e: R[6] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 7 E kenar uzatma
    try:
        tx = E.tablo()[hk]; t = tx['t']; gr = re.search(r'genis_resim: ?(-?\d+(?:\.\d+)?)', t); img = tx['img']
        p = os.path.join(KOK, 'assets', img + '.webp'); sor = []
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
    except Exception as e: R[7] = dict(durum='OLCULEMEDI', neden=repr(e)[:160])
    # 8 istek/isaretli resim + istem.txt
    adaylar = [paket] if paket else [os.path.join(CIKTI, k), os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', k), os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi', kisa(k)), os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi', k)]
    kl = next((a for a in adaylar if a and os.path.isdir(a)), None)
    if not kl: R[8] = dict(durum='KIRMIZI', neden='paket klasoru yok (aranan: %s)' % ', '.join(os.path.relpath(a, KOK) for a in adaylar if a))
    else:
        sor = []; png = glob.glob(os.path.join(kl, '*.png')) + glob.glob(os.path.join(kl, '*.jpg')); isr = [f for f in png if re.search(r'isaret|marked|duzelt', fold(os.path.basename(f)))]; ist = [f for f in png if f not in isr and re.search(r'istek|request|resim|stage|harita', fold(os.path.basename(f)))]
        if not ist: sor.append('istek resmi yok')
        ren = {}
        if not isr: sor.append('isaretli resim yok')
        else:
            a = np.asarray(Image.open(isr[0]).convert('RGB')).astype(int); R_, G_, B_ = a[..., 0], a[..., 1], a[..., 2]
            ren = {'kirmizi': int(((R_ > 200) & (G_ < 70) & (B_ < 70)).sum()), 'yesil': int(((G_ > 170) & (R_ < 90) & (B_ < 90)).sum()), 'mavi': int(((B_ > 200) & (R_ < 70) & (G_ < 120)).sum()), 'turuncu': int(((R_ > 220) & (G_ > 110) & (G_ < 180) & (B_ < 60)).sum())}
            for kr, n in ren.items():
                if n < 200: sor.append('%s katman yok/zayif (%d px)' % (kr, n))
        it = os.path.join(kl, 'istem.txt'); bol = {}
        if not os.path.exists(it): sor.append('istem.txt yok')
        else:
            s = fold(open(it, encoding='utf-8').read()); yas_i = s.rfind('yasak')
            bol = {'duzeltmeler': bool(re.search(r'duzeltme|duzelt', s)), 'E': bool(re.search(r'kenar|genislet|tamamla', s)), 'kopru ayagi': 'kopru' in s, 'hayalet': 'hayalet' in s, 'YASAK': yas_i >= 0}
            for b, v in bol.items():
                if not v: sor.append('istem.txt: %s bolumu yok' % b)
            if yas_i >= 0:
                son = s[yas_i:]
                # YASAK en sonda: ondan sonra baska bolum basligi (GOREV/DUZELTME/KOPRU/HAYALET) olmamali (ENGLISH kopyasi hariç)
                if re.search(r'\n(gorev|duzeltme|kopru ayagi|hayalet)\b', son.split('english')[0]): sor.append('YASAK bolumu en sonda degil')
        R[8] = dict(durum='KIRMIZI' if sor else 'YESIL', neden='; '.join(sor) or 'istek+isaretli resim, 4 renk katmani %s, istem.txt 5 bolum tamam (%s)' % (ren, os.path.relpath(kl, KOK)))
    return R
AD = {1: 'plakalar (N280)', 2: 'SERT+UYARI (N300)', 3: 'avlu + hayalet kilidi (N299)', 4: 'kopru ayagi (N298)', 5: 'bant + HUD (N260/N257)', 6: 'G8h', 7: 'E kenar uzatma', 8: 'istek/isaretli resim + istem.txt'}
def main():
    a = [x for x in sys.argv[1:]]; paket = yuva = None
    if '--paket' in a: i = a.index('--paket'); paket = a[i + 1]; del a[i:i + 2]
    if '--yuva' in a: i = a.index('--yuva'); yuva = a[i + 1]; del a[i:i + 2]
    if not a: raise SystemExit(__doc__)
    k = ad_coz(a[0]); R = kontrol(k, paket, yuva); os.makedirs(CIKTI, exist_ok=True)
    json.dump(dict(harita=k, yuva_override=yuva, maddeler={str(i): dict(ad=AD[i], **R[i]) for i in R}), open(os.path.join(CIKTI, k + '_kontrol.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1, default=str)
    L = ['# N303 kontrol: %s%s' % (k, ' (yuva deneme: %s)' % yuva if yuva else ''), '', '| madde | durum | neden |', '|---|---|---|'] + ['| %d. %s | %s | %s |' % (i, AD[i], R[i]['durum'], R[i]['neden'].replace('|', '/')) for i in sorted(R)]
    open(os.path.join(CIKTI, k + '_kontrol.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n')
    for i in sorted(R): print('%d. %s -> %s: %s' % (i, AD[i], R[i]['durum'], R[i]['neden']))
    sys.exit(0 if all(R[i]['durum'] == 'YESIL' for i in R) else 1)
if __name__ == '__main__': main()
