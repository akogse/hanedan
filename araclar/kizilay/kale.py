"""kale: ham -> alfa -> referans kaleye siluet IoU ile hizala (olcek+oteleme) -> 1200x1200 webp. python -E -P kale.py KOK HAM ALFA CIKTI"""
import sys, os, json, numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anahtar import anahtarla
from scipy.optimize import minimize
KOK, HAM, ALFA, CIKTI = sys.argv[1:5]
raw = anahtarla(np.array(Image.open(os.path.join(HAM, 'kale_kizilay.png')).convert('RGB')))
Image.fromarray(raw).save(os.path.join(ALFA, 'kale_kizilay.png'))
ref = np.array(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))
N = 1200
refm = (ref[..., 3] > 40).astype(np.float32)
D = 4
rm_small = cv2.resize(refm, (N // D, N // D), interpolation=cv2.INTER_AREA)
rawm = (raw[..., 3] > 40).astype(np.float32)
def warp(m, s, tx, ty, size, d=1):
    M = np.array([[s, 0, tx], [0, s, ty]], np.float32)
    return cv2.warpAffine(m, M, (size, size), flags=cv2.INTER_LINEAR)
def iou(p):
    s, tx, ty = p
    w = warp(rawm, s / D, tx / D, ty / D, N // D)
    a = w > 0.5; b = rm_small > 0.5
    return -(a & b).sum() / max(1, (a | b).sum())
best = None
for s0 in np.linspace(0.85, 1.15, 7):
    for tx0 in (-60, 0, 60):
        for ty0 in (-60, 0, 60):
            r = minimize(iou, [s0, tx0, ty0], method='Nelder-Mead', options=dict(xatol=0.05, fatol=1e-5, maxiter=200, initial_simplex=None))
            if best is None or r.fun < best.fun: best = r
s, tx, ty = best.x
print('s,tx,ty', s, tx, ty, 'IoU', -best.fun)
M = np.array([[s, 0, tx], [0, s, ty]], np.float32)
out = cv2.warpAffine(raw, M, (N, N), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
# premultiplied degil: renk bulasmasin diye alfa 0 olan rengi komsudan degil 0 birak (kenar zaten temiz)
Image.fromarray(out).save(os.path.join(CIKTI, 'kale_kizilay.webp'), quality=88, method=6)
sil = out[..., 3] > 40
full = (sil & (refm > 0)).sum() / (sil | (refm > 0)).sum()
# tasma
ys, xs = np.nonzero(raw[..., 3] > 40)
pts = np.array([[xs.min(), ys.min(), 1], [xs.max(), ys.max(), 1]]) @ M.T
print('tam IoU', full, 'ham sinirlar sonrasi', pts.tolist())
# kapi/kopru anahtar noktalari: kopru ayagi = sol-alt kose en yakin alfa pikseli
def koseler(m):
    ys, xs = np.nonzero(m)
    i = np.argmin(xs + (N - ys)); return [int(xs[i]), int(ys[i])]
print('kopru ayagi ref', koseler(refm > 0), 'yeni', koseler(sil), 'oran ref', [round(v / N, 3) for v in koseler(refm > 0)])
# kapi: parlak turuncu pencere/kapi isigi degil; elle dogrulama icin kontur bindirme
ov = np.array(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))
bg = Image.new('RGBA', (N, N), (40, 40, 40, 255)); bg.alpha_composite(Image.fromarray(out))
cnt, _ = cv2.findContours((refm * 255).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
b = np.array(bg.convert('RGB')); cv2.drawContours(b, cnt, -1, (0, 255, 255), 2)
for (fx, fy, c) in [(0.115, 0.915, (255, 255, 0)), (0.3, 0.77, (0, 255, 0))]:
    cv2.circle(b, (int(fx * N), int(fy * N)), 10, c, 3)
Image.fromarray(b).resize((900, 900)).save(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kale_bindir.jpg'), quality=85)
json.dump(dict(s=float(s), tx=float(tx), ty=float(ty), iou=float(-best.fun), iou_tam=float(full)), open(os.path.join(CIKTI, '_olcum_kale.json'), 'w'))
