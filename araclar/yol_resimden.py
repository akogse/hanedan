# N225: yol eksenini RESIMDEN cikarir (1536x1024 px): yol rengi (kilavuz ornekleri icinde en yogun Lab kumesi) -> maske -> mesafe doniusumu ->
# giris ucundan (kilavuz yolunun ankrajdan uzak ucu, kenara itilir) ankraja en dusuk maliyetli (orta cizgi) yol (scipy dijkstra, 2x kucuk grid).
# Cikti: reçeteye 'ust' kolu (1536 px) yazar, kilavuza sapma (px) ve (ex-yan-kenar) olcusu. Kullanim: yol_resimden.py resim recete.json cikti_recete.json [--png k.png] [--tol 16]
import sys, json, numpy as np, cv2
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra

LSL = 30.0
SERBEST = False
ARA = []
KORIDOR = 281   # N236: kilavuz cizgisi etrafinda izin verilen maske genisligi (px); renk maskesi zemini de yakaladiginda (mor/kar) dar tutulur
def yol_cikar(im, kol, ankraj, tol=16.0, png=None, ref_px=None):
    lab = cv2.cvtColor(im, cv2.COLOR_RGB2LAB).astype(np.float32); H, W = lab.shape[:2]
    P = np.array(kol, float); S = []
    for x, y in P[::3]:
        xi, yi = int(round(x)), int(round(y))
        if 3 <= xi < W - 3 and 3 <= yi < H - 3: S.append(lab[yi - 2:yi + 3, xi - 2:xi + 3].reshape(-1, 3).mean(0))
    S = np.array(S); d = np.linalg.norm(S[:, None] - S[None], axis=2); sayi = (d < 12).sum(1); i = int(np.argmax(sayi)); ref = S[d[i] < 12].mean(0)
    refs = [ref] if not ref_px else [np.mean([lab[q[1] + j, q[0] + i] for i in range(-2, 3) for j in range(-2, 3)], 0) for q in ref_px]
    dist = np.min([np.linalg.norm(lab[:, :, 1:] - r[1:], axis=2) + np.maximum(0, np.abs(lab[:, :, 0] - r[0]) - LSL) for r in refs], 0)   # renk tonu (a,b) + genis parlaklik payi (yol golgeli/isikli); birden cok ornek nokta birlesir
    ref = refs[0]
    m = (dist < tol).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (9, 9)))
    # kilavuza <= 90 px yakin olmayan bilesenleri at
    yakin = np.zeros((H, W), np.uint8)
    for a, b in zip(P[:-1], P[1:]): cv2.line(yakin, tuple(int(v) for v in a), tuple(int(v) for v in b), 1, 1)
    yakin = cv2.dilate(yakin, np.ones((KORIDOR, KORIDOR), np.uint8)); m = m if SERBEST else m * yakin
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 600: keep[lb == k] = 1
    m = keep; dt = cv2.distanceTransform(m, cv2.DIST_L2, 5)
    # 2x kucuk grid
    h, w = H // 2, W // 2; ms = m[::2, ::2][:h, :w]; ds = dt[::2, ::2][:h, :w] / 2.0
    # tum grid: yol maskesi ucuz (orta cizgi cok ucuz), maske disi pahali ama gecilebilir (kopru/kaplama bosluklari kopmasin)
    cell = np.where(ms > 0, 1.0 + 12.0 * np.exp(-0.5 * ds), 40.0).astype(np.float64); ys, xs = np.mgrid[0:h, 0:w]; ys = ys.ravel(); xs = xs.ravel()
    idx = np.arange(h * w).reshape(h, w)
    rows = []; cols = []; cost = []
    for dy, dx in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        y2 = ys + dy; x2 = xs + dx; ok = (y2 < h) & (x2 >= 0) & (x2 < w); a_ = np.nonzero(ok)[0]; b_ = idx[y2[a_], x2[a_]]
        c = np.hypot(dy, dx) * 0.5 * (cell[ys[a_], xs[a_]] + cell[ys[b_ // w * 0 + y2[a_]] if False else y2[a_], x2[a_]])
        rows += [a_, b_]; cols += [b_, a_]; cost += [c, c]
    G = coo_matrix((np.concatenate(cost), (np.concatenate(rows), np.concatenate(cols))), shape=(h * w, h * w)).tocsr()
    mk = np.nonzero(ms.ravel() > 0)[0]
    an = np.array(ankraj, float)
    a0, a1 = P[0], P[-1]
    giris = a0 if np.hypot(*(a0 - an)) > np.hypot(*(a1 - an)) else a1
    pts = np.stack([xs, ys], 1) * 2.0; pts_m = pts[mk]
    def en_yakin(q, kenar_oncelik=False):
        dd = np.hypot(pts[:, 0] - q[0], pts[:, 1] - q[1]); return int(np.argmin(dd))
    # giris: kenara en yakin yol pikseli (kilavuz giris ucu dogrultusunda): kilavuz giris ucu cevresindeki 120 px icinde kenara en yakin maske pikseli
    dg = np.hypot(pts_m[:, 0] - giris[0], pts_m[:, 1] - giris[1]); aday = np.nonzero(dg < 260)[0]
    kd = np.minimum.reduce([pts_m[aday, 0], W - 1 - pts_m[aday, 0], pts_m[aday, 1], H - 1 - pts_m[aday, 1]]); s = int(mk[aday[np.argmin(kd)]])
    e = int(mk[np.argmin(np.hypot(pts_m[:, 0] - an[0], pts_m[:, 1] - an[1]))])
    # N236: ara noktalar (--ara x,y;x,y): yol maskesi iki parcayi baglarsa kisa yol kestirmesi olmasin diye sirayla bu noktalardan gecilir (en yakin maske pikseline oturur)
    dugum = [s] + [int(mk[np.argmin(np.hypot(pts_m[:, 0] - q[0], pts_m[:, 1] - q[1]))]) for q in ARA] + [e]; yol = []
    for u, v in zip(dugum[:-1], dugum[1:]):
        dd, pr = dijkstra(G, indices=u, return_predecessors=True)
        if not np.isfinite(dd[v]): return None
        par = []; k = v
        while k != u and k >= 0: par.append(pts[k]); k = pr[k]
        par.append(pts[u]); yol += par[::-1][(1 if yol else 0):]
    yol = np.array(yol)
    # yumusat + 6 px aralik
    from scipy.ndimage import gaussian_filter1d
    yol = np.stack([gaussian_filter1d(yol[:, 0], 6, mode='nearest'), gaussian_filter1d(yol[:, 1], 6, mode='nearest')], 1)
    seg = np.hypot(*np.diff(yol, axis=0).T); L = np.concatenate([[0], np.cumsum(seg)]); t = np.arange(0, L[-1], 6.0)
    yol = np.stack([np.interp(t, L, yol[:, 0]), np.interp(t, L, yol[:, 1])], 1)
    # son nokta ankraja > 8 px uzaksa (kaplama/kapi: yol rengi biter) dogru parca ile ankraja uzat (bilgi'ye yazilir)
    ek_son = float(np.hypot(*(yol[-1] - an)))
    if ek_son > 8: nn = int(ek_son // 6); yol = np.vstack([yol, [yol[-1] + (an - yol[-1]) * t / (nn + 1) for t in range(1, nn + 1)] + [an]])
    # giris ucu kenara ulasmiyorsa (golge/maske kaybi): son yon dogrultusunda kenara kadar duz uzat (<= 140 px; bilgi'ye yazilir)
    uz = 0.0; dv = yol[0] - yol[min(len(yol) - 1, 8)]; dv = dv / (np.hypot(*dv) + 1e-9); ek = []; q = yol[0].copy()
    while 0 < q[0] < W - 1 and 0 < q[1] < H - 1 and uz < 140: q = q + dv * 6.0; uz += 6.0; ek.append(q.copy())
    if ek and not (0 < q[0] < W - 1 and 0 < q[1] < H - 1): yol = np.vstack([np.array(ek[::-1]), yol]); yol = np.clip(yol, [0, 0], [W - 1, H - 1])
    else: uz = 0.0
    # kilavuza sapma
    def sap(A, B):
        return np.array([np.min(np.hypot(B[:, 0] - a[0], B[:, 1] - a[1])) for a in A])
    from_g = sap(yol, np.array([[*q] for q in P])); 
    bilgi = dict(kenara_uzatma_px=round(uz), ankraja_uzatma_px=round(ek_son) if ek_son > 8 else 0, ref_lab=[round(float(v), 1) for v in ref], maske_oran=round(float(m.mean()), 3), uzunluk_px=round(float(L[-1])), baslangic=[round(float(v), 1) for v in yol[0]],
                 kenar_px=round(float(min(yol[0][0], W - 1 - yol[0][0], yol[0][1], H - 1 - yol[0][1])), 1), kilavuza_sapma_medyan_px=round(float(np.median(from_g)), 1), kilavuza_sapma_p90_px=round(float(np.percentile(from_g, 90)), 1), kilavuza_sapma_azami_px=round(float(from_g.max()), 1))
    if png:
        o = cv2.cvtColor(im, cv2.COLOR_RGB2BGR).copy(); o[m > 0] = (0.6 * o[m > 0] + 0.4 * np.array([255, 0, 0])).astype(np.uint8)
        cv2.polylines(o, [yol.astype(np.int32)], False, (0, 255, 255), 3); cv2.polylines(o, [P.astype(np.int32)], False, (255, 0, 255), 2); cv2.imwrite(png, o)
    return yol, bilgi

if __name__ == '__main__':
    a = sys.argv[1:]; im = np.asarray(Image.open(a[0]).convert('RGB').resize((1536, 1024), Image.LANCZOS)); rc = json.load(open(a[1], encoding='utf-8'))
    tol = float(a[a.index('--tol') + 1]) if '--tol' in a else 16.0; LSL = float(a[a.index('--lsl') + 1]) if '--lsl' in a else 30.0; SERBEST = '--serbest' in a; KORIDOR = int(a[a.index('--koridor') + 1]) if '--koridor' in a else 281; ARA = [[int(v) for v in q.split(',')] for q in a[a.index('--ara') + 1].split(';')] if '--ara' in a else []; png = a[a.index('--png') + 1] if '--png' in a else None
    rp = [[int(v) for v in q.split(',')] for q in a[a.index('--ref') + 1].split(';')] if '--ref' in a else None
    r = yol_cikar(im, rc['kollar_px']['ust'], rc['ankraj_px'], tol, png, rp)
    if r is None: print('YOL BULUNAMADI'); sys.exit(1)
    yol, bilgi = r; print(json.dumps(bilgi, ensure_ascii=False))
    rc['kollar_px'] = {'ust': yol.tolist()}; rc['yol_kaynak'] = 'yol_resimden.py'; rc['yol_bilgi'] = bilgi; json.dump(rc, open(a[2], 'w', encoding='utf-8'))
