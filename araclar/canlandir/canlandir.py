"""Haritadaki donuk duman, nehir ve koru resmin KENDI pikselleriyle canlandirir; 'yer' kutulu, dongusu dikissiz video + maske uretir.
Duman: yumusak duman katmani (resim - arkasi) eksen boyunca yukselen puflarla ve hafif salinimla oynar; arkadaki tas/agac yerinde kalir.
Nehir: iki evreli akis, kiyida hiz sifir. Kor: turuncu pikseller titrer. Eski video varsa kendi maskesiyle aynen ustune biner.
Koordinatlar resmin 1500x1000 onizlemesinde. Kullanim: python3 canlandir.py <bolum> [cikti klasoru]   (oyuna yazma: --yaz)"""
import cv2, json, os, subprocess, sys
import numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# duman: ([eksen noktalari dipten tepeye], dip yari eni, tepe yari eni) · nehir: ayni, akis yonunde · kor: [x0,y0,x1,y1]
B = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yerler.json'), encoding='utf-8'))

def eksen(l, a, b, X, Y):
    """her piksel icin: eksen boyunca yol (0..L), yanal uzaklik / yari en, teget"""
    p = np.array(l, float); t = np.linspace(0, 1, 60); k = np.linspace(0, 1, len(p))
    q = np.stack([np.interp(t, k, p[:, 0]), np.interp(t, k, p[:, 1])], 1)
    for _ in range(25): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
    s = np.r_[0, np.cumsum(np.hypot(*np.diff(q, axis=0).T))]; d = (X[..., None] - q[:, 0]) ** 2 + (Y[..., None] - q[:, 1]) ** 2
    tg = np.gradient(q, axis=0); tg /= np.hypot(*tg.T)[:, None]
    w = np.exp(-(d - d.min(-1, keepdims=True)) / 30); w /= w.sum(-1, keepdims=True)
    yol = (w * s).sum(-1); tx = (w * tg[:, 0]).sum(-1); ty = (w * tg[:, 1]).sum(-1)
    yan = np.sqrt(d.min(-1)) / (a + (b - a) * yol / s[-1])
    return yol, yan, tx, ty, s[-1]

def yumusak(x, a, b): x = np.clip((x - a) / (b - a), 0, 1); return x * x * (3 - 2 * x)

def main():
    sid = sys.argv[1]; S = B[sid]; cik = next((a for a in sys.argv[2:] if a[0] != '-'), '/tmp/canlandir'); os.makedirs(cik, exist_ok=True)
    im0 = cv2.imread(os.path.join(KOK, 'assets', S['resim'] + '.webp')); H, W = im0.shape[:2]; N = S.get('kare', 192); rng = np.random.default_rng(5)
    x0, y0, x1, y1 = S['kutu']; o = S.get('olcek', .95)
    nw, nh = int((x1 - x0) * o) // 2 * 2, int((y1 - y0) * o) // 2 * 2
    im = cv2.resize(im0[round(y0 * H / 1000):round(y1 * H / 1000), round(x0 * W / 1500):round(x1 * W / 1500)], (nw, nh), interpolation=cv2.INTER_AREA).astype(np.float32)
    gy, gx = np.mgrid[0:nh, 0:nw].astype(np.float32); X, Y = gx / o + x0, gy / o + y0
    mas = np.zeros((nh, nw), np.float32); D = []; R = []
    def gur(boy_s, boy_y):  # yol ekseninde periyodik gurultu
        g = rng.standard_normal((64, 256)).astype(np.float32); g = np.hstack([g] * 3)
        g = cv2.GaussianBlur(g, (0, 0), boy_s, sigmaY=boy_y); g = g[:, 256:512]; return g / g.std()
    for l, a, b in S.get('duman', []):
        yol, yan, tx, ty, L = eksen(l, a, b, X, Y)
        m = (1 - yumusak(yan, .75, 1.7)) * (1 - yumusak(np.hypot(X - l[-1][0], Y - l[-1][1]), b * 1.2, b * 2.2) * 0)
        dolu = ((yan < 1.55) * 255).astype(np.uint8)
        u = im.clip(0, 255).astype(np.uint8); ar = cv2.inpaint(u, dolu, 4, cv2.INPAINT_TELEA).astype(np.float32); ar = cv2.GaussianBlur(ar, (0, 0), 2)
        Sl = cv2.GaussianBlur(np.maximum(im - ar, 0) * m[..., None], (0, 0), 1.3 * o)
        uc = yumusak(yol, 0, 7)  # bacanin agzinda sabit baslar
        D.append((Sl, yol, yan, tx, ty, uc, gur(7, 6), gur(13, 10), rng.random() * 6.28)); mas = np.maximum(mas, 1 - yumusak(yan, 1.9, 2.7))
    # sudaki kayalar (x, y, yari en, yari boy) yerinde durur; akan katmanda yerleri suyla doldurulur
    kaya = np.zeros((nh, nw), np.float32)
    for a, b, c, d in S.get('kaya', []): kaya = np.maximum(kaya, 1 - yumusak(np.hypot((X - a) / c, (Y - b) / d), .95, 1.35))
    su = cv2.inpaint(im.clip(0, 255).astype(np.uint8), (kaya > .02).astype(np.uint8) * 255, 5, cv2.INPAINT_TELEA).astype(np.float32) if S.get('kaya') else im
    for l, a, b in S.get('nehir', []):
        yol, yan, tx, ty, L = eksen(l, a, b, X, Y); hz = (1 - yumusak(yan, .55, 1.0)) * yumusak(yol, 0, 6) * (1 - yumusak(yol, L - S.get('nehir_son', 6), L))
        R.append((hz, tx, ty)); mas = np.maximum(mas, (1 - yumusak(yan, .9, 1.25)) * (1 - yumusak(yol, L - 4, L)))
    K = np.zeros((nh, nw), np.float32); g = im
    for a, b, c, d in S.get('kor', []): K = np.maximum(K, (1 - yumusak(np.maximum(np.maximum(a - X, X - c), np.maximum(b - Y, Y - d)), 0, 6)))
    K *= yumusak(g[..., 2] - g[..., 0], 45, 110) * yumusak(g[..., 2], 110, 190); K = cv2.GaussianBlur(K, (0, 0), 1.2); mas = np.maximum(mas, yumusak(cv2.GaussianBlur(K, (0, 0), 4), .02, .15))
    f1, f2 = rng.random((2, nh // 6 + 2, nw // 6 + 2)) * 6.28
    f1, f2 = [cv2.resize(np.dstack([np.cos(f), np.sin(f)]).astype(np.float32), (nw, nh), interpolation=cv2.INTER_CUBIC) for f in (f1, f2)]
    eski = []
    if S.get('eski'):
        v, m, (ex, ey, ew, eh) = S['eski']; c = cv2.VideoCapture(os.path.join(KOK, v) if not os.path.isabs(v) else v)
        while True:
            ok, f = c.read()
            if not ok: break
            eski.append(f)
        N = len(eski); em = cv2.imread(os.path.join(KOK, m) if not os.path.isabs(m) else m, -1)[..., 3].astype(np.float32) / 255
        sx, sy = eski[0].shape[1] / (ew * 1500), eski[0].shape[0] / (eh * 1000)
        mx, my = ((X - ex * 1500) * sx).astype(np.float32), ((Y - ey * 1000) * sy).astype(np.float32)
        ic = yumusak(Y - ey * 1000, 1, S.get('eski_ust', 26)) * ((X > ex * 1500 + 1) & (X < (ex + ew) * 1500 - 1) & (Y < (ey + eh) * 1000 - 1))
        em = cv2.remap(em, mx * em.shape[1] / eski[0].shape[1], my * em.shape[0] / eski[0].shape[0], cv2.INTER_LINEAR, borderValue=0) * ic; mas = np.maximum(mas, em)
    V = []; hizN = S.get('hiz', 1.0)
    for t in range(N):
        fz = t / N; k = im.copy()
        for hz, tx, ty in R:
            T = 4; A = 0; Q = 0
            for e in (0, .5):
                u = (fz * T * hizN + e) % 1; w = .5 - .5 * np.cos(2 * np.pi * u); dd = (u - .5) * S.get('nehir_adim', 26) * o * hz
                A = A + w * cv2.remap(su, (gx - tx * dd).astype(np.float32), (gy - ty * dd).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101); Q += w
            A /= Q; ort = cv2.GaussianBlur(A, (0, 0), 5 * o); A = ort + (A - ort) * 1.18; h = (np.clip(hz * 3, 0, 1) * (1 - kaya))[..., None]; k = k * (1 - h) + A * h
        for Sl, yol, yan, tx, ty, uc, g1, g2, fa in D:
            sal = uc * np.minimum(yol / 22, 1.6) * o * (1.5 * np.sin(2 * np.pi * (3 * fz - yol / 62) + fa) + 1.0 * np.sin(2 * np.pi * (5 * fz - yol / 37) + 2 * fa))
            H_ = cv2.remap(Sl, (gx + ty * sal).astype(np.float32), (gy - tx * sal).astype(np.float32), cv2.INTER_LINEAR)
            yn = np.clip(32 + np.sign((X * ty - Y * tx) - 0) * 0 + yan * 7, 0, 63).astype(np.float32)
            p = 0
            for g_, per, tur, ag in ((g1, 128.0, 2, .30), (g2, 192.0, 1, .22)):
                sx_ = ((yol / per - fz * tur) % 1) * 256; p = p + ag * cv2.remap(np.hstack([g_, g_[:, :2]]), sx_.astype(np.float32), yn, cv2.INTER_LINEAR)
            k += H_ * (1 + uc * np.clip(p, -.75, .8))[..., None] - Sl
        tit = .13 * (f1[..., 0] * np.cos(2 * np.pi * 9 * fz) + f1[..., 1] * np.sin(2 * np.pi * 9 * fz)) + .12 * (f2[..., 0] * np.cos(2 * np.pi * 14 * fz) + f2[..., 1] * np.sin(2 * np.pi * 14 * fz))
        k *= 1 + (K * (tit * 1.5 + .03 * np.sin(2 * np.pi * 5 * fz)))[..., None]
        if eski: e = cv2.remap(eski[t], mx, my, cv2.INTER_LINEAR).astype(np.float32); k = k * (1 - em[..., None]) + e * em[..., None]
        V.append(np.clip(k, 0, 255).astype(np.uint8))
    ad = S['ad']; mp = f'{cik}/tablo_{ad}.mp4'
    pr = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{nw}x{nh}', '-r', '24', '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', mp], stdin=subprocess.PIPE)
    for k in V: pr.stdin.write(k.tobytes())
    pr.stdin.close(); pr.wait()
    kn = np.minimum(np.minimum(gx, nw - 1 - gx), np.minimum(gy if y0 > 0 else gx * 0 + 99, nh - 1 - gy)); mas *= yumusak(kn, 0, 5)
    cv2.imwrite(f'{cik}/tablo_{ad}_maske.png', np.dstack([np.full((nh // 2, nw // 2, 3), 255, np.uint8), cv2.resize((np.clip(mas, 0, 1) * 255).astype(np.uint8), (nw // 2, nh // 2), interpolation=cv2.INTER_AREA)]))
    G = np.stack([cv2.cvtColor(v, 6) for v in V[::6]]).astype(np.float32).std(0); d = [float(np.abs(V[i].astype(int) - V[(i + 1) % N]).mean()) for i in range(0, N, 1)]
    print(sid, ad, f'{nw}x{nh}', N, 'kare', os.path.getsize(mp) // 1024, 'KB yer', [round(x0 / 1500, 5), round(y0 / 1000, 5), round(nw / o / 1500, 5), round(nh / o / 1000, 5)], 'dikis', round(d[-1], 2), 'ort', round(float(np.mean(d)), 2))
    np.save(f'{cik}/{sid}_std.npy', G)
    for n, i in enumerate((0, 16, 32, 48)): cv2.imwrite(f'{cik}/{sid}_{n}.png', V[i])
    if '--yaz' in sys.argv:
        import shutil
        for s in ('.mp4', '_maske.png'): shutil.copy(f'{cik}/tablo_{ad}{s}', f'{KOK}/canli/tablo_{ad}{s}')
main()
