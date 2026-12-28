# 28 Ara: yuvalari yolun KENARINA dizer: yola binmez, yoldan kopmaz (bosluk 6..MAK px), nesneye/kaleye/kahramana/baska yuvaya degmez. Iyi duran yuva kipirdamaz.
# python yerlestir.py <kare_json_dizini> [bolum..]  -> cikti: /tmp/h/yer/<b>.json {yuva: [x, y]}
import json, sys, os, numpy as np, random
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from nesne import B
SABIT = [(110, 680, 108, 118), (335, 712, 125, 62), (1465, 720, 215, 72), (1485, 640, 115, 42)]
AZ, MAK = 7, 40
def coz(b, dizin, N=400):
    a, ry, rh, F = B[b]; d = json.load(open(f'{dizin}/{b}_844x390.json')); k = 1688 / d['W'] * d['z']; F = F + SABIT
    Q = np.concatenate([(lambda p: (p[:-1] * (1 - t) + p[1:] * t).reshape(-1, 2))(np.array(p, float)) for p in d['paths'] for t in [np.linspace(0, 1, 8)[:, None, None]]])
    Q = (Q - [d['vx'], d['vy']]) * k; Q = Q[(Q[:, 0] > -60) & (Q[:, 0] < 1750)]
    def bos(x, y):
        v = Q - [x, y]; r = np.hypot(v[:, 0], v[:, 1]) + 1e-6; c, s = v[:, 0] / r, v[:, 1] / r; return float((r - a * ry / np.hypot(ry * c, a * s)).min()) - rh
    def engel(x, y): return any(((x - e[0]) / (e[2] + a - 6)) ** 2 + ((y - e[1]) / (e[3] + ry - 6)) ** 2 < 1 for e in F)
    def uygun(x, y): return 140 <= x <= 1560 and 208 <= y <= 725 and AZ <= bos(x, y) <= MAK and not engel(x, y)
    def cak(p, q): dx, dy = abs(p[0] - q[0]), abs(p[1] - q[1]); return (dx / (2 * a + 5)) ** 2 + (dy / (2 * ry + 5)) ** 2 < 1 or (dx < a * 1.1 and dy < ry * 2.9)
    S = [((x - d['vx']) * k, (y + 25 - d['vy']) * k) for x, y in d['spots']]; n = len(S)
    ADAY = [(x, y) for x in range(70, 1624, 6) for y in range(208, 726, 6) if uygun(x, y)]
    iyi = [i for i in range(n) if (AZ - 3 <= bos(*S[i]) <= MAK + 6 or uygun(*S[i])) and not engel(*S[i])]
    en = None; rnd = random.Random(b)
    for t in range(N):
        P = {}; tut = iyi if t < N // 2 else rnd.sample(iyi, max(0, len(iyi) - rnd.randint(1, 1 + len(iyi) // 2)))
        for i in tut:
            if not any(cak(S[i], q) for q in P.values()): P[i] = S[i]
        kal = [i for i in range(n) if i not in P]; rnd.shuffle(kal); C = [c for c in ADAY if not any(cak(c, q) for q in P.values())]
        for i in kal:
            if not C: break
            # yola yakin, eski yerine yakin, digerlerinden ayrik
            C1 = rnd.sample(C, min(len(C), 60)); c = min(C1, key=lambda c: np.hypot(c[0] - S[i][0], c[1] - S[i][1]) * (.25 if t % 2 else .05) + rnd.random() * 60 + (min(np.hypot(c[0] - q[0], (c[1] - q[1]) * 1.6) for q in P.values()) if P else 0) * (.6 if t % 4 < 2 else -.1))
            P[i] = c; C = [q for q in C if not cak(q, c)]
        m = sum(np.hypot(P[i][0] - S[i][0], P[i][1] - S[i][1]) for i in P) + 4000 * (n - len(P)) + 250 * sum(P[i] != S[i] for i in P)
        if en is None or m < en[0]: en = (m, dict(P))
    P = en[1]; Y = {i + 1: [round(P[i][0] / k + d['vx']), round(P[i][1] / k + d['vy'] - 25)] for i in P if P[i] != S[i]}
    print(f"{b}: {n} yuva, degisen {sorted(Y)}, sigmayan {[i + 1 for i in range(n) if i not in P]}, kotu {[i + 1 for i in range(n) if i not in iyi]}", flush=True)
    return dict(yeni=Y, yok=[i + 1 for i in range(n) if i not in P], ekran={i + 1: P[i] for i in P}, a=a, b=ry)
if __name__ == '__main__':
    os.makedirs('/tmp/h/yer', exist_ok=True)
    for b in (map(int, sys.argv[2:]) if len(sys.argv) > 2 else B): json.dump(coz(b, sys.argv[1]), open(f'/tmp/h/yer/{b}.json', 'w'))
