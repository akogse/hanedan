# N306/N307: madde 5 (bant/HUD) + 6 (G8h) yerlesimle coz. Kol C kontrol islevlerini (BM.tum, DO.g8h) dogrudan kullanir.
# Kullanim (cwd = t270): python -X utf8 -E ../ko10/araclar/n306_coz.py <stage_key> [--uygula]
import sys, os, re, json, math
SP = os.path.abspath(os.path.join(os.getcwd(), '..')); sys.path.insert(0, os.path.join(SP, 't270', 'araclar'))
import yuva_yarar as Y, harita_denetim as HD, bplus_model as BM, e_paketi_uret as E, duzeltme_olc as DO
key = sys.argv[1]; UYG = '--uygula' in sys.argv; hk = 'harita_' + key; dd = HD.veri(); d = dict(dd[hk]); T = E.tablo(); KO = os.path.join(SP, 'ko10')
N280 = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n280', 'yesil_tasima.json'), encoding='utf-8')); N300 = json.load(open(os.path.join(SP, 'yd', 'yesil_n300.json')))
sp0 = [tuple(s) for s in d['spots']]; sp = list(sp0); mv = {t['yuva'] - 1: t for t in N280.get(key, {}).get('tasi', [])}
for i, t in mv.items(): sp[i] = tuple(t['yeni'])
rm = {t['yuva'] - 1 for t in N300.get(key, {}).get('tasi', []) if t['yeni'] is None}
idx = [i for i in range(len(sp)) if i not in rm]     # pl[k] = sp[idx[k]]
yol = {}
for i, p in enumerate(d['paths']):
    c = Y.TY.catmull(p) if len(p) > 3 else p; out = []
    for a, b in zip(c, c[1:]):
        n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
    yol[i] = out + [tuple(c[-1])]
kb = None
if d.get('ankraj'):
    G = d.get('kale') or 440; ax, ay = d['ankraj']; kb = (ax - 0.115 * G, ay - 0.915 * G, ax + 0.885 * G, ay + 0.085 * G)
VETO = {'stage7_tam': [(1326, 138, 230), (1720, 129, 230), (2122, 457, 230), (1498, 580, 430), (1700, 700, 300), (1100, 560, 260), (227, 282, 260), (150, 100, 300)]}
def need(dx, d0, dxe): return d0 - (d0 - 126.0) * dx / dxe if dx < dxe else 0.0
def sert(pl, only=None):
    for i in range(len(pl)):
        for j in range(i + 1, len(pl)):
            if only is not None and only not in (i, j): continue
            dx, dy = abs(pl[i][0] - pl[j][0]), abs(pl[i][1] - pl[j][1])
            if (dx < 60 and dy < need(dx, 150, 60)) or (dx < 80 and dy < need(dx, 180, 80)): return (i+1,j+1,round(dx),round(dy))
    return False
def olc(pl):
    r = BM.tum(T, hk, spots=pl); bad = sorted({b for v in r.values() for b in v['bad']}); hud = sum(v['m3px'] for v in r.values()); bos = DO.g8h(pl, yol, kb, ())
    olc.exc = sum(max(0, v['span'] - v['band']) for v in r.values())
    return bad, hud, bos
pl = [sp[i] for i in idx]; bad, hud, bos = olc(pl); exc = olc.exc; print('baslangic: bad', bad, 'hud', hud, 'g8h', len(bos), 'ornek', bos[:3])
log = []
if '--ver' in sys.argv:
    for a in sys.argv[sys.argv.index('--ver') + 1:]:
        if a.startswith('--'): break
        i, x, y = a.split(','); pl[int(i) - 1] = (float(x), float(y))
    b2, h2, o2 = olc(pl); kum = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if math.hypot((pl[i][0] - pl[j][0]) / 250.0, (pl[i][1] - pl[j][1]) / 126.0) < 1.0]; print('kum', kum); print('BOS', o2); print('VER bad', b2, 'hud', h2, 'g8h', len(o2), o2[:3], 'exc', olc.exc, 'sert', sert(pl)); sys.exit(0)
for it in range(8):
    if not bad and hud == 0 and not bos and exc <= 0: break
    hedef = bad[:] if bad else list(range(1, len(pl) + 1))
    if bad and exc > 0: pass
    best = None
    for b in hedef:
        base = [p for k, p in enumerate(pl) if k != b - 1]
        # aday: g8h bos yerleri + dar izgara
        cand = list(bos) if bos else []
        if True:
            ally = [q for c in yol.values() for q in c[::3]]
            for gx in range(int(min(p[0] for p in sp)) - 200, int(max(p[0] for p in sp)) + 200, 48):
                for gy in range(int(min(p[1] for p in sp)) - 200, int(max(p[1] for p in sp)) + 200, 48):
                    dm = min(math.hypot(gx - a, gy - b2_) for a, b2_ in ally)
                    if 110 < dm < 200 and all(math.hypot(gx - q[0], gy - q[1]) >= 100 for k2, q in enumerate(pl) if k2 != b - 1): cand.append((gx, gy))
            cand.sort(key=lambda c: math.hypot(c[0] - pl[b - 1][0], c[1] - pl[b - 1][1])); cand = cand[:150]
        if not cand: continue
        for (x, y) in cand:
            if any(math.hypot(x - a, y - b_) < r for a, b_, r in VETO.get(key, [])): continue
            if math.hypot(x - pl[b - 1][0], y - pl[b - 1][1]) < 120: continue
            t = list(pl); t[b - 1] = (x, y)
            if sert(t, b - 1) or any(math.hypot((x - q[0]) / 250.0, (y - q[1]) / 126.0) < 1.2 for k2, q in enumerate(pl) if k2 != b - 1): continue
            b2, h2, o2 = olc(t); e2 = olc.exc
            sk = (len(b2) * 1000 + (h2 > 0) * 500 + len(o2), e2)
            if best is None or sk < best[0]: best = (sk, b, (x, y), b2, h2, len(o2))
    if best is None: print('aday yok'); break
    sk, b, xy, b2, h2, no = best
    if sk >= (len(bad) * 1000 + (hud > 0) * 500 + len(bos), exc): print('iyilesme yok', best); break
    pl[b - 1] = xy; log.append((b, xy)); bad, hud, bos = olc(pl); exc = olc.exc; print('adim', it, 'plaka', b, '->', xy, ': bad', bad, 'hud', hud, 'g8h', len(bos))
print('SONUC bad', bad, 'hud', hud, 'g8h', len(bos), 'hamle', log)
json.dump(dict(key=key, hamle=[(idx[b - 1] + 1, list(xy)) for b, xy in log], bad=bad, hud=hud, g8h=len(bos)), open(os.path.join(KO, 'notlar', 'inceleme', 'n306', 'coz_%s.json' % key), 'w'))
