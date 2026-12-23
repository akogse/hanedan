# N296: on sur maskesinde KAPI GECIDI acar. Kok neden: assets/tablo_<harita>_onsur.webp (araclar/n270_avlu.py'nin resimden kestigi on sur piksellerinin alfa maskesi)
# kapi merkezi ile yolun dis noktasi arasindaki gecidi (avlu.json kapi) yer yer sur parcasi olarak tutuyor; sur parcasi kale/dusmanin USTUNE cizildigi icin yuruyen dusman surun arkasinda kaliyor.
# Cozum (veri, bayraksiz): gecit kapsulu (dis nokta -> kapi merkezi + IC birim ileri, yaricap R) maskenin alfa'sindan silinir (kenar 3 px yumusak). Maskenin RGB'si degismez; arka plan resmi ayni pikseli gosterir.
# Kullanim: python -X utf8 -E araclar/n296_kapi_gecit.py stage7_donus,stage15_donus   (tekrar calistirmak zararsiz: zaten silinmis alan silinmis kalir)
import sys, os, json, numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IC = 30.0
for m in sys.argv[1].split(','):
    j = json.load(open(os.path.join(KOK, 'notlar/inceleme/n270', m, 'avlu.json'), encoding='utf-8')); om = j['on_sur_maske']; k = j['kapi']
    p = os.path.join(KOK, 'assets', 'tablo_%s_onsur.webp' % m)
    im = Image.open(p).convert('RGBA'); a = np.asarray(im).copy(); H, W = a.shape[:2]
    sx = W / om['dunya_w']; sy = H / om['dunya_h']
    A = np.array(k['dis_nokta_dunya'], float); B = np.array(k['merkez_dunya'], float); u = (B - A) / np.hypot(*(B - A)); B2 = B + u * IC
    R = max(14.0, 0.35 * k['genislik_dunya'])
    yy, xx = np.mgrid[:H, :W]; X = om['dunya_x'] + (xx + .5) / sx; Y = om['dunya_y'] + (yy + .5) / sy
    d = B2 - A; t = np.clip(((X - A[0]) * d[0] + (Y - A[1]) * d[1]) / (d @ d), 0, 1)
    dist = np.hypot(X - (A[0] + t * d[0]), Y - (A[1] + t * d[1]))
    f = np.clip((dist - R) / (3 / sx), 0, 1)   # 0 icerde (sil), 1 disarida (dokunma), 3 px yumusak
    al0 = a[..., 3].astype(float); a[..., 3] = np.minimum(al0, al0 * f).astype(np.uint8)
    Image.fromarray(a, 'RGBA').save(p, 'WEBP', quality=90, alpha_quality=100, method=4)
    print(m, 'R', round(R, 1), 'silinen opak piksel', int(((al0 > 40) & (a[..., 3] <= 40)).sum()), 'dosya', os.path.getsize(p) // 1024, 'KB')
