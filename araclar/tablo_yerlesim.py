# Tek tablo haritalarda kule yerlerini yeniden kurar (14 Ara isteği):
#  - yolun iki yanına ve dönemeç içlerine; yoldan kopuk yer yok (yol ekseninden 170..270 birim)
#  - taban yola binmez (en az 170 birim), kuleler (%35 büyük) birbirine girmez (elips aralık 240x150)
#  - yuvalar kameranın menüler arasına sığdırdığı bantta; kale kutusunda, suda, lavda, ağaç/kaya üstünde değil
#  - yuva ve maden sayısı eskisiyle aynı (dalga tasarımı buna bağlı)
# Kullanım: python3 araclar/tablo_yerlesim.py [--yaz] [--yalniz harita_stage6_tam,...] [--ciz klasör]
# Resimler /tmp/h33/img/<img>.jpg (1536x1024; assets/<img>.webp küçültülmüş) yoksa üretilir.
import re, os, sys, json, math
import numpy as np, cv2
from PIL import Image

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = os.path.join(KOK, 'kaynak', 'oyun.js')
RE, UE = 2304, 1296
KF = (0.115, 0.915)
KK = (0.3, 0.77)
YAKIN, UZAK = 170, 270  # yol eksenine uzaklık (birim)
ARA_X, ARA_Y = 250, 180  # iki yuva arası en az (elips); kule gövdeleri üst üste binmesin (N10)
MENZIL = 330
DIK = 1.5  # dikey uzaklık katsayısı (taban 230x104 elips)
ZEMIN_KAT = [1.0, 0.5, 0.15, 0.03]  # sıkı / gevşek / taban / serbest zemin  # kapsama hesabı
BANT = 690  # yuvalar bu yükseklikte bir bantta (yol ortada); kamera yolu ve yuvaları menüler arasına sığdırır


# telefon (iPhone 14 Pro Max yatay, 19.5:9): ekran 1080 birim yüksek. Menülerin kapladığı yerler (ekran birimi, x0, y0, x1, y1;
# eksi değer sağ/alt kenardan). Kule tabanı bunların altına düşmez.
EKR_W, EKR_H, MENU_UST, MENU_ALT = 2341, 1080, 110, 150
HUD = [(0, 0, 1190, 150), (-330, 0, 0, 165), (0, -300, 300, 0), (300, -190, 630, 0), (-530, -165, 0, 0), (-380, -250, -180, -160)]


def hud_dikdortgen():
    """HUD listesini ekran birimine çevirir (eksi değer: sağ/alt kenardan; 0 ile biten kenar, öbür kenar eksiyse sağ/alt kenardır)"""
    out = []
    for x0, y0, x1, y1 in HUD:
        X0 = x0 + EKR_W if x0 < 0 else x0
        X1 = EKR_W if (x1 == 0 and x0 < 0) else (x1 + EKR_W if x1 < 0 else x1)
        Y0 = y0 + EKR_H if y0 < 0 else y0
        Y1 = EKR_H if (y1 == 0 and y0 < 0) else (y1 + EKR_H if y1 < 0 else y1)
        out.append((X0, Y0, X1, Y1))
    return out


def kamera(y0, y1):
    """oyundaki setupCamera (tek tablo) ile aynı: zoom ve kameranın orta noktası"""
    zc = max(EKR_W / RE, EKR_H / 1536)
    av = EKR_H - MENU_UST - MENU_ALT
    z = max(zc * 0.8, min(zc, av / max(1, y1 - y0)))
    cy = y0 + (EKR_H / 2 - MENU_UST) / z if (y1 - y0) * z > av + 1 else (y0 + y1) / 2 + (MENU_ALT - MENU_UST) / 2 / z
    dh = EKR_H / z; gy0 = -240; gy1 = UE
    cy = min(max(cy, gy0 + dh / 2), gy1 - dh / 2)
    return z, cy


def ekrana(x, y, z, cy):
    return (x - RE / 2) * z + EKR_W / 2, (y - cy) * z + EKR_H / 2


def tablo_oku(s):
    i = s.index('var TABLO = {'); j = s.index('var TABLO_VIDEO', i)
    T = s[i:j]; out = {}
    for m in re.finditer(r'  (harita_[a-z0-9_]+): \{(.*?)\n  \},', T, re.S):
        k, b = m.group(1), m.group(2)
        bb = lambda t: [(int(x), int(y)) for x, y in re.findall(r'b\((-?\d+), (-?\d+)\)', t)]
        paths = [bb(p) for p in re.findall(r'\[(b\(.*?)\]', re.search(r'paths: \[(.*?)\]\],', b, re.S).group(1) + ']')]
        sp = bb(re.search(r'spots: \[(.*?)\],', b, re.S).group(1))
        mn = re.search(r'mines: \[([^\]]*)\]', b)
        kale = re.search(r'\bkale: (\d+)', b)
        at = re.search(r'ates: \[(.*?)\]\]', b)
        ik = re.search(r'isik: \[(.*?)\]\]', b)
        isik = [tuple(map(float, q)) for q in re.findall(r'\[(-?[\d.]+), (-?[\d.]+), [\d.]+', (at.group(1) + ']]' if at else '') + (ik.group(1) + ']]' if ik else ''))]
        out[k] = dict(img=re.search(r'img: "([^"]+)"', b).group(1), y0=int(re.search(r'y0: (\d+)', b).group(1)),
                      paths=paths, spots=sp, mines=[int(x) for x in mn.group(1).split(',')] if mn and mn.group(1).strip() else [],
                      castle=bb(re.search(r'castle: (b\([^)]*\))', b).group(1))[0], kale=int(kale.group(1)) if kale else 540, isik=isik)
    return out


def catmull(s, adim=6):
    a = []
    for l in range(len(s) - 1):
        d, h, u, f = s[max(0, l - 1)], s[l], s[l + 1], s[min(len(s) - 1, l + 2)]
        g = max(4, math.ceil(math.hypot(u[0] - h[0], u[1] - h[1]) / 10))
        for p in range(g):
            y = p / g; k = y * y; v = k * y
            a.append(tuple(0.5 * (2 * h[c] + (-d[c] + u[c]) * y + (2 * d[c] - 5 * h[c] + 4 * u[c] - f[c]) * k + (-d[c] + 3 * h[c] - 3 * u[c] + f[c]) * v) for c in (0, 1)))
    a.append(tuple(s[-1]))
    A = np.array(a, float)
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(A, axis=0).T))])
    t = np.arange(0, L[-1], adim)
    return np.stack([np.interp(t, L, A[:, 0]), np.interp(t, L, A[:, 1])], 1)


def kale_yeri(P0, G=540, sol=0, sag=RE - 20):
    """oyundaki kale yerleşimi (drawMap ile aynı): F köprü ayağı, D kapı, ayna: yol sağdan geliyorsa"""
    L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(P0, axis=0).T))])
    at = lambda d: P0[min(max(np.searchsorted(L, d), 0), len(P0) - 1)]
    a, b = at(L[-1] - 300), at(L[-1] - 70)
    v = b - a
    ayna = v[0] < -0.5 * math.hypot(*v)
    kf0 = 1 - KF[0] if ayna else KF[0]
    dF = L[-1] - 70
    if ayna:
        while dF > L[-1] - 300 and at(dF)[0] - kf0 * G < sol + 20: dF -= 10
    else:
        while dF > L[-1] - 300 and at(dF)[0] + (1 - kf0) * G > sag: dF -= 10
    F = at(max(0, dF))
    if not ayna and F[0] + (1 - kf0) * G > sag: G = max(440, (sag - F[0]) / (1 - kf0))
    kutu = (F[0] - kf0 * G - 30, F[1] - KF[1] * G - 20, F[0] + (1 - kf0) * G + 30, F[1] + 0.25 * G)
    return dict(F=F, G=G, ayna=ayna, kutu=kutu)


def arazi(im, W, K, Y0):
    """kuleye uygun olmayan yerler (resim pikseli maskesi): su, lav, uçurum, parlak büyü, sık doku (ağaç, kaya)"""
    bl = cv2.GaussianBlur(im, (0, 0), 6)
    hsv = cv2.cvtColor(bl, cv2.COLOR_BGR2HSV).astype(int)
    b, g, r = [bl[..., i].astype(int) for i in range(3)]
    kotu = ((r > 190) & (g < 150) & (b < 110))
    kotu |= ((r > 200) & (b < 120) & (r - b > 120) & (hsv[..., 2] > 200))  # sarı-turuncu parlayan lav
    kotu |= ((b > r + 45) & (b > 120) & (hsv[..., 1] > 90))
    kotu |= (hsv[..., 2] < 28)
    kotu |= ((hsv[..., 1] > 170) & (hsv[..., 2] > 200))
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
    dist = cv2.blur(np.sqrt((((lab - med) * np.array([0.5, 1, 1])) ** 2).sum(-1)), (41, 25))
    dsiz = cv2.blur(doku, (41, 25))
    esik_d = np.percentile(dist[halka > 0], 75) * 1.25
    esik_t = np.percentile(dsiz[halka > 0], 65) * 1.25
    kenar = cv2.Canny(cv2.GaussianBlur(gri.astype(np.uint8), (0, 0), 2.2), 40, 110).astype(np.float32)
    kyog = cv2.blur(kenar, (61, 37))
    esik_k = np.percentile(kyog[halka > 0], 70) * 1.35
    lav = ((r > 170) & (g < 160) & (b < 120) & (r - b > 90))
    kotu |= cv2.dilate(lav.astype(np.uint8), np.ones((61, 61), np.uint8)) > 0
    taban = kotu.copy() | (kyog > esik_k * 1.6)
    siki = taban | (dist > esik_d) | (dsiz > esik_t) | (kyog > esik_k)
    gevsek = taban | (dist > esik_d * 1.5) | (dsiz > esik_t * 1.5)
    D = lambda m: cv2.dilate(m.astype(np.uint8), np.ones((25, 25), np.uint8)) > 0
    return [D(siki), D(gevsek), D(taban), np.zeros_like(siki)]


def yerlestir(key, d, im, yasak=()):
    r = _yerlestir(key, d, im, list(yasak))
    n = len(d['spots'])
    if len(r['spots']) < n:
        r = _yerlestir(key, d, im, list(yasak), gevset=True)
    if len(r['spots']) < n:
        # hâlâ sığmıyorsa bant genişler (kamera biraz daha uzaklaşır)
        global BANT
        B0 = BANT; BANT = B0 + 160
        r = _yerlestir(key, d, im, list(yasak), gevset=True)
        BANT = B0
    if len(r['spots']) < n:
        # son basamak: en gevşek aralık (225x155), yine bant geniş
        B0 = BANT; BANT = B0 + 160
        r = _yerlestir(key, d, im, list(yasak), gevset=2)
        BANT = B0
    if r['kotu']:
        r2 = _yerlestir(key, d, im, list(yasak) + [(x, y, 120) for x, y in r['kotu']], gevset=len(r['spots']) < n or r.get('gevset'))
        if len(r2['spots']) >= len(r['spots']) and len(r2['kotu']) < len(r['kotu']): r = r2
    return r


def _yerlestir(key, d, im, yasak=(), gevset=False):
    global UZAK, ARA_X, ARA_Y
    U0, A0 = (UZAK, ARA_X, ARA_Y), None
    if gevset: UZAK, ARA_X, ARA_Y = (340, 225, 155) if gevset == 2 else (340, 235, 165)
    K = RE / 1536; Y0 = d['y0']
    W = [catmull(P) for P in d['paths']]
    TUM = np.vstack(W)
    gor = TUM[(TUM[:, 0] > 0) & (TUM[:, 0] < RE) & (TUM[:, 1] > -80) & (TUM[:, 1] < UE)]
    ptop, pbot = gor[:, 1].min(), gor[:, 1].max()
    # bant: yolun görünen kısmı + yuvalar BANT içinde; yol banttan uzunsa yol boyunca
    c = (max(ptop, 0) + pbot) / 2 + 30
    ust = max(130, c - BANT / 2)
    alt = min(UE - 90, ust + BANT)
    ust = max(130, min(ust, alt - BANT))
    k = kale_yeri(W[0], d['kale'])
    # kameranın sığdıracağı alan: yolun görünen kısmı (girişte düşman boyu kadar pay) ve yuva bandı (kulenin yarısı dahil)
    y0a = min(max(ptop, -90) - 70, ust - 120); y1a = max(pbot + 30, alt + 60)
    z, cy = kamera(y0a, y1a)
    n = len(d['spots']); nm = len(d['mines'])
    maskeler = arazi(im, d['paths'], K, Y0)
    # aday ızgarası (dünya birimi)
    X, Yw = np.meshgrid(np.arange(90, RE - 90, 12), np.arange(ust, alt + 1, 12))
    X = X.ravel().astype(float); Yw = Yw.ravel().astype(float)
    # yola uzaklık (cKDTree yerine parça parça)
    from scipy.spatial import cKDTree
    tr = cKDTree(TUM)
    dd, ii = tr.query(np.stack([X, Yw], 1))
    # taban elips (yatay geniş): dikeyde yola daha yakın oturabilir; eşik elips uzaklığında
    de, _ = cKDTree(TUM * [1, DIK]).query(np.stack([X, Yw * DIK], 1))
    ok = (de >= YAKIN) & (dd <= UZAK)
    ku = k['kutu']
    ok &= ~((X > ku[0] - 40) & (X < ku[2] + 20) & (Yw > ku[1] - 30) & (Yw < ku[3] + 60))
    for zx, zy, zr in yasak: ok &= np.hypot(X - zx, Yw - zy) > zr
    # resimdeki ateş, fener, büyülü ışık üstüne kule konmaz
    for ix, iy in d.get('isik', []): ok &= np.hypot(X - ix * K, Yw - (iy - Y0) * K) > 140
    # menülerin altına düşen taban yok (telefon kamerası)
    sx, sy = ekrana(X, Yw + 24, z, cy)
    for hx0, hy0, hx1, hy1 in hud_dikdortgen():
        ok &= ~((sx + 115 * z > hx0 - 20) & (sx - 115 * z < hx1 + 20) & (sy + 52 * z > hy0 - 20) & (sy - 52 * z < hy1 + 20))
    ok &= (sy - 52 * z > MENU_UST + 30) & (sy + 52 * z < EKR_H - 20)
    X, Yw, dd = X[ok], Yw[ok], dd[ok]
    xi = np.clip((X / K).astype(int), 0, 1535); yi = np.clip((Yw / K + Y0).astype(int), 0, 1023)
    # yolun hangi yanı: en yakın yol noktasında yönün çapraz çarpımı
    trP = [cKDTree(w) for w in W]
    def yan(x, y):
        dj, j = min(((t.query((x, y))[0], j) for j, t in enumerate(trP)))
        w = W[j]; _, q = trP[j].query((x, y)); q = min(max(q, 1), len(w) - 2)
        v = w[q + 1] - w[q - 1]; return np.sign(v[0] * (y - w[q][1]) - v[1] * (x - w[q][0]))
    # kapsama: yol örnekleri (12 birim aralıklı)
    S = np.vstack([w[::2] for w in W])
    S = S[(S[:, 0] > 0) & (S[:, 0] < RE)]
    kap_say = np.zeros(len(S))
    trS = cKDTree(S)
    sec = []
    zs = np.full(len(X), 3)
    for g in (2, 1, 0): zs[~maskeler[g][yi, xi]] = g
    zk = np.array(ZEMIN_KAT)[zs]
    while len(sec) < n:
        en, eb = None, 0
        for c in range(len(X)):
            x, y = X[c], Yw[c]
            if any(((x - q[0]) / ARA_X) ** 2 + ((y - q[1]) / ARA_Y) ** 2 < 1 for q in sec): continue
            idx = trS.query_ball_point((x, y), MENZIL)
            if not idx: continue
            kaz = np.sum(1.0 / (1.0 + kap_say[idx]) ** 1.6) * zk[c] * (1.0 - 0.35 * min(1, (dd[c] - YAKIN / DIK) / (UZAK - YAKIN / DIK)))
            if kaz > eb: eb, en = kaz, c
        if en is None: break
        x, y = X[en], Yw[en]
        sec.append((x, y, dd[en], zs[en]))
        kap_say[trS.query_ball_point((x, y), MENZIL)] += 1
    UZAK, ARA_X, ARA_Y = U0
    uyari = [] if len(sec) >= n else [f'yuva {len(sec)}/{n}']
    if gevset: uyari.append('gevşek')
    kotu = [(q[0], q[1]) for q in sec if q[3] >= 2]
    gevsek = [i for i, q in enumerate(sorted(sec, key=lambda p: (p[0], p[1]))) if q[3] >= 2]
    if gevsek: uyari.append(f'kötü zemin: {gevsek}')
    sec = sorted(sec, key=lambda p: (p[0], p[1]))
    spots = [(int(round(p[0])), int(round(p[1]))) for p in sec]
    mines = sorted(sorted(range(len(sec)), key=lambda i: -sec[i][2])[:nm]) if nm else []
    yanlar = [yan(x, y) for x, y in spots]
    return dict(spots=spots, mines=mines, kale=k, bant=(ust, alt), alan=(int(y0a), int(y1a)), zoom=z / max(EKR_W / RE, EKR_H / 1536), kotu=kotu, gevset=gevset, ptop=ptop, pbot=pbot, uyari=uyari,
                yan=(sum(1 for v in yanlar if v > 0), sum(1 for v in yanlar if v < 0)), W=W)


def ciz(key, d, r, im, out, eski=True):
    K = RE / 1536; Y0 = d['y0']
    im = im.copy()
    T = lambda p: (int(p[0] / K), int(p[1] / K + Y0))
    for w in r['W']: cv2.polylines(im, [np.array([T(p) for p in w], np.int32)], False, (0, 0, 255), 3)
    if eski:
        for s in d['spots']: cv2.ellipse(im, T(s), (60, 26), 0, 0, 360, (120, 120, 120), 2)
    for i, s in enumerate(r['spots']):
        col = (0, 255, 0) if i in r['mines'] else (0, 215, 255)
        cv2.ellipse(im, T(s), (int(115 / K), int(52 / K)), 0, 0, 360, col, 3)
        cv2.putText(im, str(i), (T(s)[0] - 9, T(s)[1] + 7), 0, 0.7, (255, 255, 255), 2)
    ku = r['kale']['kutu']; cv2.rectangle(im, T((ku[0], ku[1])), T((ku[2], ku[3])), (255, 0, 255), 2)
    for y in r['bant']: cv2.line(im, (0, T((0, y))[1]), (1536, T((0, y))[1]), (255, 255, 0), 1)
    cv2.putText(im, key + ' ' + ' | '.join(r['uyari']) + f" yan {r['yan']} zoom {r['zoom']:.2f}" + (' AYNA' if r['kale']['ayna'] else ''), (10, 40), 0, 1.0, (0, 255, 255), 2)
    cv2.imwrite(out, cv2.resize(im, (768, 512)))


def yaz(s, key, r):
    i = s.index('  ' + key + ': {'); j = s.index('\n  },', i)
    b = s[i:j]
    b2 = re.sub(r'spots: \[.*?\],', 'spots: [' + ', '.join(f'b({x}, {y})' for x, y in r['spots']) + '],', b, count=1, flags=re.S)
    if r['mines']: b2 = re.sub(r'mines: \[[^\]]*\]', 'mines: [' + ', '.join(map(str, r['mines'])) + ']', b2, count=1)
    # kameranın menüler arasına sığdıracağı alan (dünya y0, y1)
    b2 = re.sub(r'\n    alan: \[[^\]]*\],', '', b2)
    b2 = re.sub(r'(\n    spots: \[)', '\n    alan: [%d, %d],\\1' % r['alan'], b2, count=1)
    return s[:i] + b2 + s[j:]


if __name__ == '__main__':
    s = open(JS).read()
    D = tablo_oku(s)
    secim = None; cizk = '/tmp/h33/ov'
    if '--yalniz' in sys.argv: secim = sys.argv[sys.argv.index('--yalniz') + 1].split(',')
    if '--ciz' in sys.argv: cizk = sys.argv[sys.argv.index('--ciz') + 1]
    yasak = json.load(open(os.path.join(KOK, 'araclar', 'tablo_yasak.json'))) if os.path.exists(os.path.join(KOK, 'araclar', 'tablo_yasak.json')) else {}
    os.makedirs(cizk, exist_ok=True); os.makedirs('/tmp/h33/img', exist_ok=True)
    rapor = {}
    for key, d in D.items():
        if secim and key not in secim: continue
        f = f"/tmp/h33/img/{d['img']}.jpg"
        if not os.path.exists(f): Image.open(os.path.join(KOK, 'assets', d['img'] + '.webp')).convert('RGB').resize((1536, 1024), Image.LANCZOS).save(f, quality=92)
        im = cv2.imread(f)
        r = yerlestir(key, d, im, yasak.get(key, []))
        ciz(key, d, r, im, f'{cizk}/{key}.jpg')
        print(f"{key:26s} yuva {len(r['spots'])}/{len(d['spots'])} maden {r['mines']} bant {int(r['bant'][0])}..{int(r['bant'][1])} zoom {r['zoom']:.2f} yan {r['yan']} {'AYNA ' if r['kale']['ayna'] else ''}{r['uyari']}")
        rapor[key] = dict(spots=r['spots'], mines=r['mines'], uyari=r['uyari'])
        if '--yaz' in sys.argv and len(r['spots']) == len(d['spots']): s = yaz(s, key, r)
    if '--yaz' in sys.argv: open(JS, 'w').write(s)
    json.dump(rapor, open(f'{cizk}/rapor.json', 'w'), indent=0)
