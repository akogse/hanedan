# 28 Ara: yolun son parcasi, resmin KENDI yol dokusuyla kopru agzina dogru genisleyerek yeniden cizilir (5 ve 7).
# Eski uc komsu zeminle kapatilir; doku kaynagi ayni resmin duzgun yol parcasidir. Dunya birimi. python araclar/n389/agiz_kur.py <git surumu>
import cv2, numpy as np, subprocess, sys, os
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
IS = {'stage3_tam_f': dict(src=[(1313,1000),(1361,1001),(1409,999),(1456,994),(1504,988),(1552,985),(1599,993),(1647,995),(1695,988),(1742,982)],
        hed=[(1560,986),(1620,994),(1690,989),(1742,978),(1784,955),(1815,920),(1838,880),(1860,835),(1884,792),(1912,752)], yar=(47,74), sil=(1730,640,2010,1045), kay=(300,-55)),
      'stage3_donus_f': dict(src=[(1249,1006),(1295,993),(1339,973),(1380,947),(1417,916),(1449,881),(1479,843),(1504,802),(1532,763)],
        hed=[(1417,916),(1449,881),(1479,843),(1506,806),(1537,775),(1577,752),(1622,733),(1668,712),(1730,676)], yar=(48,84), sil=(1575,540,1930,850), kay=(330,45))}
def egri(P, n):
    P = np.array(P, float); P = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(P)-2):
        t = np.linspace(0, 1, 60, endpoint=False)[:, None]; a, b, c, d = P[i-1:i+3]
        o.append(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t**2+(3*b-a-3*c+d)*t**3))
    o = np.vstack(o + [P[-2:-1]]); s = np.r_[0, np.cumsum(np.hypot(*np.diff(o, axis=0).T))]
    q = np.linspace(0, s[-1], n) if n else np.arange(0, s[-1], 1.); return np.c_[np.interp(q, s, o[:, 0]), np.interp(q, s, o[:, 1])]
rng = np.random.default_rng(5)
for ad, d in IS.items():
    a = cv2.imdecode(np.frombuffer(subprocess.run(['git','-C',K,'show',f'{sys.argv[1]}:assets/tablo_{ad}.webp'],capture_output=True,check=True).stdout,np.uint8),1)
    f = a.shape[1]/(2304+2*458.25*1.5); ox, oy = 458.25*1.5, (160+305.5)*1.5
    x0, y0, x1, y1 = 1150, 500, 2350, 1150; X = lambda v: (v+ox)*f; Y = lambda v: (v+oy)*f
    H, W = int((y1-y0)*f), int((x1-x0)*f); gx, gy = np.meshgrid(np.arange(W)/f+x0, np.arange(H)/f+y0); gx = gx.astype(np.float32); gy = gy.astype(np.float32)
    kes = cv2.remap(a, X(gx), Y(gy), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    dag = lambda s, g: cv2.GaussianBlur(rng.standard_normal((H, W)).astype(np.float32), (0, 0), s) * g
    # 1) eski ucu komsu zeminle kapat
    L = d['sil']; m = np.zeros((H, W), np.float32); cv2.rectangle(m, (int((L[0]-x0)*f), int((L[1]-y0)*f)), (int((L[2]-x0)*f), int((L[3]-y0)*f)), 1, -1)
    m = cv2.GaussianBlur(m, (0, 0), 9*f)
    zem = cv2.remap(a, X(gx+d['kay'][0]), Y(gy+d['kay'][1]), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    eski = d.get('eski'); m = m[..., None]; N = kes*(1-m) + zem*m
    # 2) yeni uc: her piksel icin en yakin egri noktasi
    P, S = egri(d['hed'], 0), egri(d['src'], 0); Tn = np.gradient(P, axis=0); Tn /= np.hypot(*Tn.T)[:, None]; Sn = np.gradient(S, axis=0); Sn /= np.hypot(*Sn.T)[:, None]
    from scipy.spatial import cKDTree
    _, i = cKDTree(P).query(np.c_[gx.ravel(), gy.ravel()]); i = i.reshape(H, W)
    dx, dy = gx-P[i, 0], gy-P[i, 1]; v = -dx*Tn[i, 1]+dy*Tn[i, 0]; boy = dx*Tn[i, 0]+dy*Tn[i, 1]
    t = np.clip((i-(len(P)-190))/170., 0, 1); t = t*t*(3-2*t); yar = d['yar'][0]+(d['yar'][1]-d['yar'][0])*t
    ks = 1+.10*np.tanh(dag(9*f, 9*f*3.5)); vs = v/yar*d['yar'][0]
    j = np.clip(i*(len(S)-1)/(len(P)-1), 0, len(S)-1).astype(int); sx = S[j, 0]-Sn[j, 1]*vs; sy = S[j, 1]+Sn[j, 0]*vs
    yol = cv2.remap(a, X(sx).astype(np.float32), Y(sy).astype(np.float32), cv2.INTER_CUBIC)
    al = np.clip((yar*ks+6-np.abs(v))/13, 0, 1)*np.clip(i/70., 0, 1)*(np.abs(boy) < 8); al = cv2.GaussianBlur(al.astype(np.float32), (0, 0), 1.6*f)[..., None]
    N = N*(1-al)+yol*al
    # yalniz degisen yer yazilir; gerisi piksel piksel ayni
    b = a.copy(); ix, iy = int(round(X(x0))), int(round(Y(y0))); deg = np.clip(cv2.GaussianBlur(((m[..., 0] > .004)|(al[..., 0] > .004)).astype(np.float32), (0, 0), 2), 0, 1)[..., None]
    p = b[iy:iy+H, ix:ix+W]; p[:] = np.clip(p*(1-deg)+N*deg, 0, 255).round().astype(np.uint8)
    cv2.imwrite(f'{K}/assets/tablo_{ad}.webp', b, [cv2.IMWRITE_WEBP_QUALITY, 92]); cv2.imwrite(f'/tmp/h/ag_{ad}.jpg', cv2.resize(p, (900, int(900*H/W)), interpolation=3))
