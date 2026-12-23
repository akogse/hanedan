# N287: konum (dx,dy) + G birlikte arama (avlu bagli harita): en buyuk G; kisitlar: taban >=%97 avlu/onsur, yuva ortusmesi yok, G8g yol>=113, ekran (ust HUD+8, kenar, alt HUD) 844x390 ve 1050x450.
# python araclar/n287_konum_ara.py stage4_donus [stage10_donus ...]
import json, math, os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from n277_kale_ara import ic, KF, BB, ekran_G, dxdy
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
dok = json.load(open(os.path.join(KOK, 'notlar/inceleme/n277/dok.json'))); cam = json.load(open(os.path.join(KOK, 'notlar/inceleme/n277/kamera_b.json')))
spr = np.asarray(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))[:, :, 3] > 40
sp = spr.copy(); sp[:int(1200 * 0.80)] = False; ys, xs = np.nonzero(sp); ys = ys[::37]; xs = xs[::37]
for k in sys.argv[1:]:
    e = dok[k]; a = e['av']; O = a['onsur']; _d = dxdy(k); ank = (a['ank']['x'] + _d[0], a['ank']['y'] + _d[1]); kapi = a['kapi']
    yol = [q for P in e['paths'] for q in P if math.hypot(q[0] - kapi['x'], q[1] - kapi['y']) > 220]
    def ok(G, F):
        L = F[0] - KF[0] * G; T0 = F[1] - KF[1] * G
        n = sum(1 for yy, xx in zip(ys, xs) if (lambda q: ic(q, a['poli']) or (O['x'] <= q[0] <= O['x'] + O['w'] and O['y'] <= q[1] <= O['y'] + O['h']))((L + xx / 1200 * G, T0 + yy / 1200 * G)))
        if n / len(ys) < 0.97: return 'taban'
        bx0, by0, bx1, by1 = L + BB[0] * G, T0 + BB[1] * G, L + BB[2] * G, T0 + BB[3] * G
        for (sx, sy) in e['spots']:
            if bx0 < sx + 120 and bx1 > sx - 120 and by0 < sy + 75 and by1 > sy - 352: return 'yuva'
        for (qx, qy) in yol:
            if bx0 <= qx <= bx1 and T0 + 0.62 * G <= qy <= by1: return 'yol-on'
            if math.hypot(max(bx0 - qx, 0, qx - bx1), max(T0 + 0.62 * G - qy, 0, qy - by1)) < 113: return 'G8g'
        return None
    best = None; mevcut = None
    for ddx in range(-150, 151, 25):
        for ddy in range(-150, 151, 25):
            F = (ank[0] + ddx, ank[1] + ddy); lims = []
            for ekr in ('844x390', '1050x450'):
                c = cam[f'{k}_{ekr}']; z, W, H = c['z'], c['W'], c['H']; lims.append(ekran_G(F, c['mx'] - W / z / 2, c['my'] - H / z / 2, z, W, H, c['MU'], c['MA'], 8, c['ch'])[0])
            lim = min(lims); lo, hi = 250, min(lim, 1200)
            if hi < lo or ok(lo, F): continue
            while hi - lo > 4:
                m = (lo + hi) / 2
                if ok(m, F): hi = m
                else: lo = m
            # lo: basarili; en buyuk G yaklasik (monoton varsayim)
            if best is None or lo > best[0]: best = (int(lo), ddx, ddy, int(lim))
    print(k, 'en iyi (G, dx, dy, ekranLim) =', best, '| mevcut ankraj', ank)
