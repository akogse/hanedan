# N382: TABLO yollarini boyali yolun ortasina oturtur (dik dogrultuda +-G px, yol rengi R-B). python -X utf8 araclar/n382/yol_otur.py <cfg.py> [G] [esik]
import sys, os, re, json, tempfile, numpy as np, cv2
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
T = os.environ.get('N382_TMP', tempfile.gettempdir() + '/n382')
C = {}; exec(open(sys.argv[1], encoding='utf-8').read(), C); key = C['KEY']; G = int(sys.argv[2]) if len(sys.argv) > 2 else 30
d = json.load(open(T + '/p6/d.json'))[key]; z = d['z']
I = cv2.imread(f'{T}/p6/{key}.png').astype(np.float32); sk = cv2.GaussianBlur(I[:, :, 2] - I[:, :, 0], (0, 0), 2)
p = R + '/kaynak/oyun.js'; s = open(p, 'rb').read().decode()
i = s.index(f'harita_{key}: {{'); a = s.index('paths: [[', i) + len('paths: [['); b = s.index(']],', a); yo = s[a:b].split('], [')
yeni = []
for n_, y in enumerate(yo):
    P = np.array([[float(u), float(v)] for u, v in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)', y)])
    q = (P - (d['x0'], d['y0'])) * z
    L = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; t = np.arange(0, L[-1], 4.0); Q = np.stack([np.interp(t, L, q[:, 0]), np.interp(t, L, q[:, 1])], 1)
    D = np.gradient(Q, axis=0); D /= np.hypot(*D.T)[:, None] + 1e-9; N = np.stack([-D[:, 1], D[:, 0]], 1); o = np.arange(-G, G + 1.0)
    S = np.stack([cv2.remap(sk, (Q + N * v)[:, 0].astype(np.float32)[None], (Q + N * v)[:, 1].astype(np.float32)[None], 1)[0] for v in o], 1)
    esik = float(sys.argv[3]) if len(sys.argv) > 3 else np.percentile(S, 55) + 10
    kay = np.full(len(Q), np.nan)
    for k, sat in enumerate(S):
        m = sat > esik; kenar = np.flatnonzero(np.diff(np.r_[0, m.astype(int), 0])); par = [(kenar[j], kenar[j + 1]) for j in range(0, len(kenar), 2)]
        par = [(x0, x1) for x0, x1 in par if 8 <= x1 - x0 <= 2 * G - 8 and x0 > 0 and x1 < len(o)]   # tam gorunen, yol genisliginde parca
        if par: kay[k] = min((o[x0:x1].mean() for x0, x1 in par), key=abs)
    iyi = ~np.isnan(kay); print(f'yol {n_}: {iyi.mean():.0%} olculdu, ortanca kayma {np.nanmedian(np.abs(kay)) if iyi.any() else 0:.1f} px')
    if iyi.sum() < 10: yeni.append(y); continue
    k_ = np.interp(np.arange(len(Q)), np.flatnonzero(iyi), kay[iyi])
    k_ = np.array([np.median(k_[max(0, j - 7):j + 8]) for j in range(len(k_))]); k_ = np.convolve(np.pad(k_, 6, 'edge'), np.ones(13) / 13, 'valid')
    Q2 = Q + N * k_[:, None]; Q2[-1] = q[-1]; son = np.clip((t[-1] - t) / 60, 0, 1)[:, None]; Q2 = Q + (Q2 - Q) * son   # kopru agzi ucu yerinde kalir
    W = Q2 / z + (d['x0'], d['y0']); sec = W[::3]; sec = np.vstack([sec, W[-1]])
    yeni.append(', '.join('b(%d, %d)' % (round(u), round(v)) for u, v in sec))
s = s[:a] + '], ['.join(yeni) + s[b:]; open(p, 'wb').write(s.encode())
