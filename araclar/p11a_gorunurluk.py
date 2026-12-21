# N164-4: ambiyans görünürlük ölçümü (932x430@3 = 2796x1290 kırpığında): ADD karışımla eklenen ışığın kaplama oranı ve parçacık kontrastı.
# Kullanım: python -E -P araclar/p11a_gorunurluk.py [alfa_kul alfa_toz olcek_kul olcek_toz]
# Çıktı: ad, zemin, kaplama (eklenen ışık >= 10/255 olan piksel oranı), parçacık Weber kontrastı (ortanca ek / zemin), tepe ek.
import os, sys, cv2, numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARG = [float(x) for x in sys.argv[1:]] + [None] * 4
ALFA = {'amb_kul': ARG[0] or 1.0, 'amb_toz': ARG[1] or 1.0, 'amb_altin_huzme': 0.3, 'amb_mum_isigi': 0.4}
OLC = {'amb_kul': ARG[2] or 1.0, 'amb_toz': ARG[3] or 1.0, 'amb_altin_huzme': 1.0, 'amb_mum_isigi': 1.0}
W, H = 2796, 1290
for ad in ('amb_kul', 'amb_toz'):
    c = cv2.VideoCapture(os.path.join(KOK, 'canli', ad + '.webm')); n = int(c.get(7)); kay = []
    for i in range(0, n, 20):
        c.set(1, i); ok, x = c.read()
        if not ok: continue
        k = max(W / x.shape[1], H / x.shape[0]) * OLC[ad]
        x = cv2.resize(x, None, fx=k, fy=k, interpolation=cv2.INTER_LINEAR)
        y0, x0 = (x.shape[0] - H) // 2, (x.shape[1] - W) // 2
        kay.append(x[y0:y0 + H, x0:x0 + W].astype(np.float32) * ALFA[ad])
    for zemin, d in (('koyu(35)', 35), ('acik(170)', 170)):
        kap, kon, tepe = [], [], []
        for e in kay:
            ek = e.max(2)  # eklenen en parlak kanal
            gor = ek >= 10
            kap.append(gor.mean()); tepe.append(ek.max())
            if gor.any(): kon.append(np.median(ek[gor]) / d)
        print(f'{ad} alfa {ALFA[ad]} olcek {OLC[ad]} zemin {zemin}: kaplama %{100 * np.mean(kap):.3f}, parçacık kontrastı {np.mean(kon) if kon else 0:.2f}, tepe ek {np.mean(tepe):.0f}/255')
