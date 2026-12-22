"""N231: BUKME KONTROLU. ChatGPT videosunda sis/duman/su/alev/kus DISINDAKI (kaya, agac govdesi, yapi, yol) kenarli alanlarin
BUKULMESINI (geometrik kayma) yakalar. Yontem: baslangic karesi (resim) ile videonun her N. karesi arasinda yogun optik akis (Farneback);
yalniz KENAR-YOGUN hucrelerde (Sobel gradyan yogunlugu, baslangic resminden) akis buyuklugu olculur: sis/duman parlaklik degistirir ama kenari
kaydirmaz; bukme ise kenari kaydirir. Hucre (varsayilan 48 px @1536) icin: akis p90'inin zaman boyunca en buyugu >= --esik (px @1536) ve kenar
yogunlugu >= --kenar ise IHLAL. --serbest maske.png: beyaz = hareketi SERBEST alan (alev/su/kus kutulari; bu hucreler sayilmaz).
Cikti: <rapor>.json + ihlal kaplamasi jpg (kirmizi hucre = BUKME IHLALI) ; cikis kodu 0 gecti, 4 ihlal var.
Kullanim: python -X utf8 -E araclar/video_bukme.py video.mp4 baslangic.png [--serbest m.png] [--esik 0.9] [--kenar 0.06] [--hucre 48] [--kapla out.jpg] [--rapor out.json]"""
import sys, json, argparse
import numpy as np, cv2

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('video'); ap.add_argument('resim')
    ap.add_argument('--serbest'); ap.add_argument('--esik', type=float, default=0.9); ap.add_argument('--kenar', type=float, default=0.06)
    ap.add_argument('--hucre', type=int, default=48); ap.add_argument('--adim', type=int, default=8); ap.add_argument('--olcek', type=float, default=0.5)
    ap.add_argument('--kutu', action='append', default=[], help='x,y,w,h (video px) SERBEST alan, tekrarlanabilir (sancak, kus, su)'); ap.add_argument('--alevsiz', action='store_true', help='alev/koz otomatik serbest sayilmasin')
    ap.add_argument('--kapla'); ap.add_argument('--rapor')
    a = ap.parse_args()
    cv2.setNumThreads(2)
    im = cv2.imread(a.resim); H0, W0 = im.shape[:2]
    c = cv2.VideoCapture(a.video); fr = []
    while True:
        ok, f = c.read()
        if not ok: break
        fr.append(f)
    ref = cv2.resize(im, (fr[0].shape[1], fr[0].shape[0])) if im.shape[:2] != fr[0].shape[:2] else im
    h, w = ref.shape[:2]; s = a.olcek; sw, sh = int(w * s), int(h * s)
    g0 = cv2.cvtColor(cv2.resize(ref, (sw, sh), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
    # kenar yogunlugu: Sobel buyuklugu (yumusatilmis resimde), hucre ortalamasi, 0..1
    gx = cv2.Sobel(cv2.GaussianBlur(g0, (0, 0), 1.2), cv2.CV_32F, 1, 0); gy = cv2.Sobel(cv2.GaussianBlur(g0, (0, 0), 1.2), cv2.CV_32F, 0, 1)
    gm = np.hypot(gx, gy); kenar = (gm > 60).astype(np.float32)
    hs = max(2, int(a.hucre * s)); ny, nx = sh // hs, sw // hs
    ken = kenar[:ny * hs, :nx * hs].reshape(ny, hs, nx, hs).mean((1, 3))
    serb = np.zeros((ny, nx), bool)
    if a.serbest:
        m = cv2.imread(a.serbest, 0); m = cv2.resize(m, (sw, sh), interpolation=cv2.INTER_AREA) > 127
        serb = m[:ny * hs, :nx * hs].reshape(ny, hs, nx, hs).mean((1, 3)) > 0.5
    for kx in a.kutu:
        x, y, bw, bh = [int(float(v) * s / hs) for v in kx.split(',')]
        serb[max(0, y):max(0, y) + bh + 1, max(0, x):max(0, x) + bw + 1] = True
    if not a.alevsiz:  # alev/koz/mesale: parlak, doygun, sicak ton -> serbest (1 hucre genislet)
        hsv = cv2.cvtColor(cv2.resize(ref, (sw, sh), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2HSV)
        al = ((hsv[..., 2] > 190) & (hsv[..., 1] > 130) & (hsv[..., 0] < 30)).astype(np.float32)[:ny * hs, :nx * hs].reshape(ny, hs, nx, hs).mean((1, 3)) > 0.03
        serb |= cv2.dilate(al.astype(np.uint8), np.ones((3, 3), np.uint8)).astype(bool)
    zmax = np.zeros((ny, nx), np.float32)
    for k in range(a.adim, len(fr), a.adim):
        gk = cv2.cvtColor(cv2.resize(fr[k], (sw, sh), interpolation=cv2.INTER_AREA), cv2.COLOR_BGR2GRAY)
        fl = cv2.calcOpticalFlowFarneback(g0, gk, None, 0.5, 4, 21, 3, 7, 1.5, 0)
        mag = np.hypot(fl[..., 0], fl[..., 1]) / s  # px @ video cozunurlugu
        ch = mag[:ny * hs, :nx * hs].reshape(ny, hs, nx, hs).transpose(0, 2, 1, 3).reshape(ny, nx, -1)
        p90 = np.percentile(ch, 90, axis=2)
        zmax = np.maximum(zmax, p90)
    # serbest olmayan, kenar yogun hucrelerde esik asimi
    ihlal = (zmax >= a.esik) & (ken >= a.kenar) & ~serb
    box = []
    cs = a.hucre
    lab = cv2.connectedComponentsWithStats(ihlal.astype(np.uint8), connectivity=8)
    for i in range(1, lab[0]):
        x, y, bw, bh, ar = lab[2][i]
        if ar >= 2: box.append(dict(x=int(x * cs), y=int(y * cs), w=int(bw * cs), h=int(bh * cs), hucre=int(ar), akis_maks_px=round(float(zmax[lab[1] == i].max()), 2)))
    R = dict(video=a.video, resim=a.resim, esik_px=a.esik, kenar_esik=a.kenar, hucre_px=cs, kenarli_hucre=int(((ken >= a.kenar) & ~serb).sum()), ihlal_hucre=int(ihlal.sum()),
             ihlal_orani=round(float(ihlal.sum() / max(1, ((ken >= a.kenar) & ~serb).sum())), 4), akis_p90_maks_kenarli=round(float(zmax[(ken >= a.kenar) & ~serb].max()), 3),
             akis_p90_ort_kenarli=round(float(zmax[(ken >= a.kenar) & ~serb].mean()), 3), kutular=sorted(box, key=lambda b: -b['hucre']), durum='BUKME IHLALI' if len(box) else 'GECTI')
    if a.kapla:
        o = ref.copy()
        for yy in range(ny):
            for xx in range(nx):
                if ihlal[yy, xx]: cv2.rectangle(o, (xx * cs, yy * cs), ((xx + 1) * cs, (yy + 1) * cs), (0, 0, 255), -1)
        o = cv2.addWeighted(ref, 0.55, o, 0.45, 0)
        for b in R['kutular']: cv2.rectangle(o, (b['x'], b['y']), (b['x'] + b['w'], b['y'] + b['h']), (0, 255, 255), 3)
        cv2.imwrite(a.kapla, cv2.resize(o, (1024, int(1024 * h / w))), [cv2.IMWRITE_JPEG_QUALITY, 80])
    if a.rapor: json.dump(R, open(a.rapor, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in R.items() if k != 'kutular'}, ensure_ascii=False)); print('kutular', R['kutular'][:8])
    sys.exit(4 if box else 0)
main()
