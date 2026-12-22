import cv2, numpy as np, sys, json
# plaka: ~123x57 px ellipse (1536 olcek). Elips sablonu ile (kenar halkasi) eslestir.
def bul(path, n=12, dark=False):
    im = cv2.imread(path); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(np.float32)
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    # halka sablonu: acik halka (rim) + ic
    best = []
    sc = np.zeros(g.shape, np.float32)
    for w, h in [(112, 52), (124, 58), (136, 64)]:
        t = np.zeros((h + 16, w + 16), np.float32); c = (w // 2 + 8, h // 2 + 8)
        cv2.ellipse(t, c, (w // 2, h // 2), 0, 0, 360, 1, -1)
        cv2.ellipse(t, c, (w // 2 - 12, h // 2 - 8), 0, 0, 360, 0, -1)  # ic oyuk
        ring = t.copy(); ring = ring / ring.sum()
        o = np.zeros_like(t); cv2.ellipse(o, c, (w // 2 + 8, h // 2 + 6), 0, 0, 360, 1, -1); cv2.ellipse(o, c, (w // 2 + 1, h // 2 + 1), 0, 0, 360, 0, -1)
        out = o / max(o.sum(), 1)
        s = cv2.filter2D(g, -1, ring) - cv2.filter2D(g, -1, out)
        sat = cv2.filter2D(hsv[:, :, 1].astype(np.float32), -1, ring)
        s = s - 0.15 * sat
        sc = np.maximum(sc, s)
    if dark: pass
    res = []; s2 = sc.copy()
    for _ in range(n + 6):
        _, mv, _, ml = cv2.minMaxLoc(s2)
        res.append((ml[0], ml[1], float(mv)))
        cv2.circle(s2, ml, 55, -999, -1)
    return res
if __name__ == '__main__':
    p = sys.argv[1]; r = bul(p)
    im = cv2.imread(p)
    for i, (x, y, v) in enumerate(r):
        cv2.circle(im, (x, y), 6, (0, 0, 255) if i < 12 else (0, 255, 255), 3); cv2.putText(im, '%d:%.0f' % (i + 1, v), (x + 8, y), 0, 0.6, (0, 255, 0), 2)
    cv2.imwrite(sys.argv[2], im); print([(x, y, round(v)) for x, y, v in r])
