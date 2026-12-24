# N328/N329: kale TAKIMI ayak izi (halka) hayaleti: en buyuk G <= 946 (plaka>=70, yol halka icinde degil, E tuvali ve ekran/HUD icinde). kol C n325_tablo.py islevlerini OKUR (t270 kopyasi degistirilmez).
# python -X utf8 -E araclar/n318_takim.py <stage_key> "x,y;..."(dunya yuva) [GMAX] -> G ve halka poligonu (E 1536x1024 tuval px); json: notlar/inceleme/n328/<key>_takim.json
import sys, os, json, math
sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import numpy as np, n325_tablo as T5, bplus_model as BM, e_paketi_uret as E, duzeltme2_genel as D, harita_denetim as HD
key = sys.argv[1]; spots = [tuple(map(float, s.split(','))) for s in sys.argv[2].split(';')]; GMAX = float(sys.argv[3]) if len(sys.argv) > 3 else 946
T = E.tablo(); hk = 'harita_' + key; tb = T[hk]; kt, Gx, Gy, Gw, s = D.geom(tb, 1536); d = HD.veri()[hk]; v = BM.veri(T, hk)
if os.environ.get('N318_YOL'):
    _o = json.load(open(os.environ['N318_YOL'])); d['paths'] = _o['paths']; d['castle'] = tuple(_o['castle']); v['castle'] = tuple(_o['castle'])
path = np.array(d['paths'][0]); F = np.array(d['paths'][0][-1], float)
scr = []
for ad, w, h in BM.SC:
    W = 1080.0 * w / h; a = BM.acilis(v['tb'], spots, v['castle'], v['alan'], W, 1080.0); scr.append((ad, W, a['vl'], a['vt'], a['z0r']))
inv = lambda cx, cy: (((cx - 166.75) / 0.7829) / s + Gx, ((cy - 111.17) / 0.7829) / s + Gy)
x0, y0 = inv(0, 0); x1, y1 = inv(1536, 1024); lim = (x0, y0, x1, y1)
best = None; ned = {}
for G in range(int(GMAX), 300, -10):
    H = T5.halka(F, G); neden = None
    if not os.environ.get('N318_PRUNE'):
        for sp in spots:
            dd = np.hypot(*(H - np.array(sp)).T).min()
            if T5.ic(H, [sp])[0] or dd < 70: neden = 'plaka'; break
    if neden is None:
        cx = ((path[:, 0] - F[0]) / G + T5.KF[0]) * 1200; cy = ((path[:, 1] - F[1]) / G + T5.KF[1]) * 1200
        ins = T5.ic(H, path); ins = [j for j in range(len(path)) if ins[j] and not T5.OPN((cx[j], cy[j]))]
        if ins: neden = 'yol halka icinde'
    top = H.copy(); top[:, 1] -= T5.HW / 1200 * G; allp = np.vstack([H, top])
    if neden is None and (allp[:, 0].min() < lim[0] or allp[:, 0].max() > lim[2] or allp[:, 1].min() < lim[1] or allp[:, 1].max() > lim[3]): neden = 'tuval disi'
    if neden is None:
        for ad, W, vl, vt, z in scr:
            sx = (allp[:, 0] - vl) * z; sy = (allp[:, 1] - vt) * z
            if sx.min() < 0 or sx.max() > W or sy.min() < 0 or sy.max() > 1080: neden = 'ekran ' + ad; break
            for (a0, b0, a1, b1) in T5.hud(W):
                if ((sx > a0) & (sx < a1) & (sy > b0) & (sy < b1)).any(): neden = 'HUD ' + ad; break
            if neden: break
    if neden: ned[neden] = ned.get(neden, 0) + 1
    else: best = G; break
if best and os.environ.get('N318_PRUNE'):
    Hb = T5.halka(F, best); kept = [sp for sp in spots if not (T5.ic(Hb, [sp])[0] or np.hypot(*(Hb - np.array(sp)).T).min() < 70)]; print('KEPT', ';'.join('%d,%d' % sp for sp in kept))
os.chdir(cw)
if best is None: print(key, 'G YOK', ned); sys.exit()
H = T5.halka(F, best); px = lambda p: [(p[0] - Gx) * s * 0.7829 + 166.75, (p[1] - Gy) * s * 0.7829 + 111.17]
poly = [[round(a, 1), round(b, 1)] for a, b in [px(p) for p in H][::6]]
os.makedirs(os.path.join(KO, 'notlar', 'inceleme', 'n328'), exist_ok=True)
json.dump(dict(harita=key, G=best, F_dunya=list(map(float, F)), halka_E_tuval_px=poly), open(os.path.join(KO, 'notlar', 'inceleme', 'n328', key + '_takim.json'), 'w'), indent=1)
print(key, 'G', best, 'ret', ned, 'halka noktasi', len(poly))
