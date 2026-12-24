# N328/N329 v2: F (yol sonu/kale noktasi) kaydirma + takim halkasi G>=GMIN arama. python -X utf8 -E araclar/n318_takim2.py <key> "x,y;..." [GMIN=900]
# Yeni yol = orijinal yolun F.x-CUT oncesi noktalari + F. Plakalar halkaya <70 ise elenir. Cikti: aday F'ler (G, korunan plaka sayisi, F kaymasi).
import sys, os, json, math
sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import numpy as np, n325_tablo as T5, bplus_model as BM, e_paketi_uret as E, duzeltme2_genel as D, harita_denetim as HD
key = sys.argv[1]; spots = [tuple(map(float, s.split(','))) for s in sys.argv[2].split(';')]; GMIN = float(sys.argv[3]) if len(sys.argv) > 3 else 900
T = E.tablo(); hk = 'harita_' + key; tb = T[hk]; kt, Gx, Gy, Gw, s = D.geom(tb, 1536); d = HD.veri()[hk]; v = BM.veri(T, hk)
paths = [np.array(p, float) for p in d['paths']]; F0 = paths[0][-1].copy()
inv = lambda cx, cy: (((cx - 166.75) / 0.7829) / s + Gx, ((cy - 111.17) / 0.7829) / s + Gy)
print('GEOM', kt, Gx, Gy, Gw, s, F0)
x0, y0 = inv(0, 0); x1, y1 = inv(1536, 1024); lim = (x0, y0, x1, y1)
def yeni_yol(p, F, cut=0):
    k = [q for q in p if q[0] < F[0] - 1]; return np.array(k + [F])
res = []; REAS = {}
def yeni_yol2(p, F):
    j = int(np.argmin(np.hypot(*(p[:-1] - F).T))); return np.vstack([p[:j + 1], F]), float(np.hypot(*(p[j] - F)))
for dx in range(int(os.environ.get("N318_DX0", -800)), int(os.environ.get("N318_DX1", 100)) + 1, 30):
    for dy in range(-400, 401, 30):
        F = F0 + np.array([dx, dy], float)
        if not (lim[0] < F[0] < lim[2] and lim[1] < F[1] < lim[3]): continue
        if F[1] < float(os.environ.get('N318_FYMIN', -1e9)): continue
        P2 = []; dist = 0
        for p in paths:
            q, dd_ = yeni_yol2(p, F); P2.append(q); dist = max(dist, dd_)
        if dist > float(os.environ.get("N318_DMAX", 130)): continue
        scr = []; ok = True
        for ad, w, h in BM.SC:
            W = 1080.0 * w / h
            try: a = BM.acilis(v['tb'], spots, tuple(F), v['alan'], W, 1080.0)
            except Exception: ok = False; break
            scr.append((ad, W, a['vl'], a['vt'], a['z0r']))
        if not ok: continue
        for G in (946, 920, 900, 860, 820, 780, 740, 700):
            if G < GMIN: continue
            H = T5.halka(F, G); top = H.copy(); top[:, 1] -= T5.HW / 1200 * G; allp = np.vstack([H, top]); neden = None
            if allp[:, 0].min() < lim[0] or allp[:, 0].max() > lim[2] or allp[:, 1].min() < lim[1] or allp[:, 1].max() > lim[3]: neden = 'tuval'
            if neden is None:
                for ad, W, vl, vt, z in scr:
                    sx = (allp[:, 0] - vl) * z; sy = (allp[:, 1] - vt) * z
                    if sx.min() < 0 or sx.max() > W or sy.min() < 0 or sy.max() > 1080: neden = 'ekran ' + ad; break
                    for (a0, b0, a1, b1) in T5.hud(W):
                        if ((sx > a0) & (sx < a1) & (sy > b0) & (sy < b1)).any(): neden = 'HUD ' + ad; break
                    if neden: break
            if neden is None:
                for p in P2:
                    cx = ((p[:, 0] - F[0]) / G + T5.KF[0]) * 1200; cy = ((p[:, 1] - F[1]) / G + T5.KF[1]) * 1200
                    ins = T5.ic(H, p); ins = [j for j in range(len(p)) if ins[j] and not T5.OPN((cx[j], cy[j]))]
                    if ins: neden = 'yol'; break
            REAS[neden] = REAS.get(neden, 0) + 1
            if neden is None:
                keep = [sp for sp in spots if not (T5.ic(H, [sp])[0] or np.hypot(*(H - np.array(sp)).T).min() < 70)]
                res.append((G, len(keep), int(F[0]), int(F[1]), round(dist), round(math.hypot(dx, dy)))); break
os.chdir(cw)
print('NEDEN', REAS)
res.sort(key=lambda r: (-r[0], -r[1], r[4], r[5])); print(key, 'aday', len(res)); print(res[:8]); print("YAKIN", sorted([r for r in res if r[4] <= 90], key=lambda r: (-r[0], r[4]))[:8]); print("SAĞ", sorted([r for r in res if r[2] >= 1500], key=lambda r: -r[2])[:6])
