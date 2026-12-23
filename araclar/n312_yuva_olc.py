# N312: yeni resimde yuva merkezlerini sablon eslemesiyle olc (orijinal px, 1536x1024); kullanim: n312_yuva_olc.py <anahtar> <hNNx>
import sys; sys.path.insert(0, 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad')
from n312_ortak import *
key, hk = sys.argv[1], sys.argv[2]; kt, Gx, Gy, Gw, s = geom(key)
sp = [tuple(x) for x in json.load(open(KO + 'notlar/inceleme/n306/%s_yuva_son.json' % hk))]; eski = eski_spots(key)
d = KO + 'notlar/inceleme/n312/%s/' % hk
im = cv2.resize(cv2.imread(d + 'orj_duzeltilmis_merkez.png'), (1536, 1024), interpolation=cv2.INTER_AREA); g = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)
P = lambda p: ((p[0] - Gx) * s, (p[1] + 22 - Gy) * s)
ed = lambda a: cv2.Canny(cv2.GaussianBlur(a, (0, 0), 1.2), 50, 130); Ge = ed(g)
sabit = [p for p in sp if p in eski]   # degismeyen plaka -> sablon
tp = P(sabit[0]); tx, ty = int(tp[0]), int(tp[1]); T = ed(g[ty - 40:ty + 40, tx - 80:tx + 80]); res = []
for i, p in enumerate(sp, 1):
    px, py = P(p); x0, y0 = int(px) - 130, int(py) - 90; sub = Ge[max(0, y0):y0 + 180, max(0, x0):x0 + 260]
    r = cv2.matchTemplate(sub, T, cv2.TM_CCORR_NORMED); _, mv, _, ml = cv2.minMaxLoc(r); cx, cy = ml[0] + 80 + max(0, x0), ml[1] + 40 + max(0, y0)
    res.append((i, round(px), round(py), cx, cy, round(float(np.hypot(cx - px, cy - py)), 1), round(mv, 2)))
for r in res: print(r)
dx = np.median([r[3] - r[1] for r in res]); dy = np.median([r[4] - r[2] for r in res]); print('sabit ofset', dx, dy, 'goreli sacilim max', max(np.hypot(r[3] - r[1] - dx, r[4] - r[2] - dy) for r in res))
vis = im.copy()
for i, px, py, cx, cy, dd, mv in res: cv2.circle(vis, (px, py), 6, (0, 255, 255), -1); cv2.circle(vis, (cx, cy), 6, (255, 0, 255), 2); cv2.putText(vis, str(i), (px + 8, py - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
cv2.imwrite(d + '%s_yuva_olcum.jpg' % hk, vis, [cv2.IMWRITE_JPEG_QUALITY, 88]); json.dump(res, open(d + 'yuva_olcum.json', 'w'))
