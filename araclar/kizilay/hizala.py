"""kizilay ham png -> alfa + olcek/ayak hizasi -> webp. cikti: ../kizilay_cikti/ ve olcum json. python -E -P hizala.py KOK(repo) HAM ALFA CIKTI"""
import sys, os, re, json
import numpy as np
from PIL import Image
from scipy import ndimage as ndi
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anahtar import anahtarla
import cv2
KOK, HAM, ALFA, CIKTI = sys.argv[1:5]
os.makedirs(ALFA, exist_ok=True); os.makedirs(CIKTI, exist_ok=True)
oy_js = open(os.path.join(KOK, 'kaynak/oyun.js'), encoding='utf-8').read()
XT = {m.group(1): (float(m.group(2)), float(m.group(3)), float(m.group(4))) for m in re.finditer(r'^\s*(kule_[a-z]+_\d): \{ w: (\d+(?:\.\d+)?), ox: ([\d.]+), oy: ([\d.]+) \}', oy_js, re.M)}

def disc(al):
    ys, xs = np.nonzero(al)
    x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max()
    wd = x1 - x0 + 1
    for _ in range(4):
        band = int(0.30 * wd)
        sub = al[max(y0, y1 - band):y1 + 1]
        wr = sub.sum(1)
        wd = int(wr.max())
    rows = np.nonzero(wr >= 0.92 * wr.max())[0]
    cs = []
    for r in rows:
        xx = np.nonzero(sub[r])[0]; cs.append((xx.min() + xx.max()) / 2)
    return wd, float(np.median(cs)), int(y1), (x0, x1, y0, y1)

def yukle_alfa(f):
    im = Image.open(f)
    if im.mode == 'RGBA' and im.getchannel('A').getextrema()[0] < 255:   # N182: paket 11b ham dosyalari zaten SAYDAM (kullanici kesti): anahtarlama yok
        return np.array(im)
    return anahtarla(np.array(im.convert('RGB')))

def yerlestir(raw, s, fx_raw, fy_raw, fx_ref, fy_ref, Wr, Hr):
    """raw rgba'yi s ile olcekle, ayak noktasini (fx_ref,fy_ref)'e koy; ref tuvaline gore (padL,padT,W,H) donder"""
    im = Image.fromarray(raw, 'RGBA')
    nw, nh = round(im.width * s), round(im.height * s)
    im = im.resize((nw, nh), Image.LANCZOS)
    ox = fx_ref - fx_raw * s; oy = fy_ref - fy_raw * s   # raw'in sol-ust kosesi ref koordinatinda
    return im, ox, oy

def birlesik(ref_al, im, ox, oy):
    a = np.array(im)
    ox, oy = int(round(ox)), int(round(oy))
    Hr, Wr = ref_al.shape
    x0 = min(0, ox); y0 = min(0, oy); x1 = max(Wr, ox + a.shape[1]); y1 = max(Hr, oy + a.shape[0])
    can = np.zeros((y1 - y0, x1 - x0, 4), np.uint8)
    can[oy - y0:oy - y0 + a.shape[0], ox - x0:ox - x0 + a.shape[1]] = a
    refm = np.zeros(can.shape[:2], bool); refm[-y0:-y0 + Hr, -x0:-x0 + Wr] = ref_al
    return can, refm, -x0, -y0

rapor = {}
for t in ['gozcu', 'kisla', 'ejder', 'ayaz', 'balista', 'firtina']:
    for n in (1, 2, 3):
        ad = f'kule_{t}_{n}'
        if not os.path.isfile(os.path.join(HAM, ad + '_kizilay.png')): continue   # kismi paket (N182: yalniz gelenler)
        raw = yukle_alfa(os.path.join(HAM, ad + '_kizilay.png'))
        Image.fromarray(raw).save(os.path.join(ALFA, ad + '_kizilay.png'))
        ref = np.array(Image.open(os.path.join(KOK, 'assets', ad + '.webp')).convert('RGBA'))
        refal = ref[..., 3] > 40; rawal = raw[..., 3] > 40
        wdr, cxr, byr, _ = disc(refal); wd, cx, by, bb = disc(rawal)
        s = wdr / wd
        im, ox, oy = yerlestir(raw, s, cx, by, cxr, byr, refal.shape[1], refal.shape[0])
        can, refm, padL, padT = birlesik(refal, im, ox, oy)
        sil = can[..., 3] > 40
        iou = (sil & refm).sum() / (sil | refm).sum()
        # taban dairesi bandi (alttaki %30 disk genisligi)
        band = int(0.30 * wdr); yb = padT + byr
        bs = sil[yb - band:yb + 1]; br = refm[yb - band:yb + 1]
        iou_taban = (bs & br).sum() / (bs | br).sum()
        # cikti: ham cozunurlukte (en fazla 1.0 oran), yalniz ham kule kirpigi; ref tuval koordinatinda sinirlar
        r = min(1.0, 1.0 / s)
        ys, xs = np.nonzero(raw[..., 3] > 0)
        rx0, rx1, ry0, ry1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        crop = Image.fromarray(raw[ry0:ry1, rx0:rx1], 'RGBA')
        out = crop.resize((max(1, round(crop.width * s * r)), max(1, round(crop.height * s * r))), Image.LANCZOS)
        out.save(os.path.join(CIKTI, ad + '_kizilay.webp'), quality=88, method=6)
        Wr, Hr = refal.shape[1], refal.shape[0]
        w, oxf, oyf = XT[ad]
        bx0 = cxr + (rx0 - cx) * s; bx1 = cxr + (rx1 - cx) * s
        by0 = byr + (ry0 - by) * s; by1 = byr + (ry1 - by) * s
        Wn = bx1 - bx0; Hn = by1 - by0
        info = {'w': round(w * Wn / Wr, 2), 'ox': round((oxf * Wr - bx0) / Wn, 4), 'oy': round((oyf * Hr - by0) / Hn, 4),
                'w0': w, 'h0': w * Hr / Wr, 'oy0': oyf}  # w0/h0: referans kulenin oyun birimindeki eni/boyu (namlu yeri varsayilanla ayni kalsin: savas sonucu gorunumden bagimsiz)
        json.dump(info, open(os.path.join(CIKTI, ad + '_kizilay.json'), 'w'))
        rapor[ad] = dict(s=round(s, 3), iou=round(float(iou), 3), iou_taban=round(float(iou_taban), 3), disc_ref=wdr, disc_raw=wd, boyut=list(out.size), r=round(r,3), xt=info)
        print(ad, rapor[ad])
json.dump(rapor, open(os.path.join(CIKTI, '_olcum_kule.json'), 'w'), indent=1)
