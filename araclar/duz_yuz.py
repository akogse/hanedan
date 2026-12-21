# N148(1): 'düz yüz' kontrolü — düğme/sekme yüzünde ton çeşitliliği. Göz bu kusuru (kalibrasyon vaka 15) kaçırdı.
# Ölçü: yüzün sol ve sağ şeridinde (yazı gelmeyen yer) parlaklığın %5-%95 aralığı. Düz boya ~3-30, pahlı/parlak yüz 90+.
# SINIR: kenar ışığı/gölgesi olan yüzü geçirir; yüzün ortasındaki düzlüğü ölçmez.
# Kullanım: python araclar/duz_yuz.py            (yayındaki görseller + eski vaka karesi; düz düğme ya da yakalanmayan vaka varsa 1)
#           python araclar/duz_yuz.py <kare.png>  (../kal_kareler/15/a.png gibi 2796x1290 tam kare)
import os, sys, json
import numpy as np
from PIL import Image
from scipy import ndimage as nd
import cam_uret as C

KOK = C.KOK
ESIK = 60  # eski vaka en çok 31; yayındaki en zayıf düğme (pasif) 94
# düğme/sekme yüzü olan görseller: yuvalar.json'dakiler + F()'nin kullandığı pasif/yuvarlak olanlar
DUGMELER = ['dg_ana', 'dg_ikincil', 'dg_tehlike', 'dg_pasif', 'dg_k_ana', 'dg_k_ikincil', 'dg_k_tehlike', 'dg_k_pasif',
            'dugme_ana', 'dugme_ikincil', 'dugme_tehlike', 'brf_dugme_savas', 'z_fiyat_plakasi', 'dugme_yuvarlak', 'ui_dugme_yuvarlak', 'dugme_kapat']
# vaka 15 karesinden alınan parça ve içindeki yazısız yüz şeritleri (parça pikseli)
VAKA = os.path.join(KOK, 'araclar', 'kaynak_gorsel', 'vaka15_duz_yuz.png')
VAKA_SERIT = {'sekme Hazine': [(38, 25, 99, 76), (241, 25, 304, 76)], 'sekme Ayrıcalıklar': [(391, 25, 418, 76), (646, 25, 671, 76)],
              'fiyat 99,99': [(762, 164, 785, 220), (917, 164, 939, 220)]}

def parlaklik(im):
    zemin = Image.new('RGBA', im.size, (10, 15, 35, 255)); zemin.alpha_composite(im.convert('RGBA'))
    return np.asarray(zemin)[..., :3].astype(float) @ [0.299, 0.587, 0.114]

def aralik(v): return round(float(np.percentile(v, 95) - np.percentile(v, 5)))

def yuz_tonu(ad, im=None):
    """Plaka yüzünün (kenardan %7 içeri) sol+sağ %14'lük şeridindeki ton aralığı."""
    im = im or Image.open(os.path.join(KOK, 'assets', ad + '.webp'))
    m = C.plaka(ad)
    if m.shape != (im.height, im.width): m = np.asarray(Image.fromarray(m).resize(im.size))
    ys, xs = np.nonzero(m)
    m = nd.binary_erosion(m, iterations=max(1, round((ys.max() - ys.min() + 1) * 0.07)))
    x0, x1 = np.nonzero(m)[1].min(), np.nonzero(m)[1].max()
    m[:, int(x0 + 0.14 * (x1 - x0)):int(x1 - 0.14 * (x1 - x0))] = False
    return aralik(nd.median_filter(parlaklik(im), 3)[m])

def vaka_tonlari(yol=None):
    """Kare üstündeki yüzler. yol verilirse tam karedir (parça ondan kesilir)."""
    im = Image.open(yol or VAKA).convert('RGB')
    if yol:
        o = im.width / 2576
        im = im.crop([int(v * o) for v in (1180, 400, 2100, 625)])
    L = nd.median_filter(parlaklik(im), 3)
    return {ad: aralik(np.concatenate([L[y0:y1, x0:x1].ravel() for x0, y0, x1, y1 in s])) for ad, s in VAKA_SERIT.items()}

def denetle():
    """Sorun listesi: düz yüzlü düğme görselleri + eski vakayı artık yakalayamayan ölçüm."""
    sorun = [(ad, 'düz yüz', t) for ad in DUGMELER for t in [yuz_tonu(ad)] if t < ESIK]
    sorun += [(ad, 'eski vaka YAKALANMADI', t) for ad, t in vaka_tonlari().items() if t >= ESIK]
    return sorun

if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8')
    print('eşik', ESIK)
    for ad, t in vaka_tonlari(sys.argv[1] if len(sys.argv) > 1 else None).items(): print('vaka15', ad, t, 'KIRMIZI' if t < ESIK else 'yeşil (kaçtı)')
    for ad in DUGMELER:
        t = yuz_tonu(ad); print('düğme', ad, t, 'KIRMIZI' if t < ESIK else 'yeşil')
    # düğme olmayan yuvalar.json görselleri: kapıyı durdurmaz, düz olanlar görünür kalsın diye yazılır
    yuva = json.load(open(os.path.join(KOK, 'araclar', 'yuvalar.json'), encoding='utf-8'))
    for ad in yuva:
        if ad[0] == '_' or ad in DUGMELER: continue
        if ad in C.DUGME:
            t = yuz_tonu(ad); print('pano', ad, t, 'DÜZ' if t < ESIK else '')
        else:
            print('pano', ad, '- (plaka maskesi yok, ölçülmedi)')
    s = denetle(); print('düz yüz:', s or 'sorun yok'); sys.exit(1 if s else 0)
