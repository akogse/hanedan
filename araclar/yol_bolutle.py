# N250: yol eksenini RESIMDEN yapi/renk bolutlemesiyle olcer (renk kumesi maskesi tahta iskele/toprak yolda tutmadigi icin).
# Yontem: kilavuz spline etrafinda +-KOR px koridor; GrabCut (seed: kilavuz +-ICR px kesin yol, +-ARA px olasi yol, disi kesin zemin, plaka elipsleri kesin zemin);
# en buyuk bilesen (kilavuza <= KOR) -> mesafe donusumu maliyetli dijkstra (kilavuz noktalari ara nokta) -> yumusat, 6 px aralik, girisi kenara uzat.
# Kullanim: python -X utf8 -E araclar/yol_bolutle.py <resim.png> <recete_p.json> <kilavuz_recete.json> <cikti.json> [--png k.png] [--kor 110] [--icr 6] [--ara 22]
# Cikti: kollar_px (kol adi korunur) + bilgi (kilavuza sapma medyan/p90/azami, maske kapsama, kenar px). Kilavuz recete: kollar_px {ad: [[x,y]..]} (1536 px).
import sys, json, numpy as np, cv2
from PIL import Image
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.ndimage import gaussian_filter1d
def maske(im, P, plakalar, kor, icr, ara):
    H, W = im.shape[:2]; kil = np.zeros((H, W), np.uint8)
    for a, b in zip(P[:-1], P[1:]): cv2.line(kil, tuple(int(v) for v in a), tuple(int(v) for v in b), 1, 1)
    d = cv2.distanceTransform(1 - kil, cv2.DIST_L2, 5)
    gc = np.full((H, W), cv2.GC_BGD, np.uint8); gc[d <= kor] = cv2.GC_PR_BGD; gc[d <= ara] = cv2.GC_PR_FGD; gc[d <= icr] = cv2.GC_FGD
    for x, y, w, h, _ in plakalar: cv2.ellipse(gc, (int(x), int(y)), (int(w * 0.62), int(h * 0.75)), 0, 0, 360, cv2.GC_BGD, -1)
    bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
    cv2.grabCut(cv2.cvtColor(im, cv2.COLOR_RGB2BGR), gc, None, bg, fg, 6, cv2.GC_INIT_WITH_MASK)
    m = ((gc == cv2.GC_FGD) | (gc == cv2.GC_PR_FGD)).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15)))
    n, lb, st, _ = cv2.connectedComponentsWithStats(m, 8); keep = np.zeros_like(m)
    for k in range(1, n):
        if st[k, cv2.CC_STAT_AREA] > 800 and (d[lb == k] <= kor).any(): keep[lb == k] = 1
    return keep, d
def eksen(m, P, ankraj):
    H, W = m.shape; dt = cv2.distanceTransform(m, cv2.DIST_L2, 5); h, w = H // 2, W // 2
    ms = m[::2, ::2][:h, :w]; ds = dt[::2, ::2][:h, :w] / 2.0
    cell = np.where(ms > 0, 1.0 + 12.0 * np.exp(-0.5 * ds), 40.0); ys, xs = np.mgrid[0:h, 0:w]; ys = ys.ravel(); xs = xs.ravel(); idx = np.arange(h * w).reshape(h, w)
    rows = []; cols = []; cost = []
    for dy, dx in [(0, 1), (1, 0), (1, 1), (1, -1)]:
        y2 = ys + dy; x2 = xs + dx; ok = (y2 < h) & (x2 >= 0) & (x2 < w); a_ = np.nonzero(ok)[0]; b_ = idx[y2[a_], x2[a_]]
        c = np.hypot(dy, dx) * 0.5 * (cell[ys[a_], xs[a_]] + cell[y2[a_], x2[a_]]); rows += [a_, b_]; cols += [b_, a_]; cost += [c, c]
    G = coo_matrix((np.concatenate(cost), (np.concatenate(rows), np.concatenate(cols))), shape=(h * w, h * w)).tocsr()
    pts = np.stack([xs, ys], 1) * 2.0; mk = np.nonzero(ms.ravel() > 0)[0]; pm = pts[mk]
    sn = lambda q: int(mk[np.argmin(np.hypot(pm[:, 0] - q[0], pm[:, 1] - q[1]))])
    # kilavuz noktalari ara nokta (2 noktada bir), giris/son uclar da en yakin yol pikseline oturur
    dugum = [sn(q) for q in P[::2]] + [sn(P[-1])]; dugum = [dugum[0]] + [d for a, d in zip(dugum[:-1], dugum[1:]) if d != a]
    yol = []
    for u, v in zip(dugum[:-1], dugum[1:]):
        dd, pr = dijkstra(G, indices=u, return_predecessors=True)
        if not np.isfinite(dd[v]): continue
        par = []; k = v
        while k != u and k >= 0: par.append(pts[k]); k = pr[k]
        par.append(pts[u]); yol += par[::-1][(1 if yol else 0):]
    return np.array(yol)
def main():
    a = sys.argv[1:]; g = lambda k, v: float(a[a.index(k) + 1]) if k in a else v
    im = np.asarray(Image.open(a[0]).convert('RGB').resize((1536, 1024), Image.LANCZOS)); rp = json.load(open(a[1])); rk = json.load(open(a[2]))
    out = dict(rp); out['kollar_px'] = {}; bilgi = {}; png = a[a.index('--png') + 1] if '--png' in a else None
    ov = cv2.cvtColor(im, cv2.COLOR_RGB2BGR).copy()
    for ad, P in rk['kollar_px'].items():
        P = np.array(P, float); m, d = maske(im, P, rp['plakalar_px'], int(g('--kor', 110)), int(g('--icr', 6)), int(g('--ara', 22)))
        y = eksen(m, P, rp['ankraj_px'])
        if len(y) < 10: bilgi[ad] = dict(hata='eksen bulunamadi'); continue
        y = np.stack([gaussian_filter1d(y[:, 0], 6, mode='nearest'), gaussian_filter1d(y[:, 1], 6, mode='nearest')], 1)
        L = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(y, axis=0).T))]); t = np.arange(0, L[-1], 6.0); y = np.stack([np.interp(t, L, y[:, 0]), np.interp(t, L, y[:, 1])], 1)
        # kilavuzun ucuna kadar uzat/ayarla: giris ucu kilavuz girisinden uzaksa kilavuz girisini ekle
        if np.hypot(*(y[0] - P[0])) > 6: y = np.vstack([P[0] + (y[0] - P[0]) * np.linspace(0, 1, max(2, int(np.hypot(*(y[0] - P[0])) // 6)))[:-1, None], y])
        # giris kenara <= 14 px yakinsa son yon dogrultusunda kenara kadar uzat
        if min(y[0][0], 1535 - y[0][0], y[0][1], 1023 - y[0][1]) <= 14:
            dv = y[0] - y[min(len(y) - 1, 5)]; dv = dv / (np.hypot(*dv) + 1e-9); q = y[0].copy(); ek = []
            while 0 < q[0] < 1535 and 0 < q[1] < 1023 and len(ek) < 4: q = q + dv * 6.0; ek.append(q.copy())
            if ek: y = np.vstack([np.clip(np.array(ek[::-1]), [0, 0], [1535, 1023]), y])
        an = np.array(rp['ankraj_px'], float)
        if np.hypot(*(y[-1] - an)) > 8: nn = int(np.hypot(*(y[-1] - an)) // 6); y = np.vstack([y, [y[-1] + (an - y[-1]) * i / (nn + 1) for i in range(1, nn + 1)] + [an]])
        dd = np.array([np.min(np.hypot(P[:, 0] - q[0], P[:, 1] - q[1])) for q in y]); out['kollar_px'][ad] = y.round(1).tolist()
        bilgi[ad] = dict(sapma_medyan=round(float(np.median(dd)), 1), sapma_p90=round(float(np.percentile(dd, 90)), 1), sapma_azami=round(float(dd.max()), 1), maske_px=int(m.sum()), baslangic=[round(float(v), 1) for v in y[0]], kenar_px=round(float(min(y[0][0], 1535 - y[0][0], y[0][1], 1023 - y[0][1])), 1))
        ov[m > 0] = (0.65 * ov[m > 0] + 0.35 * np.array([255, 0, 0])).astype(np.uint8); cv2.polylines(ov, [y.astype(np.int32)], False, (0, 255, 255), 3); cv2.polylines(ov, [P.astype(np.int32)], False, (255, 0, 255), 1)
    out['yol_kaynak'] = 'yol_bolutle.py (GrabCut + dijkstra)'; out['yol_bilgi'] = bilgi; json.dump(out, open(a[3], 'w')); print(json.dumps(bilgi))
    if png: cv2.imwrite(png, ov)
main()
