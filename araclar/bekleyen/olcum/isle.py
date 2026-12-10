import json, sys, cv2, numpy as np
sys.path.insert(0, '/tmp/h33')
from veri import D
from yasak import Y as YASAK
ESKI = json.load(open('/tmp/h33/eski.json'))
K = 1.5; Y0 = 160; RE = 2304; UE = 1296; SAG = RE - 20
KF = (0.115, 0.915)

def harita_no(key):
    if 'kizilay' in key: return '1'
    return key.split('stage')[1].split('_')[0]

def dens(P, step=6):
    o = []
    for a, b in zip(P, P[1:]):
        n = max(1, int(np.hypot(b[0]-a[0], b[1]-a[1]) / step))
        for t in range(n): o.append((a[0] + (b[0]-a[0]) * t / n, a[1] + (b[1]-a[1]) * t / n))
    o.append(P[-1]); return np.array(o, float)

def dunya(p):  # ekran -> dünya
    x, y = p[0] * 1.5, p[1] * 1.5
    return (round(x * K), round((y - Y0) * K))

def isle(no, bad_extra=None):
    key, yollar, ek = D[no]
    W = []
    G0 = ek.get('kale', 540)
    for Y in yollar:
        P = [dunya(p) for p in Y]
        cx, cy = P[-1]
        P[-1] = (round(cx - 0.3 * G0), round(cy + 0.3 * G0))
        x0, y0 = P[0]
        if x0 < 40: P = [(-90, y0)] + [p for p in P if p[0] > 0 or p is P[0]][0:]
        elif y0 < 200: P = [(x0 + (x0 - P[1][0]) * 2, y0 - 120)] + P
        elif y0 > UE - 30: P = [(x0, UE + 90)] + P
        # tekrar edenleri ayıkla
        Q = [P[0]]
        for p in P[1:]:
            if p != Q[-1]: Q.append(p)
        W.append(Q)
    # kale
    G = ek.get('kale', 540)
    P0 = dens(W[0], 2)
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P0, axis=0).T))])
    def at(d): i = np.searchsorted(L, d); i = min(max(i, 0), len(P0) - 1); return P0[i]
    dF = L[-1] - 70
    while dF > L[-1] - 300 and at(dF)[0] + (1 - KF[0]) * G > SAG: dF -= 10
    F = at(max(0, dF))
    if F[0] + (1 - KF[0]) * G > SAG: G = max(440, (SAG - F[0]) / (1 - KF[0]))
    kutu = (F[0] - KF[0] * G - 30, F[1] - KF[1] * G - 20, F[0] + (1 - KF[0]) * G, F[1] + 0.25 * G)
    # yan yollar kalenin önünde ana yola katılmalı
    uyari = []
    for j, P in enumerate(W[1:], 1):
        R = dens(P, 4)
        if np.min(np.hypot(R[:, 0] - F[0], R[:, 1] - F[1])) > 60: uyari.append(f'yol{j} kaleye ulaşmıyor')
    # kule yerleri
    h = harita_no(key)
    n = ESKI[h]['yuva']; nm = ek.get('maden', 0)
    im = cv2.imread(f'/tmp/h33/img/{no}_' + [f for f in __import__("os").listdir('/tmp/h33/img') if f.startswith(no + '_')][0][3:])
    hsv = cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 6), cv2.COLOR_BGR2HSV).astype(int)
    b, g, r = [cv2.GaussianBlur(im, (0, 0), 6)[..., i].astype(int) for i in range(3)]
    kotu = ((r > 190) & (g < 150) & (b < 110))  # lav / ateş
    kotu |= ((b > r + 45) & (b > 120) & (hsv[..., 1] > 90))  # açık su
    kotu |= (hsv[..., 2] < 28)  # uçurum / karanlık boşluk
    kotu |= ((hsv[..., 1] > 170) & (hsv[..., 2] > 200))  # parlak kristal / büyü
    if bad_extra is not None: kotu |= bad_extra
    lab = cv2.cvtColor(cv2.GaussianBlur(im, (0, 0), 3), cv2.COLOR_BGR2LAB).astype(np.float32)
    gri = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    doku = np.sqrt(np.maximum(cv2.blur(gri * gri, (31, 31)) - cv2.blur(gri, (31, 31)) ** 2, 0))
    yolm = np.zeros(im.shape[:2], np.uint8)
    for P in W:
        pts = np.array([(int(x / K), int(y / K + Y0)) for x, y in P], np.int32)
        cv2.polylines(yolm, [pts], False, 1, 40)
    halka = cv2.dilate(yolm, np.ones((150, 150), np.uint8)) & (1 - cv2.dilate(yolm, np.ones((70, 70), np.uint8)))
    halka[:Y0 + 30] = 0
    orn = lab[halka > 0]; med = np.median(orn, 0)
    dist = np.sqrt((((lab - med) * np.array([0.5, 1, 1])) ** 2).sum(-1))
    dist = cv2.blur(dist, (41, 25))
    dsiz = cv2.blur(doku, (41, 25))
    esik_d = np.percentile(dist[halka > 0], 75) * 1.25
    esik_t = np.percentile(dsiz[halka > 0], 65) * 1.25
    kenar = cv2.Canny(cv2.GaussianBlur(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY), (0, 0), 2.2), 40, 110).astype(np.float32)
    kyog = cv2.blur(kenar, (61, 37))
    esik_k = np.percentile(kyog[halka > 0], 70) * 1.35
    lav = ((r > 170) & (g < 160) & (b < 120) & (r - b > 90))
    kotu |= cv2.dilate(lav.astype(np.uint8), np.ones((61, 61), np.uint8)) > 0
    taban = kotu.copy() | (kyog > esik_k * 1.6)
    kotu = taban | (dist > esik_d) | (dsiz > esik_t) | (kyog > esik_k)
    gevsek = taban | (dist > esik_d * 1.5) | (dsiz > esik_t * 1.5)
    kotu = cv2.dilate(kotu.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
    gevsek = cv2.dilate(gevsek.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
    TUM = np.vstack([dens(P, 5) for P in W])
    def pd(x, y): return np.min(np.hypot(TUM[:, 0] - x, TUM[:, 1] - y))
    def aday(maske, ust=250):
        ad = []
        for X in range(80, 2230, 14):
            for Yw in range(190, 1110, 14):
                xi, yi = X / K, Yw / K + Y0
                if kutu[0] - 60 < X < kutu[2] + 40 and kutu[1] - 40 < Yw < kutu[3] + 50: continue
                if maske[int(yi), int(xi)]: continue
                if any(np.hypot(xi - zx * 1.5, yi - zy * 1.5) < zr * 1.5 for zx, zy, zr in YASAK.get(no, [])): continue
                d = pd(X, Yw)
                if 110 <= d <= ust: ad.append((X, Yw, d))
        def kap(p): return np.sum(np.hypot(TUM[:, 0] - p[0], TUM[:, 1] - p[1]) < 300) * (1.0 if p[2] <= 175 else 0.55)
        ad.sort(key=lambda p: -kap(p))
        return [(p[0], p[1]) for p in ad]
    sec = []
    serbest = np.zeros_like(kotu)
    gecisler = [(kotu, 250), (gevsek, 250)] + ([] if no in ('16', '18', '20', '21') else [(gevsek, 300)])
    if no in ('11', '30', '12', '29', '21', '22', '27', '32'): gecisler.append((serbest, 260))
    for maske, ust in gecisler:
        for p in aday(maske, ust):
            if len(sec) >= n: break
            if all(np.hypot(p[0] - q[0], p[1] - q[1]) >= 176 for q in sec): sec.append(p)
    if len(sec) < n: uyari.append(f'yuva {len(sec)}/{n}')
    sec.sort(key=lambda p: (p[0], p[1]))
    madenler = []
    if nm:
        # maden yuvası: yoldan en uzak olanlar
        sira = sorted(range(len(sec)), key=lambda i: -pd(*sec[i]))
        madenler = sorted(sira[:nm])
    return dict(no=no, key=key, paths=W, spots=sec, mines=madenler, castle=(int(round(W[0][-1][0])), int(round(W[0][-1][1]))), kale=G, F=F, kutu=kutu, uyari=uyari, ek=ek)

def ciz(r, out):
    no = r['no']; import os
    f = [x for x in os.listdir('/tmp/h33/img') if x.startswith(no + '_')][0]
    im = cv2.imread('/tmp/h33/img/' + f)
    T = lambda p: (int(p[0] / K), int(p[1] / K + Y0))
    renk = [(0, 0, 255), (255, 120, 0), (0, 220, 255)]
    for j, P in enumerate(r['paths']):
        pts = np.array([T(p) for p in P], np.int32)
        cv2.polylines(im, [pts], False, renk[j % 3], 4)
    k = r['kutu']; cv2.rectangle(im, T((k[0], k[1])), T((k[2], k[3])), (255, 0, 255), 3)
    for i, s in enumerate(r['spots']):
        c = T(s); col = (0, 215, 255) if i not in r['mines'] else (0, 255, 0)
        cv2.ellipse(im, c, (44, 20), 0, 0, 360, col, 3); cv2.putText(im, str(i), (c[0] - 9, c[1] + 7), 0, 0.7, (255, 255, 255), 2)
    cv2.rectangle(im, (0, 0), (1536, 160), (0, 0, 0), 2); cv2.line(im, (0, 160 + int(1296 / K)), (1536, 160 + int(1296 / K)), (255, 255, 255), 1)
    cv2.putText(im, no + ' ' + ' | '.join(r['uyari']), (10, 40), 0, 1.2, (0, 255, 255), 3)
    cv2.imwrite(out, cv2.resize(im, (768, 512)))

if __name__ == '__main__':
    tum = {}
    for no in sorted(D):
        r = isle(no); tum[no] = r
        ciz(r, f'/tmp/h33/ov/k{no}.jpg')
        print(no, r['key'], 'yol', len(r['paths']), 'yuva', len(r['spots']), 'maden', r['mines'], 'kale', int(r['kale']), r['uyari'])
    json.dump({k: {kk: vv for kk, vv in v.items() if kk not in ('F', 'kutu')} for k, v in tum.items()}, open('/tmp/h33/sonuc.json', 'w'), default=float)
