# dunya_cagN_genis.webp: genisletilen dag/ucurum bolumu ile asil resim arasindaki parlaklik basamagini (y=210 ve y=874) siler.
# Ekin iki yanindaki renk, genis bir pencerede olculur; fark disari dogru yumusakca soner, ek satirinin cevresi iki yandan harmanlanir.
import cv2, numpy as np, os
from PIL import Image
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets')
UST, ALT, BOY, HAR = 210, 874, 130, 6
YAN = {1: (356, -1), 2: (1180, 1)}
def ek_sil(a, ek, yon):
    """a yerinde degisir: ek satirinin 'yon' tarafi (disari) icerinin parlakligina cekilir"""
    ic = a[ek:ek + 10] if yon < 0 else a[ek - 10:ek]; dis = a[ek - 10:ek] if yon < 0 else a[ek:ek + 10]
    g = lambda v: cv2.GaussianBlur(np.ascontiguousarray(v.mean(0)[None]), (0, 0), sigmaX=22, borderType=cv2.BORDER_REPLICATE)[0]
    oran = np.clip((g(ic).mean(1) + 6) / (g(dis).mean(1) + 6), .35, 1.25)[:, None]
    for i in range(BOY):
        y = ek - 1 - i if yon < 0 else ek + i
        t = (1 - i / BOY); t = t * t * (3 - 2 * t); a[y] *= oran ** t
    b = a.copy()        # ek cizgisi: iki yan birbirine yansitilarak karisir
    for i in range(HAR):
        t = .5 * (1 - i / HAR); u, v = ek - 1 - i, ek + i
        a[u] = b[u] * (1 - t) + b[v] * t; a[v] = b[v] * (1 - t) + b[u] * t
for n in (1, 2):
    p = f'{K}/dunya_cag{n}_genis.webp'; a = np.asarray(Image.open(p).convert('RGB')).astype(np.float32).copy()
    ek_sil(a.transpose(1, 0, 2), *YAN[n])          # yan ek (devrik goruntude satir olur)
    for ek, yon in ((UST, -1), (ALT, 1)): ek_sil(a, ek, yon)
    Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).save(p, quality=90, method=6)
    print(n)
    # canli video eski parlakliktadir: ek cizgisine yaklastikca maskesi soner (hareket orada durur, renk farki gorunmez)
    mp = f'{K}/../canli/dunya_cag{n}_genis_maske.png'; m = np.asarray(Image.open(mp)).copy(); s = m.shape[0] / 1024
    X0, yy = YAN[n]
    for x in range(m.shape[1]):
        d = (X0 - x / s) * -yy
        if d > 0:
            t = max(0., 1 - d / BOY); t = t * t * (3 - 2 * t); m[:, x, 3] = (m[:, x, 3] * (1 - t)).astype(np.uint8)
    for y in range(m.shape[0]):
        d = UST - y / s if y / s < UST else y / s - ALT
        if y / s < UST or y / s > ALT:
            t = max(0., 1 - d / BOY); t = t * t * (3 - 2 * t); m[y, :, 3] = (m[y, :, 3] * (1 - t)).astype(np.uint8)
    Image.fromarray(m).save(mp)
