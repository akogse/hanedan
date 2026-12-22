"""magenta zemin -> alfa + despill. kullanim: anahtar.py girdi.png cikti.png"""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

def anahtarla(rgb):
    c = rgb.astype(np.float32)
    R, G, B = c[..., 0], c[..., 1], c[..., 2]
    mag = np.clip((np.minimum(R, B) - G) / 255.0, 0, 1)
    # kesin zemin: tam magenta'ya yakin ve kenardan ulasilabilir ya da buyuk kapali cep
    zemin0 = (mag > 0.55) & (G < 110)
    lab, n = ndi.label(zemin0)
    kenar = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    alan = ndi.sum(zemin0, lab, range(1, n + 1))
    keep = np.zeros(n + 1, bool)
    for i in range(1, n + 1):
        if i in kenar or alan[i - 1] >= 3: keep[i] = True
    zemin = keep[lab]
    # bant: zeminin 4 px yakini (yarim saydam gecis)
    bant = ndi.binary_dilation(zemin, iterations=5) & ~zemin
    a = np.ones_like(mag)
    a[zemin] = 0
    # karisim: C = a F + (1-a) M ; F'nin magentasi ~0 varsayimi
    ab = 1 - np.clip((mag - 0.12) / 0.85, 0, 1)
    a[bant] = np.minimum(1, ab[bant] * 1.0)
    # kenar saclarini temizle: cok dusuk alfa'yi 0, ona yakini keskinlestir
    a = np.where(a < 0.06, 0, a)
    # on plan rengi: karisim cikar
    F = c.copy()
    m = bant & (a > 0)
    M = np.array([255, 0, 255], np.float32)
    F[m] = (c[m] - (1 - a[m])[:, None] * M) / a[m][:, None]
    F = np.clip(F, 0, 255)
    # despill: bantta ve 2 px icinde kalan magenta payi (min(R,B)-G) kirmizi/mavi'den dus
    ic = ndi.binary_dilation(~(a > 0.98) | bant, iterations=2) & (a > 0)
    sp = np.clip(np.minimum(F[..., 0], F[..., 2]) - F[..., 1], 0, None)
    # kirmizi aglikli renklerde (R>>B) spill = B - G; mavi aglikli (B>>R) spill = R - G
    for ch in (0, 2):
        d = np.where(ic, np.clip(F[..., ch] - np.maximum(F[..., 1], 0), 0, None), 0)
        # yalniz dusuk kanal (min) magenta tasir
        low = F[..., ch] <= F[..., 2 - ch]
        F[..., ch] = np.where(ic & low, F[..., ch] - np.minimum(d, sp) * 1.0, F[..., ch])
    # kenar rengi: tam opak cekirdegin (1 px eroze) en yakin rengi; sizinti kalmaz
    core = ndi.binary_erosion(a > 0.98, iterations=1)
    idx = ndi.distance_transform_edt(~core, return_distances=False, return_indices=True)
    yakin = F[idx[0], idx[1]]
    kenarpx = (~core) & (a > 0)
    F[kenarpx] = yakin[kenarpx]
    # bant icinde kalan magenta payini her kanaldan dus (nane-pembe sizinti)
    sp2 = np.clip(np.minimum(F[..., 0], F[..., 2]) - F[..., 1], 0, None)
    bb = bant & (a > 0)
    F[..., 0] = np.where(bb, F[..., 0] - 0.7 * sp2, F[..., 0])
    F[..., 2] = np.where(bb, F[..., 2] - 0.7 * sp2, F[..., 2])
    F = np.clip(F, 0, 255)
    # 1 px alfa erozyonu ile kalan saçak: kenar piksellerinde alfa'yi hafif daralt
    a2 = a.copy()
    sinir = ndi.binary_dilation(a < 0.5, iterations=1) & (a >= 0.5) & (a < 0.98)
    a2[sinir] *= 0.7
    out = np.dstack([np.clip(F, 0, 255), a2 * 255]).astype(np.uint8)
    out[out[..., 3] == 0, :3] = 0
    return out

if __name__ == '__main__':
    im = Image.open(sys.argv[1]).convert('RGB')
    Image.fromarray(anahtarla(np.array(im)), 'RGBA').save(sys.argv[2])
