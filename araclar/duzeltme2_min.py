# N265: B+ ile hala kalan yuvalar icin EN KUCUK duzeltme: kalan (bad) plakalari asagi/yana en az kaydir; B+ 3 ekran madde 1+3 gecsin, SERT mesafe (yeni vs komsu), yola >=72 px.
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E, bplus_model as M, duzeltme2_olc as D2, duzeltme_oneri as DO
YASAK = {'s7': [[780, 250, 950, 390], [1000, 240, 1150, 380], [1210, 420, 1360, 560], [530, 330, 1360, 740]]}   # s7: yesil havuzlar + cadir/erzak (1536 px, gozle)
def calistir(ad, key, gx):
    T = E.tablo(); cfg = json.load(open(os.path.join(D2.D, ad, 'config.json'), encoding='utf-8')); P = [tuple(q) for q in cfg['plakalar']]
    yol = {k: DO_yol(c) for k, c in cfg['yollar'].items()}
    def kontrol(Pn, kaymis):
        r = M.tum(T, 'harita_' + key, spots=[D2.w(p) for p in Pn], gx=gx); return r
    r0 = kontrol(P, [])
    bad = sorted({i for v in r0.values() for i in v['bad']}); print(ad, 'mevcut bad', {s: v['bad'] for s, v in r0.items()})
    Pn = list(P); log = []
    for i in bad:
        best = None
        for d in range(6, 140, 4):
            for dx in (0, -24, 24, -48, 48, -72, 72):
                c = (P[i - 1][0] + dx, P[i - 1][1] + d); R = list(Pn); R[i - 1] = c
                if any(DO.yakin_yeni(c, q) for j, q in enumerate(R) if j != i - 1): continue
                ye = min(float(DO_dist(c, y)) for y in yol.values())
                if not (72 <= ye <= 125): continue
                if not (175 <= c[0] <= 1360): continue
                if any(k[0] <= c[0] <= k[2] and k[1] <= c[1] <= k[3] for k in YASAK.get(ad, [])): continue
                best = (d, dx, c); break
            if best: break
        if best: Pn[i - 1] = best[2]; log.append((i, [round(v) for v in P[i - 1]], [round(v) for v in best[2]]))
    r1 = kontrol(Pn, [])
    print(' sonra', {s: (v['bad'], v['m3px']) for s, v in r1.items()}, 'tasinan', log)
    return P, Pn, log, r1
import numpy as np
def DO_yol(c):
    c = np.array(c, float); L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(c, axis=0).T))]); t = np.arange(0, L[-1], 6.0); return np.stack([np.interp(t, L, c[:, 0]), np.interp(t, L, c[:, 1])], 1)
def DO_dist(p, y): return float(np.min(np.hypot(y[:, 0] - p[0], y[:, 1] - p[1])))
if __name__ == '__main__':
    for ad, key in (('h09', 'stage9_tam'), ('s7', 'stage7_tam')): calistir(ad, key, 397)
