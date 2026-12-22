# N225: boyali haritada (tas halkali yuvarlak plaka) plaka merkezlerini RESIMDEN cikarir (1536x1024 resim pikseli).
# Yontem: elips-halka sablonu (acik tas halka + orta ton ic disk + koyu dis golge) ile tum resimde sablon eslesmesi (cok olcekli, ~100x55 px elips),
# tepe secimi (en yuksek skor, birbirinden >= 60 px), kilavuz yuvalariyla macar eslesmesi. Cikti JSON: notlar/inceleme/paket11/<harita>/plaka_resimden.json
# Kullanim: python -X utf8 -E araclar/plaka_resimden.py <resim.png> <recete.json|duzen.json> <cikti.json> [--n 12] [--png kontrol.png]
import sys, json, numpy as np, cv2
from PIL import Image

def sablon(w, h, halka=0.22):
    """elips-halka sablonu: ic disk = 0 ort, halka = +1 (acik), disi = -1 (koyu)"""
    W, H = int(w * 1.5) | 1, int(h * 1.7) | 1
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); cx, cy = W // 2, H // 2
    r = np.sqrt(((xx - cx) / (w / 2)) ** 2 + ((yy - cy) / (h / 2)) ** 2)
    t = np.zeros((H, W), np.float32)
    t[(r > 1 - halka) & (r <= 1.0)] = 1.0
    t[(r > 1.0) & (r <= 1.18)] = -1.0
    t[r <= 1 - halka] = 0.0
    m = (r <= 1.18).astype(np.float32)
    return t, m

def tara(img_rgb, ws=tuple(range(84, 145, 6)), hs_oran=0.55):
    a = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    # yerel kontrast: gri - buyuk bulaniklik
    a = a - cv2.GaussianBlur(a, (0, 0), 25)
    best = None
    for w in ws:
        h = w * hs_oran; t, m = sablon(w, h)
        # sifir ortalamali sablon
        k = t - (t * m).sum() / m.sum() * m; k = k / (np.abs(k).sum() + 1e-6)
        s = cv2.filter2D(a, -1, k[::-1, ::-1])
        if best is None: best = [(s, w)]
        else: best.append((s, w))
    S = np.max([b[0] for b in best], 0); Wi = np.argmax([b[0] for b in best], 0)
    return S, [b[1] for b in best], Wi

def tepeler(S, n, mesafe=60):
    S = S.copy(); out = []
    for _ in range(n + 8):
        y, x = np.unravel_index(np.argmax(S), S.shape); v = S[y, x]
        out.append((float(x), float(y), float(v)))
        cv2.circle(S, (int(x), int(y)), mesafe, -1e9, -1)
    return out

def main():
    from scipy.optimize import linear_sum_assignment
    a = sys.argv[1:]; pos = [x for x in a if not x.startswith('--')]
    n = int(a[a.index('--n') + 1]) if '--n' in a else 12
    png = a[a.index('--png') + 1] if '--png' in a else None
    im = np.asarray(Image.open(pos[0]).convert('RGB').resize((1536, 1024), Image.LANCZOS))
    S, ws, Wi = tara(im); T = tepeler(S, n)
    # olcek tutarliligi: tek boyut; kucuk (ic disk) kilitlenenleri medyan boyutun >= %90'i ile +-25 px yeniden ara
    wm = float(np.median([ws[Wi[int(y), int(x)]] for x, y, _ in T[:n]])); wmin = 0.9 * wm
    aS = cv2.cvtColor(im, cv2.COLOR_RGB2GRAY).astype(np.float32); aS = aS - cv2.GaussianBlur(aS, (0, 0), 25)
    for i, (x, y, v) in enumerate(T[:n]):
        if ws[Wi[int(y), int(x)]] >= wmin: continue
        eb = None
        for w in [w for w in ws if w >= wmin]:
            t, m = sablon(w, w * 0.55); k = t - (t * m).sum() / m.sum() * m; k = k / (np.abs(k).sum() + 1e-6)
            sc = cv2.filter2D(aS, -1, k[::-1, ::-1])
            y0, x0 = int(y), int(x); sub = sc[max(0, y0 - 25):y0 + 26, max(0, x0 - 25):x0 + 26]
            yy, xx = np.unravel_index(np.argmax(sub), sub.shape); val = float(sub[yy, xx])
            if eb is None or val > eb[0]: eb = (val, xx + max(0, x0 - 25), yy + max(0, y0 - 25), w)
        T[i] = (float(eb[1]), float(eb[2]), eb[0]); Wi[int(eb[2]), int(eb[1])] = ws.index(eb[3])
    sec = T[:n]; sonraki = T[n][2]; sinir = min(v for _, _, v in sec)
    rc = json.load(open(pos[1], encoding='utf-8')); g = np.array([p[:2] for p in rc['plakalar_px']], float)
    P = np.array([[x, y] for x, y, _ in sec]); C = np.hypot(g[:, None, 0] - P[None, :, 0], g[:, None, 1] - P[None, :, 1])
    r, c = linear_sum_assignment(C)
    out = dict(n=n, en_zayif_secilen=round(sinir, 2), ilk_secilmeyen=round(sonraki, 2), ayrim_orani=round(sinir / max(sonraki, 1e-6), 2), plakalar=[])
    for i, j in zip(r, c):
        x, y, v = sec[j]; w = ws[Wi[int(y), int(x)]]
        out['plakalar'].append(dict(yuva=int(i) + 1, x=round(x, 1), y=round(y, 1), w=int(w), skor=round(v, 2), kilavuz=[round(g[i][0], 1), round(g[i][1], 1)], kilavuz_sapma_px=round(float(C[i, j]), 1)))
    out['kilavuz_sapma_medyan_px'] = round(float(np.median([q['kilavuz_sapma_px'] for q in out['plakalar']])), 1)
    out['kilavuz_sapma_azami_px'] = round(float(max(q['kilavuz_sapma_px'] for q in out['plakalar'])), 1)
    json.dump(out, open(pos[2], 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in out.items() if k != 'plakalar'}, ensure_ascii=False))
    if '--recete-yaz' in a:
        rc['plakalar_px'] = [[q['x'], q['y'], q['w'], round(q['w'] * 0.55), 1.0] for q in sorted(out['plakalar'], key=lambda q: q['yuva'])]
        rc['plaka_kaynak'] = 'plaka_resimden.py (elips-halka sablonu)'
        json.dump(rc, open(a[a.index('--recete-yaz') + 1], 'w', encoding='utf-8'))
    if png:
        o = cv2.cvtColor(im, cv2.COLOR_RGB2BGR).copy()
        for q in out['plakalar']:
            cv2.ellipse(o, (int(q['x']), int(q['y'])), (q['w'] // 2, int(q['w'] * 0.275)), 0, 0, 360, (0, 255, 255), 2)
            cv2.circle(o, (int(q['kilavuz'][0]), int(q['kilavuz'][1])), 5, (255, 0, 255), -1)
            cv2.putText(o, str(q['yuva']), (int(q['x']) - 8, int(q['y']) + 6), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        cv2.imwrite(png, o)

if __name__ == '__main__': main()
