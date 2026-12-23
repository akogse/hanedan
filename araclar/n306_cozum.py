# N306: madde 1/5/6 yerlesim COZUM ONERISI (TABLO'ya gore, statik). Kullanim: python -X utf8 -E araclar/n306_cozum.py harita[,harita...]  -> notlar/inceleme/n306/cozum/<harita>.json (+ ozet satirlari stdout)
# Degerlendirici = n303_kontrol maddeleri: 1 (korumasiz parca, menzil disi), 2 (SERT), 5 (B+ bant tasma 3 ekran, kale alt HUD girintisi), 6 (G8h bos yer). Yesil kosul: hepsi 0 ve plaka >= 9 (ya da mevcut sayi).
# Arama: bant disina tasan plakayi kaydir (24 br izgara, <=300 br), korumasiz/G8h icin yeni plaka (n280 eksik aday + izgara), SERT/yigilma korunur; her adimda toplam ihlal azalmali.
import sys, os, json, math, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yuva_yarar as Y, harita_denetim as HD, bplus_model as BM, e_paketi_uret as E, n280_kapsama as K, duzeltme_olc as DO
KOK = HD.KOK; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'n306', 'cozum'); os.makedirs(OUT, exist_ok=True)
MR = Y.menziller(); T = E.tablo(); DD = HD.veri()
def yol_dens(d):
    yol = {}
    for i, p in enumerate(d['paths']):
        c = Y.TY.catmull(p) if len(p) > 3 else p; out = []
        for a, b in zip(c, c[1:]):
            n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
        yol[i] = out + [tuple(c[-1])]
    return yol
def degerlendir(k, d, spots, yol, kb):
    hk = 'harita_' + k; dd = dict(d, spots=[tuple(q) for q in spots]); pl = [q for i, q in enumerate(spots) if i not in set(d.get('mines') or [])]
    a = K.analiz(dd, MR, []); ih = {}
    ih['korumasiz'] = []
    for kp in a['korumasiz']:
        gor = kp['uzunluk'] * max(0.0, min(1.0, (max(kp['x0'], kp['x1']) - max(0, min(kp['x0'], kp['x1']))) / max(1, abs(kp['x1'] - kp['x0']))))
        if gor >= K.KORUMASIZ_MIN: ih['korumasiz'].append((kp['x0'], kp['y0'], kp['x1'], kp['y1'], round(gor)))
    ih['uzak'] = [y['no'] for y in a['yuvalar'] if y['kapsama_pct'] <= 0 or y['yola_uzaklik'] > K.YOL_UZAK]
    ih['sert'] = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if abs(pl[i][0] - pl[j][0]) < 60 and abs(pl[i][1] - pl[j][1]) < 150 - 24 * abs(pl[i][0] - pl[j][0]) / 60]
    ih['yigilma'] = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if math.hypot((pl[i][0] - pl[j][0]) / (Y.PLAKA_W + Y.PAY), (pl[i][1] - pl[j][1]) / (Y.PLAKA_H + Y.PAY)) < 1.0]
    r = BM.tum(T, hk, spots=pl); ih['bant'] = {ad: v['bad'] for ad, v in r.items() if v['bad']}; ih['m3'] = {ad: v['m3px'] for ad, v in r.items() if v['m3px'] > 0}; ih['zoom'] = {ad: v['z0'] for ad, v in r.items()}
    ih['g8h'] = DO.g8h(pl, yol, kb, ()); ih['n'] = len(pl); ih['kapsama_min'] = a['ozet']['kapsama_min']; ih['eksik'] = [(e['x'], e['y']) for e in a['eksik_aday'] if e.get('bos_zemin_var') and e.get('aday')]
    ih['eksik_aday'] = [e['aday'] for e in a['eksik_aday'] if e.get('aday')]
    return ih
def puan(ih): return 10 * len(ih['sert']) + 10 * len(ih['yigilma']) + 6 * sum(len(v) for v in ih['bant'].values()) + 4 * len(ih['korumasiz']) + 4 * len(ih['g8h'] and [1]) + 5 * len(ih['uzak'])
def cozum(k):
    hk = 'harita_' + k; d = DD[hk]; spots = [tuple(q) for q in d['spots']]; yol = yol_dens(d)
    kb = None
    if d.get('ankraj'): G = d.get('kale') or 440; ax, ay = d['ankraj']; kb = (ax - 0.115 * G, ay - 0.915 * G, ax + 0.885 * G, ay + 0.085 * G)
    ih = degerlendir(k, d, spots, yol, kb); ilk = ih; adim = []; ymin, ymax = d.get('alan') or [-100, 1300]
    pts = Y.yol_noktalari(d, 8.0)
    for it in range(8):
        if puan(ih) == 0: break
        # aday hareketler
        en = None
        bad = sorted({i for v in ih['bant'].values() for i in v})
        for i in bad:   # 1-tabanli
            sx, sy = spots[i - 1]
            for dx in range(-300, 301, 24):
                for dy in range(-300, 301, 24):
                    if dx == 0 and dy == 0: continue
                    q = (sx + dx, sy + dy)
                    if not (115 <= q[0] <= 2304 - 114) or Y.en_yakin_yol(pts, q[0], q[1]) < 110: continue
                    sp2 = list(spots); sp2[i - 1] = q
                    # hizli on-eleme: bant
                    r = BM.tum(T, hk, spots=sp2)
                    nb = sum(len(v['bad']) for v in r.values())
                    if nb >= sum(len(v) for v in ih['bant'].values()): continue
                    ih2 = degerlendir(k, d, sp2, yol, kb); p2 = puan(ih2)
                    if p2 < puan(ih) and (en is None or (p2, math.hypot(dx, dy)) < en[0]): en = ((p2, math.hypot(dx, dy)), ('tasi', i, spots[i - 1], q), sp2, ih2)
        # yeni plaka (korumasiz/G8h): n280 eksik aday + g8h bos
        for q in [(c['x'], c['y']) for c in ih['eksik_aday']] + list(ih['g8h'][:6]):
            sp2 = spots + [q]; ih2 = degerlendir(k, d, sp2, yol, kb); p2 = puan(ih2)
            if p2 < puan(ih) and (en is None or (p2, 0) < en[0]): en = ((p2, 0), ('ekle', len(sp2), None, q), sp2, ih2)
        if not en: break
        adim.append(en[1]); spots, ih = en[2], en[3]
    return dict(harita=k, once=dict(n=ilk['n'], bant=ilk['bant'], m3=ilk['m3'], korumasiz=ilk['korumasiz'], g8h=len(ilk['g8h']), sert=ilk['sert'], yigilma=ilk['yigilma'], kapsama_min=ilk['kapsama_min']),
                adimlar=[dict(tur=a[0], no=a[1], eski=a[2], yeni=a[3]) for a in adim], sonra=dict(n=ih['n'], bant=ih['bant'], m3=ih['m3'], korumasiz=ih['korumasiz'], g8h=len(ih['g8h']), sert=ih['sert'], yigilma=ih['yigilma'], kapsama_min=ih['kapsama_min'], uzak=ih['uzak']), spots_sonra=[list(q) for q in spots], zoom=ih['zoom'])
if __name__ == '__main__':
    for m in sys.argv[1].split(','):
        k = m if m.startswith('stage') else 'stage%d_%s' % (int(re.match(r'h(\d+)', m).group(1)), {'t': 'tam', 'd': 'donus'}[m[-1]])
        r = cozum(k); json.dump(r, open(os.path.join(OUT, k + '.json'), 'w'), indent=1, default=str)
        print(k, 'once', r['once']['n'], 'bant', r['once']['bant'], 'm3', r['once']['m3'], 'kor', len(r['once']['korumasiz']), 'g8h', r['once']['g8h'], '->', [(a['tur'], a['no'], a['yeni']) for a in r['adimlar']], 'sonra bant', r['sonra']['bant'], 'm3', r['sonra']['m3'], 'kor', len(r['sonra']['korumasiz']), 'g8h', r['sonra']['g8h'], 'sert', r['sonra']['sert'], flush=True)
