# N382: en az kaydirmayla yola >=12 birim, ortme <=%10, plaka degmesin (n368/harita.py olcusu). once harita.py kosulmus olmali (dr.npy)
# python -X utf8 araclar/n382/yuva_ara.py <cfg.py> [yasak x0,y0,x1,y1 ...]  -> tasinan yuvalar (PADS/YENI icin)
import sys, os, json, tempfile, itertools, numpy as np
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.environ.get('N382_TMP', tempfile.gettempdir() + '/n382')
C = {}; exec(open(sys.argv[1], encoding='utf-8').read(), C); d = json.load(open(T + '/p6/d.json'))[C['KEY']]; W = 2 * d['z']
dr = np.load(f"{T}/cik/{C['AD']}/dr.npy"); Hp, Wp = dr.shape
im = np.array(Image.open(R + '/assets/kule_gozcu_3.webp').convert('RGBA').resize((int(222 * W), int(355 * W))))[:, :, 3] > 120; HH, WW = im.shape
EL = np.stack([126 * W * np.cos(np.linspace(0, 6.283, 72)), 62 * W * np.sin(np.linspace(0, 6.283, 72))], 1)
yasak = [tuple(map(float, a.split(','))) for a in sys.argv[2:]]
P = {k: np.array(v, float) * 2 for k, v in C['YENI'].items()}
def yol(p):
    q = (EL + p).astype(int); return dr[q[:, 1].clip(0, Hp - 1), q[:, 0].clip(0, Wp - 1)].min()
def ortme(a, P):
    p = P[a]; c = np.zeros_like(im)
    for b, o in P.items():
        dx, dy = int(o[0] - p[0]), int(o[1] - p[1])
        if b != a and dy > 0 and abs(dx) < WW and dy < HH:
            a0, b0 = max(0, dx), min(WW, WW + dx); c[dy:, a0:b0] |= im[:HH - dy, a0 - dx:b0 - dx]
    return (c & im).sum() / im.sum()
def degen(a, P): return any(b != a and np.hypot((P[b][0] - P[a][0]) / (252 * W), (P[b][1] - P[a][1]) / (124 * W)) < float(os.environ.get('N382_DEGEN', '1.02')) for b in P)
def kotu(P): return [a for a in P if yol(P[a]) < 12 or ortme(a, P) > .095 or degen(a, P)]
tas = {}
for tur in range(10):
    k0 = kotu(P)
    if not k0: break
    en = None
    for a in P:                                   # tek yuva tasima: kotu sayisini azaltan en kisa hamle
        o = np.array(C['YENI'][a], float) * 2
        for dx in range(-240, 241, 12):
            for dy in range(-180, 181, 12):
                c = o + (dx, dy); m = np.hypot(dx, dy)
                if en and (0, m) >= (en[0], en[1]): continue
                if any(x0 * 2 <= c[0] <= x1 * 2 and y0 * 2 <= c[1] <= y1 * 2 for x0, y0, x1, y1 in yasak) or yol(c) < 12: continue
                Q = dict(P); Q[a] = c
                if degen(a, Q): continue
                n = len(kotu(Q))
                if n < len(k0) and (en is None or (n, m) < (en[0], en[1])): en = (n, m, a, c)
    if not en:                                    # iki yuva birden
        ad = [a for a in P if any(np.hypot(*(P[a] - P[b])) < 220 for b in k0)]
        ad_ = lambda a: [o + (dx, dy) for o in [np.array(C['YENI'][a], float) * 2] for dx in range(-192, 193, 24) for dy in range(-144, 145, 24) if not any(x0 * 2 <= o[0] + dx <= x1 * 2 and y0 * 2 <= o[1] + dy <= y1 * 2 for x0, y0, x1, y1 in yasak) and yol(o + (dx, dy)) >= 12]
        cift = sorted(((np.linalg.norm(ca - np.array(C['YENI'][a]) * 2) + np.linalg.norm(cb - np.array(C['YENI'][b]) * 2), a, ca, b, cb) for a in k0 for b in ad if a != b for ca in ad_(a) for cb in ad_(b)), key=lambda t: t[0])
        for m, a, ca, b, cb in cift:
            Q = dict(P); Q[a] = ca; Q[b] = cb
            if degen(a, Q) or degen(b, Q) or ortme(a, Q) > .095 or ortme(b, Q) > .095 or len(kotu(Q)) >= len(k0): continue
            P = Q
            for x, c in ((a, ca), (b, cb)): tas[x] = (int(c[0] / 2), int(c[1] / 2)); print('tasi', x, C['YENI'][x], '->', tas[x])
            break
        else: print('cozulemeyen', k0); break
        continue
    P[en[2]] = en[3]; tas[en[2]] = (int(en[3][0] / 2), int(en[3][1] / 2)); print('tasi', en[2], C['YENI'][en[2]], '->', tas[en[2]], 'kalan', en[0])
print('TASINAN', tas, 'kotu', kotu(P))
