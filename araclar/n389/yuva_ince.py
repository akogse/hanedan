# 30 Ara: yuva_coz.py'nin nesne ve yoldan kopma sinirli hali (araclar/n389/nesne.py isaretleri); yalniz kusuru olan yuvayi, en az kaydirarak duzeltir.
# N385: kapinin gordugu maskelerle (harita_kapisi.py --kare -> .npz) yuva yerlerini cozer: taban-yol, ortme, HUD, kadraj, kahraman, plaka degmesi.
# python -X utf8 araclar/n389/yuva_ince.py <npz_dizini> <harita> [sure_sn]   -> <npz_dizini>/<harita>_coz.json {yuva_no: [dx, dy]} (dunya birimi)
import sys, os, json, glob, time, math, numpy as np, cv2
d, ad = sys.argv[1], sys.argv[2]; SURE = float(sys.argv[3]) if len(sys.argv) > 3 else 150
PLA, PLB = 115.5, 64
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from nesne import B as NES
BOLUM = {**{f'h{(a := (b - 1) // 4 * 2 + 1 + ((b - 1) % 4 if (b - 1) % 4 < 2 else (b - 1) % 4 - 2)):02d}{"t" if (b - 1) % 4 < 2 else "d"}': b for b in range(1, 33)}, 'h99t': 99, 'kizilay_tam': 199}
UZAK = 100     # plaka kenari ile yol arasi en cok (dunya): kule yoldan kopmasin
AG = 0.009     # birim kaydirma bedeli
YASAK, AGIZ = [], None
class Ekran:
    def __init__(s, f):
        z = np.load(f); B = json.loads(str(z['bilgi'])); I = B['I']; s.ad = f
        s.z, s.vx, s.vy, s.ox, s.oy = I['z'], I['vx'], I['vy'], I['ox'], I['oy']
        s.hud, s.kale, s.kah, s.der, s.kd = z['hud'], z['kale'], z['kah'], B['der'], B['kd']; s.H, s.W = s.hud.shape
        s.mes = cv2.distanceTransform((~z['yol']).astype(np.uint8), cv2.DIST_L2, 5) / s.z
        s.plaka = I['plaka']; s.halka = I['halka']; s.kahn = max(1, s.kah.sum())
        s.parca = []
        for ku, uz in zip(z['kule'], z['uzun']):
            P = []
            for m in (ku, uz):
                ys, xs = np.nonzero(m)
                if len(ys) < 30: P.append(None); continue
                x0, y0 = xs.min(), ys.min(); c = m[y0:ys.max() + 1, x0:xs.max() + 1]
                alt = np.percentile(ys, 99.5); yuk = alt - ys.min(); b_ = ys >= alt - .2 * yuk
                a, b = np.percentile(xs[b_], 2), np.percentile(xs[b_], 98); cx, rx = (a + b) / 2, (b - a) / 2; ry = rx * .44
                P.append((c, x0, y0, cx, alt - ry, rx, ry, c[:int(.15 * c.shape[0]) + 1]))
            s.parca.append(P)
def tuval(E, p, dx, dy):
    """parcayi (dx, dy) piksel kaydirip (maske, x0, y0) verir"""
    return p[0], p[1] + dx, p[2] + dy
def kesisim(a, ax, ay, b, bx, by):
    x0, y0 = max(ax, bx), max(ay, by); x1, y1 = min(ax + a.shape[1], bx + b.shape[1]), min(ay + a.shape[0], by + b.shape[0])
    if x1 <= x0 or y1 <= y0: return None
    return (slice(y0 - ay, y1 - ay), slice(x0 - ax, x1 - ax)), (slice(y0 - by, y1 - by), slice(x0 - bx, x1 - bx))
def ekranda(E, m, x, y):
    k = kesisim(m, x, y, E.hud, 0, 0)
    return k
def tek(E, i, D):
    """yuva i'nin kendi basina kusuru (yol, HUD, kadraj, kahraman)"""
    c = 0.0; dx, dy = D; q = E.plaka[i]; z = E.z
    px, py = (q[0] + dx - E.vx) * z + E.ox, (q[1] + dy - E.vy) * z + E.oy
    a, b = PLA * q[2] * z, PLB * q[2] * z
    if px - a < 1 or px + a > E.W - 1 or py + 2 * b > E.H - 1 or py - b < 0: return 1e3
    if D != (0, 0):
        u, u0 = nesne_uz(q[0] + dx, q[1] + dy), nesne_uz(q[0], q[1])
        if u < 1 and u < u0 - .02: c += 4 + (1 - u) * 6
    e = np.zeros((int(2 * b) + 3, int(2 * a) + 3), np.uint8); cv2.ellipse(e, (e.shape[1] // 2, e.shape[0] // 2), (max(2, int(a * .9)), max(2, int(b * .9))), 0, 0, 360, 1, -1); e = e.astype(bool)
    ex, ey = int(px) - e.shape[1] // 2, int(py) - e.shape[0] // 2
    for M, sinir, ag in ((E.hud, .012, 4), (E.kale, .02, 4)):
        k = kesisim(e, ex, ey, M, 0, 0)
        if k:
            f = (e[k[0]] & M[k[1]]).sum() / max(1, e.sum())
            if f > sinir: c += ag * (1 + f * 5)
    k = kesisim(e, ex, ey, E.mes, 0, 0)
    if k and D != (0, 0):
        v = E.mes[k[1]][e[k[0]]]
        if v.size and v.min() > UZAK: c += 3 + (v.min() - UZAK) * .1
    k = kesisim(e, ex, ey, E.kah, 0, 0)
    if k:
        f = (e[k[0]] & E.kah[k[1]]).sum() / E.kahn
        if f > .03: c += 3 + f * 5
    u = math.hypot((E.halka[0] - q[0] - dx) / (PLA * q[2]), (E.halka[1] - q[1] - dy) / (PLB * q[2]))
    if u < 1.75: c += 3 + (1.75 - u) * 3
    ddx, ddy = int(round(dx * z)), int(round(dy * z))
    if AGIZ and E.der[i]:   # N388: kule govdesi kopru agzini ve son 150 birim yolu kapatmasin (oyuncu dusmanin kapiya vardigini gorur)
        mx, my = (AGIZ[0] - E.vx) * z + E.ox, (AGIZ[1] - E.vy) * z + E.oy; r = 105 * z
        for p in E.parca[i]:
            if p is None: continue
            x0, y0 = p[1] + ddx, p[2] + ddy; x1, y1 = x0 + p[0].shape[1], y0 + p[0].shape[0]
            w = min(x1, mx + r * .7) - max(x0, mx - r); h_ = min(y1, my + r * .7) - max(y0, my - r * .4)
            if w > 0 and h_ > 0: c += 3 + 4 * w * h_ / (r * r)
    for n, p in enumerate(E.parca[i]):
        if p is None: continue
        if E.der[i] and E.der[i][1] + dy > E.halka[1]:       # onde duran kule kahramani kapatmasin
            k = kesisim(p[0], p[1] + ddx, p[2] + ddy, E.kah, 0, 0)
            if k:
                f = (p[0][k[0]] & E.kah[k[1]]).sum() / E.kahn
                if f > .08: c += 2 + f * 8
        cx, cy, rx, ry = p[3] + ddx, p[4] + ddy, p[5], p[6]
        el = np.zeros((int(2 * ry) + 3, int(2 * rx) + 3), np.uint8); cv2.ellipse(el, (el.shape[1] // 2, el.shape[0] // 2), (max(2, int(round(rx))), max(2, int(round(ry)))), 0, 0, 360, 1, -1); el = el.astype(bool)
        x, y = int(round(cx)) - el.shape[1] // 2, int(round(cy)) - el.shape[0] // 2
        k = kesisim(el, x, y, E.mes, 0, 0)
        if k:
            v = E.mes[k[1]][el[k[0]]]
            if v.size and v.min() < 11: c += 2 + (11 - v.min()) * .15 + (v < 11).mean() * 4
        t = p[7]; k = kesisim(t, p[1] + ddx, p[2] + ddy, E.hud, 0, 0)
        ust = p[2] + ddy
        if ust <= 0: c += 3 + (1 - ust) * .2
        elif k:
            f = (t[k[0]] & E.hud[k[1]]).sum() / max(1, t.sum())
            if f > .004: c += 2 + f * 10
    return c
def cift(E, i, j, Di, Dj):
    """i-j cifti: plaka degmesi + arkadakinin ortulme orani (toplanabilir yaklasim)"""
    c = 0.0; qi, qj = E.plaka[i], E.plaka[j]
    h = math.hypot((qi[0] + Di[0] - qj[0] - Dj[0]) / (2 * PLA * qi[2]), (qi[1] + Di[1] - qj[1] - Dj[1]) / (2 * PLB * qi[2]))
    if h < 1.03: c += 3 + (1.03 - h) * 8
    return c
def ortme(E, i, D, n_):
    """yuva i'deki kulenin onundekiler + kale tarafindan ortulme orani"""
    p = E.parca[i][n_]
    if p is None or not E.der[i]: return 0.0
    m, x, y = p[0], p[1] + int(round(D[i][0] * E.z)), p[2] + int(round(D[i][1] * E.z))
    der_i = (E.der[i][1] + D[i][1], i); on = None
    for j in range(len(D)):
        pj = E.parca[j][n_]
        if j == i or pj is None or not E.der[j] or (E.der[j][1] + D[j][1], j) <= der_i: continue
        k = kesisim(m, x, y, pj[0], pj[1] + int(round(D[j][0] * E.z)), pj[2] + int(round(D[j][1] * E.z)))
        if not k: continue
        if on is None: on = np.zeros_like(m)
        on[k[0]] |= pj[0][k[1]]
    if E.kd > E.der[i][0] + D[i][1]:
        k = kesisim(m, x, y, E.kale, 0, 0)
        if k:
            if on is None: on = np.zeros_like(m)
            on[k[0]] |= E.kale[k[1]]
    return 0.0 if on is None else float((m & on).sum()) / float(m.sum())
EK = [Ekran(f) for f in sorted(glob.glob(f'{d}/{ad}_*x*.npz'))]; assert EK, 'npz yok'
E8 = [e for e in EK if '844x' in e.ad][0]
def nesneler():
    r = []
    for x, y, a, b in NES.get(BOLUM[ad], (0, 0, 0, []))[3]:
        X, Y, A, B_ = (x / 2 - E8.ox) / E8.z + E8.vx, (y / 2 - E8.oy) / E8.z + E8.vy, a / 2 / E8.z, b / 2 / E8.z
        if 30 <= a <= 45 and 55 <= b <= 70 and x > 200: continue      # isaretli eski kahraman yeri (kahraman maskeden bilinir)
        r.append((X, Y, A, B_))
    return r
NS = nesneler()
def nesne_uz(x, y): return min([math.hypot((x - X) / (A + PLA - 12), (y - Y) / (B_ + PLB - 12)) for X, Y, A, B_ in NS] + [9.0])
n = len(EK[0].plaka); rng = np.random.default_rng(1)
D = [(0, 0)] * n
def yerel(i, v):
    """yuva i v'deyken onu ilgilendiren tum kusur"""
    D_ = list(D); D_[i] = v; c = 0.0
    for E in EK:
        c += tek(E, i, v)
        if c >= 1e3: return 1e9
        for j in range(n):
            if j != i: c += cift(E, i, j, v, D_[j])
        for n_ in (0, 1):
            for j in range(n):
                q, p = E.plaka[j], E.plaka[i]
                if j != i and abs(q[0] + D_[j][0] - p[0] - v[0]) > 330 and abs(q[0] + D_[j][0] - p[0] - D[i][0]) > 330: continue
                o = ortme(E, j, D_, n_)
                if o > .09: c += 1.5 + (o - .09) * 12
    return c + math.hypot(*v) * AG * len(EK) / 4
def toplam():
    r = []
    for E in EK:
        t = [round(tek(E, i, D[i]), 1) for i in range(n)]
        o = [max(ortme(E, i, D, 0), ortme(E, i, D, 1)) for i in range(n)]
        c = [(i + 1, j + 1) for i in range(n) for j in range(i + 1, n) if cift(E, i, j, D[i], D[j])]
        r.append((os.path.basename(E.ad)[:-4], {i + 1: v for i, v in enumerate(t) if v}, {i + 1: round(v, 2) for i, v in enumerate(o) if v > .10}, c))
    return r
print('once', toplam(), flush=True)
t0 = time.time(); tur = 0
while time.time() - t0 < SURE:
    tur += 1; degisti = False
    for i in rng.permutation(n):
        i = int(i); en = yerel(i, D[i]); enD = D[i]
        if en <= math.hypot(*D[i]) * AG * len(EK) / 4 + 1e-6: continue
        yar = min(270, 60 + 35 * tur)
        aday = [(D[i][0] + a, D[i][1] + b) for a in (-16, -8, 0, 8, 16) for b in (-16, -8, 0, 8, 16)]
        aday += [(int(rng.integers(-yar, yar + 1)), int(rng.integers(-yar * .8, yar * .8 + 1))) for _ in range(70)]
        for v in aday:
            if time.time() - t0 > SURE: break
            c = yerel(i, v)
            if c < en - 1e-6: en, enD = c, v
        if enD != D[i]: D[i] = enD; degisti = True
    if not degisti and tur > 8: break
print('sonra', toplam())
tas = {i + 1: [int(D[i][0]), int(D[i][1])] for i in range(n) if D[i] != (0, 0)}
json.dump(tas, open(f'{d}/{ad}_coz.json', 'w')); print('TASI', tas, 'tur', tur)
