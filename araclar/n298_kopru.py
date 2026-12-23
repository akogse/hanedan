# N298: KOPRU AYAGI GECISI maddesi + 3_duzeltme_isaretli.png'ye TURUNCU cerceve (F = yol ucu). Henuz kullaniciya verilmemis ZIP'lere: avlu-4 (51-54) ve birlesik-2 (45-49). Idempotent. Python -X utf8 -E araclar/n298_kopru.py
import os, sys, json, re, glob, zipfile
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); SP = os.path.dirname(KO); KUL = os.path.join(KO, 'teslim', 'e_paketi_v2', 'kullanici')
MARK = 'BRIDGE FOOT TRANSITION'
def F_json(d, key):
    h = re.search(r'(h\d\d[td])', os.path.basename(d))
    if h: h = h.group(1)
    else:
        k = re.match(r'\d+_harita(\d+)_(tam|donus)', os.path.basename(d)); h = ('h%02d%s' % (int(k.group(1)), 't' if k.group(2) == 'tam' else 'd')) if k else None
    f = os.path.join(KO, 'notlar', 'inceleme', 'n299', 'kopru_ayagi', '%s.json' % h) if h else ''
    return tuple(json.load(open(f, encoding='utf-8'))['kopru_ayagi_resim_px']) if os.path.exists(f) else None
F_OVR = {}
def F_avlu4(d):
    k = re.match(r'\d+_harita(\d+)_(tam|donus)_avlu', os.path.basename(d)); key = 'stage%d_%s' % (int(k.group(1)), k.group(2))
    sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar')); import e_paketi_uret as E, duzeltme2_genel as D
    tb = E.tablo()['harita_' + key]; gj = json.load(open(os.path.join(SP, 'gb2', 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); cw, ch = gj['yeni_tuval_px']
    kt, Gx, Gy, Gw, s = D.geom(tb, cw); ys = json.load(open(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n295', key + '_olcum.json'), encoding='utf-8'))['B_isik']['yolSon']
    return ((ys[0] - Gx) * s * 1536.0 / cw, (ys[1] - Gy) * s * 1024.0 / ch)
def Pw_avlu4(key):
    sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar')); import e_paketi_uret as E, duzeltme2_genel as D
    tb = E.tablo()['harita_' + key]; gj = json.load(open(os.path.join(SP, 'gb2', 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); cw, ch = gj['yeni_tuval_px']
    kt, Gx, Gy, Gw, s = D.geom(tb, cw); return (lambda w: ((w[0] - Gx) * s * 1536.0 / cw, (w[1] - Gy) * s * 1024.0 / ch))
def tasi_oku(key):
    f = os.path.join(SP, 'yd', 'yesil_n300.json'); j = json.load(open(f, encoding='utf-8')) if os.path.exists(f) else {}
    return j.get(key, {}).get('tasi', [])
def F_bir(d):
    k = re.match(r'\d+_harita(\d+)_(tam|donus)_birlesik', os.path.basename(d)); key = 'stage%d_%s' % (int(k.group(1)), k.group(2))
    a = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); p = a['kapi']['dis_nokta_px']; h = a['resim_mantiksal_px'][1]
    return (p[0], p[1] * 1024.0 / h)
def hayalet_uygula(im, key):
    """kol C hayaleti (boyali 3072x2048 px) -> E tuval 1536x1024: px -> dunya (avlu.json sol_ust, 1.875/px) -> Pw. Doner: (F_px, cerceve_poligon_px, ayak_poligon_px) ya da None"""
    hp = os.path.join(SP, 't270', 'notlar', 'inceleme', 'n299', 'hayalet', key)
    if not os.path.exists(hp + '.json'): return None
    hj = json.load(open(hp + '.json', encoding='utf-8')); av = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); ox, oy = av['resim_dunya_sol_ust']; sc = av['px_dunya_olcek'][0]; W0, H0 = hj['resim_px']
    Pw = Pw_avlu4(key); g = lambda q: Pw((q[0] / (W0 / 1536.0) * sc + ox, q[1] / (H0 / 1024.0) * sc + oy))
    a0 = g((0, 0)); a1 = g((W0, H0)); ax = (a1[0] - a0[0]) / W0; ay = (a1[1] - a0[1]) / H0
    ov = cv2.imdecode(np.fromfile(hp + '.png', np.uint8), cv2.IMREAD_UNCHANGED)
    M = np.float32([[ax, 0, a0[0]], [0, ay, a0[1]]]); w = cv2.warpAffine(ov, M, (1536, 1024), flags=cv2.INTER_AREA)
    sari = np.abs(im.astype(int) - np.array([0, 255, 255])).sum(2) < 90   # avlu cizgisi (sari) hayaletin altinda altina donmesin
    if w.shape[2] == 4:
        al = (w[:, :, 3:4].astype(np.float32) / 255.0) * 0.55; im[:] = (im * (1 - al) + w[:, :, :3] * al).astype(np.uint8)
    im[sari] = (0, 255, 255)
    fo = np.array(hj['ayak_izi_poligon_resim_px']); fr = np.array(hj['avlu_cercevesi_resim_px']); x0, y0 = min(fo[:, 0].min() - 6, fr[:, 0].min()), min(fo[:, 1].min() - 6, fr[:, 1].min()); x1, y1 = max(fo[:, 0].max() + 6, fr[:, 0].max()), max(fo[:, 1].max() + 6, fr[:, 1].max())
    cer3072 = [[x0, y0], [x1, y0], [x1, y1], [x0, y1]]
    cer = [list(g(q)) for q in cer3072]; ayak = [list(g(q)) for q in hj['ayak_izi_poligon_resim_px']]
    cv2.polylines(im, [np.array(cer, np.int32).reshape(-1, 1, 2)], True, (255, 90, 0), 4, cv2.LINE_AA)
    return list(g(hj['F_resim_px'])), cer, ayak, dict(a=(ax, ay), o=a0), cer3072, hj['resim_px']
def yap(d, F, n3, key=None):
    x, y = F
    r = (int(x - 140), int(y - 8), int(x + 20), int(y + 72)); r = (max(r[0], 0), max(r[1], 0), min(r[2], 1535), min(r[3], 1023))
    p = os.path.join(d, '3_duzeltme_isaretli.png'); im = cv2.imread(p)
    if im.shape[:2] != (1024, 1536): raise SystemExit('boyut ' + d)
    if not os.path.exists(p + '.oncesi'): cv2.imwrite(p + '.oncesi.png', im); os.replace(p + '.oncesi.png', p + '.oncesi')
    else: im = cv2.imread(p + '.oncesi', cv2.IMREAD_COLOR) if False else cv2.imdecode(np.fromfile(p + '.oncesi', np.uint8), 1)
    gh = hayalet_uygula(im, key) if key else None
    if gh:
        x, y = gh[0]; r = (int(x - 140), int(y - 8), int(x + 20), int(y + 72)); r = (max(r[0], 0), max(r[1], 0), min(r[2], 1535), min(r[3], 1023))
        cd = os.path.join(KO, 'notlar', 'inceleme', 'n299', 'cerceve'); os.makedirs(cd, exist_ok=True)
        json.dump(dict(harita=key, resim_px=gh[5], cerceve_resim_px=[[round(a, 1), round(b, 1)] for a, b in gh[4]], resim_3_duzeltme='3_duzeltme_isaretli.png (E tuval 1536x1024)', cerceve_3_duzeltme_px=[[round(a, 1), round(b, 1)] for a, b in gh[1]], hayalet_ayak_izi_poligon_px=[[round(a, 1), round(b, 1)] for a, b in gh[2]], F_px=[round(x, 1), round(y, 1)], donusum='boyali 3072x2048 px -> dunya (avlu.json sol_ust, 1.875/px) -> E tuval px; kol C orijinal koordinatlari hayalet/%s.json (avlu_cercevesi_resim_px)' % key), open(os.path.join(cd, key + '.json'), 'w', encoding='utf-8'), indent=1)
    fj = F_json(d, key)   # N306: F = BOYALI yol ucu (olculmus, kopru_ayagi/<h>.json); kutu F merkezli
    if fj: x, y = fj; r = (max(int(x - 120), 0), max(int(y - 40), 0), min(int(x + 40), 1535), min(int(y + 40), 1023))
    try:   # N309: kirmizi X halkasi ile F kutusu arasinda >=10 px bosluk: kutu F'yi icinde tutarak kisaltilir
        t0 = tasi_oku(key) if key else []
        if t0:
            sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar')); import e_paketi_uret as E0, bplus_model as M0
            sp0_ = M0.veri(E0.tablo(), 'harita_' + key)['spots']; Pw0 = Pw_avlu4(key)
            for m in t0:
                q = Pw0((sp0_[m['yuva'] - 1][0], sp0_[m['yuva'] - 1][1] + 22)); cx_, cy_ = int(q[0]), int(q[1])
                for (gx_, gy_) in ([(int(w[0]), int(w[1])) for w in [Pw0((m['yeni'][0], m['yeni'][1] + 22))]] if m['yeni'] else []) + [(cx_, cy_)]:
                    if gx_ + 66 + 10 > r[0] and gx_ - 66 - 10 < r[2] and gy_ + 30 + 10 > r[1] and gy_ - 30 - 10 < r[3]:
                        if gy_ - 30 - 10 > y: r = (r[0], r[1], r[2], min(r[3], gy_ - 40))
                        elif gy_ + 30 + 10 < y: r = (r[0], max(r[1], gy_ + 40), r[2], r[3])
    except Exception as e0: print('F kutu kisaltma atlandi', repr(e0)[:80])
    cv2.rectangle(im, r[:2], r[2:], (0, 140, 255), 4, cv2.LINE_AA); cv2.putText(im, 'F', (r[0] + 8, r[1] + 32), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 140, 255), 3, cv2.LINE_AA)
    tasi = tasi_oku(key) if key else []; TT = ''
    if tasi:
        sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar')); import e_paketi_uret as E, bplus_model as M
        sp = M.veri(E.tablo(), 'harita_' + key)['spots']; Pw = Pw_avlu4(key); RX, RY = 66, 30
        for n_, m in enumerate(tasi, 1):
            a = Pw((sp[m['yuva'] - 1][0], sp[m['yuva'] - 1][1] + 22)); c = (int(a[0]), int(a[1])); b = Pw((m['yeni'][0], m['yeni'][1] + 22)) if m['yeni'] else None; g = (int(b[0]), int(b[1])) if b else None
            cv2.ellipse(im, c, (RX, RY), 0, 0, 360, (0, 0, 255), 3, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] - 14), (c[0] + 22, c[1] + 14), (0, 0, 255), 6, cv2.LINE_AA); cv2.line(im, (c[0] - 22, c[1] + 14), (c[0] + 22, c[1] - 14), (0, 0, 255), 6, cv2.LINE_AA); cv2.putText(im, 'R%d' % n_, (c[0] - 14, c[1] + RY + 28), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2, cv2.LINE_AA)
            if g is None:
                TT += ('Plate R%d (RED X at Image %d (%d,%d)) is REMOVED completely: paint natural ground in its place, matching the surroundings, no ring, no shadow, no stone remains; it gets NO replacement. ' % (n_, n3, c[0], c[1])); continue
            cv2.ellipse(im, g, (RX, RY), 0, 0, 360, (0, 220, 0), 4, cv2.LINE_AA); cv2.putText(im, 'G%d' % n_, (g[0] - 14, g[1] - RY - 6), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 220, 0), 2, cv2.LINE_AA)
            TT += ('Plate R%d (RED X at Image %d (%d,%d)) is REMOVED completely: paint natural ground in its place, matching the surroundings, no ring, no shadow, no stone remains. NEW plate G%d: inside the GREEN RING at Image %d (%d,%d) paint ONE new round stone tower platform exactly like the existing plates (same size, perspective, light, weathering); if the ground there is not flat and clear, first paint a small cleared flat patch of the same ground type. ' % (n_, n3, c[0], c[1], n_, n3, g[0], g[1]))
    cv2.imwrite(p, im)
    t = open(os.path.join(d, 'istem.txt'), encoding='utf-8').read()
    madde = (f"{MARK}: at the road end F (about Image {n3} ({round(x)},{round(y)}), inside the ORANGE rectangle in Image {n3} from ({r[0]},{r[1]}) to ({r[2]},{r[3]})) the castle bridge or stairs will meet the ground. Paint the last 60-100 px of the dirt road before F as worn, eroded flagstone paving: soil mixed with stone, ragged scattered edges, the same stone colour and texture as the castle bridge and gate stones; the dirt road must blend softly into this stone (no hard seam, no two different textures meeting along a straight line); the bridge foot will stand ON this paving, so it must look grounded, not stuck on top of the road. Paint ONLY this road-end ground. Do NOT draw any castle, bridge, stairs or gate sprite, and do not move or reshape the road. The orange rectangle is a marking only and must not appear in the result.\n\n")
    if TT:
        TT = ('REMOVE A BUILD PLATE (two towers overlapped each other on screen, so one plate goes away): ' if all(m['yeni'] is None for m in tasi) else 'MOVE BUILD PLATES (two towers overlapped each other on screen, so one plate of each pair moves): ') + TT.strip() + '\n\n'
        t = re.sub(r'(MOVE BUILD PLATES|REMOVE A BUILD PLATE) \(.*?\n\n', '', t, flags=re.S); t = t.replace('TASK (one job, output ONE image)', 'TASK (two jobs, output ONE image)').replace('TASK (two jobs, output ONE image)\n1. COURTYARD', 'TASK (two jobs, output ONE image)\n1. COURTYARD'); t = t.replace('2. ', '', 0)
        t = t.replace('moving, adding or removing any build plate;', 'moving, adding or removing any build plate other than those in the plate job;').replace('every build plate, every road', 'every build plate except those in the plate job, every road')
        i0 = t.index('FORBIDDEN'); t = t[:i0] + TT + t[i0:]
    if MARK in t:
        t = re.sub(re.escape(MARK) + r': at the road end F.*?result\.\n\n', lambda m: madde, t, flags=re.S)
    else:
        i = t.index('FORBIDDEN'); t = t[:i] + madde + t[i:]
    assert t.index('FORBIDDEN') > t.index(MARK); open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(t)
    print(os.path.basename(d), 'F', round(x), round(y), r)
def zip_(ad, pat):
    zp = os.path.join(KO, 'teslim', 'e_paketi_v2', ad); z = zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED); n = 0
    for d in sorted(glob.glob(os.path.join(KUL, pat))):
        for f in sorted(os.listdir(d)):
            if f.endswith('.oncesi'): continue
            z.write(os.path.join(d, f), os.path.basename(d) + '/' + f); n += 1
    z.close(); print(ad, n)
if __name__ == '__main__':
    for d in sorted(glob.glob(os.path.join(KUL, '5[1-4]_*_avlu'))):
        k = re.match(r'\d+_harita(\d+)_(tam|donus)_avlu', os.path.basename(d)); yap(d, F_avlu4(d), 3, 'stage%d_%s' % (int(k.group(1)), k.group(2)))
    for d in sorted(glob.glob(os.path.join(KUL, '4[5-9]_*_birlesik'))): yap(d, F_bir(d), 3)
    zip_('E_avlu-4.zip', '5[1-4]_*_avlu'); 
    z = zipfile.ZipFile(os.path.join(KO, 'teslim', 'e_paketi_v2', 'E_birlesik-2.zip'), 'w', zipfile.ZIP_DEFLATED)
    for d in sorted(glob.glob(os.path.join(KUL, '4[5-9]_*_birlesik'))):
        for f in sorted(os.listdir(d)):
            if not f.endswith('.oncesi'): z.write(os.path.join(d, f), os.path.basename(d) + '/' + f)
    z.close(); print('birlesik-2', len(zipfile.ZipFile(os.path.join(KO, 'teslim', 'e_paketi_v2', 'E_birlesik-2.zip')).namelist()))
