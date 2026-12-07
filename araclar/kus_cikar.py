# kartal kulesi saldırı sayfasından kuşun uçuş karelerini ve kuşsuz (boş yuva) kuleyi ayırır
import sys, json
from PIL import Image
import numpy as np
from scipy import ndimage
def isle(ad, FW, FH, N):
    im = Image.open(f'assets/anim_{ad}_saldiri_sag.webp').convert('RGBA'); A = np.array(im); cols = im.width // FW
    kus = []
    for f in range(N):
        x0 = (f % cols) * FW; y0 = (f // cols) * FH; fr = A[y0:y0+FH, x0:x0+FW]
        m = fr[:, :, 3] > 40
        lab, n = ndimage.label(ndimage.binary_dilation(m, iterations=2))
        if n < 2: continue
        sz = ndimage.sum(m, lab, range(1, n+1)); big = int(np.argmax(sz)) + 1
        par = [i for i in range(1, n+1) if i != big and sz[i-1] >= 300]
        if not par: continue
        i = max(par, key=lambda q: sz[q-1]); ys, xs = np.where(lab == i)
        kus.append(dict(f=f, b=(xs.min(), ys.min(), xs.max(), ys.max()), cx=(xs.min()+xs.max())/2, lab=lab, i=i, big=big, fr=fr))
    # gidiş: kuşun yatayda ilerlediği kareler (en sağa varana dek)
    en = max(range(len(kus)), key=lambda k: kus[k]['cx'])
    git = [k for k in kus[:en+1] if k['b'][2]-k['b'][0] > 40]
    C = int(max(max(k['b'][2]-k['b'][0], k['b'][3]-k['b'][1]) for k in git) + 12)
    sh = Image.new('RGBA', (C*len(git), C))
    for j, k in enumerate(git):
        x1, y1, x2, y2 = k['b']; m = (k['lab'] == k['i'])
        p = k['fr'].copy(); p[~m] = 0
        par = Image.fromarray(p).crop((x1, y1, x2+1, y2+1))
        sh.paste(par, (j*C + (C-par.width)//2, (C-par.height)//2))
    sh.save(f'assets/kus_{ad[5:]}.webp', quality=88, method=6)
    # boş yuva: kuşun en uzakta olduğu karede yalnız kule
    k = kus[en]; p = k['fr'].copy(); p[~ndimage.binary_dilation(k['lab'] == k['big'], iterations=1)] = 0
    Image.fromarray(p).save(f'assets/anim_{ad}_bos.webp', quality=88, method=6)
    return dict(kus=f'kus_{ad[5:]}', C=C, n=len(git), boyut=round(C / FH, 3))
src = open('kaynak/oyun.js').read()
import re
out = {}
for ad in ['kule_kartal_1', 'kule_kartal_2', 'kule_kartal_3', 'kule_kartal_dal_grifon']:
    m = re.search(ad + r'_saldiri_sag: \{\s*url: "[^"]+",\s*frameWidth: (\d+),\s*frameHeight: (\d+),\s*frames: (\d+)', src)
    out[ad] = isle(ad, int(m[1]), int(m[2]), int(m[3]))
print(json.dumps(out))
