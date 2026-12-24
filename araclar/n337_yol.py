# N337: ChatGPT'den gelen duzeltilmis resimde BOYALI YOL orta cizgisi. python -X utf8 -E araclar/n337_yol.py <h> <stage_key> <resim.png> <waypoint.json>
# waypoint.json: {"kolar": [[[x,y],...px...], ...]}. Gozle secilmis yol noktalari her ~10 px'te yerel "yol parlakligi" ridge'ine (dik +-R px) oturtulur, yumusatilir.
# cikti notlar/inceleme/n337/yol_<h>.json (px + dunya, F, sapma: oyun yolunun en yakin noktasina) + yol_<h>.jpg
import sys, os, json, numpy as np, cv2
from PIL import Image
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10'); h, key, img, wpf = sys.argv[1:5]
sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import e_paketi_uret as E, duzeltme2_genel as D
tb = E.tablo()['harita_' + key]; k, Gx, Gy, Gw, s = D.geom(tb, 1536); os.chdir(cw)
Gx, Gy, s = -319.5, -453.0, 1 / 1.916  # N337 (kol D SIFT, 4 gelen resim): icerik olcegi 0,7832, kayma (165,9;111,0); 1 px = 1,916 birim; tuval 3924x2616 ex 213 ey 142 (D.geom 3:2 modeli bu resimlere UYMAZ)
Y = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h))); WP = json.load(open(wpf))
I = np.array(Image.open(img).convert('RGB')); H, W = I.shape[:2]; L = cv2.cvtColor(I, cv2.COLOR_RGB2LAB)[..., 0].astype(np.float32)
rd = cv2.GaussianBlur(L, (0, 0), 2.5) - cv2.GaussianBlur(L, (0, 0), 22)
P = lambda x, y: ((x - Gx) * s, (y - Gy) * s); Wd = lambda px, py: (px / s + Gx, py / s + Gy); R = WP.get('R', 14)
vis = cv2.cvtColor(I, cv2.COLOR_RGB2BGR); out = dict(harita=key, h=h, resim=os.path.basename(img), boyut=[W, H], model=dict(Gx=Gx, Gy=Gy, s=s), kolar=[], F_dunya=Y['castle'], F_px=[round(v, 1) for v in P(*Y['castle'])], not_='yol noktalari gozle secildi + ridge oturtma')
oyun = np.array([P(a, b) for p in Y['paths'] for a, b in p], np.float32)
def dens(w, st=10):
    o = []
    for (x0, y0), (x1, y1) in zip(w[:-1], w[1:]):
        n = max(1, int(np.hypot(x1 - x0, y1 - y0) / st)); o += [(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n) for i in range(n)]
    return o + [tuple(w[-1])]
for ki, w in enumerate(WP['kolar']):
    d = np.array(dens([tuple(q) for q in w]), np.float32); n = len(d); sn = np.zeros_like(d)
    for i in range(n):
        a = d[max(0, i - 2)]; b = d[min(n - 1, i + 2)]; t = b - a; t /= (np.linalg.norm(t) + 1e-6); nrm = np.array([-t[1], t[0]]); best = None
        for o in range(-R, R + 1):
            x, y = d[i] + nrm * o; xi, yi = int(round(x)), int(round(y))
            if 0 <= xi < W and 0 <= yi < H:
                v = rd[yi, xi] - 0.15 * abs(o)
                if best is None or v > best[0]: best = (v, o)
        sn[i] = d[i] + nrm * (best[1] if best else 0)
    k7 = np.ones(9) / 9; sm = np.stack([np.convolve(np.pad(sn[:, c], 4, mode='edge'), k7, 'valid') for c in (0, 1)], 1); sm[0] = d[0]; sm[-1] = d[-1]
    pts = sm[::2].tolist() + [sm[-1].tolist()]; ap = np.array(pts, np.float32)
    sap = [float(np.min(np.hypot(oyun[:, 0] - x, oyun[:, 1] - y))) for x, y in pts]
    out['kolar'].append(dict(kol=ki, px=[[round(x, 1), round(y, 1)] for x, y in pts], dunya=[[round(a, 1), round(b, 1)] for a, b in (Wd(x, y) for x, y in pts)], giris_dunya=[round(v, 1) for v in Wd(*pts[0])], son_dunya=[round(v, 1) for v in Wd(*pts[-1])], oyun_yolu_sapma_px_ort=round(float(np.mean(sap)), 1), oyun_yolu_sapma_px_maks=round(float(np.max(sap)), 1)))
    cv2.polylines(vis, [ap.astype(np.int32).reshape(-1, 1, 2)], False, (0, 0, 255), 2, cv2.LINE_AA)
for p in Y['paths']:
    cv2.polylines(vis, [np.array([P(a, b) for a, b in p], np.int32).reshape(-1, 1, 2)], False, (0, 255, 0), 1, cv2.LINE_AA)
fx, fy = out['F_px']; cv2.circle(vis, (int(fx), int(fy)), 8, (255, 0, 0), 2)
od = os.path.join(KO, 'notlar/inceleme/n337'); os.makedirs(od, exist_ok=True)
json.dump(out, open(os.path.join(od, 'yol_%s.json' % h), 'w'), indent=1); cv2.imwrite(os.path.join(od, 'yol_%s.jpg' % h), vis)
print(h, 'F_px', out['F_px'], [(c['kol'], c['oyun_yolu_sapma_px_ort'], c['oyun_yolu_sapma_px_maks']) for c in out['kolar']])
