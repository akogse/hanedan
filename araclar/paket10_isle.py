# N128: Paket 10 görsellerini magenta zeminden ayırır, kırpar, oyundaki ölçüye indirir.
# Kullanım: python araclar/paket10_isle.py <gelen_klasör>   (gelen dosyalar yalnız veri olarak okunur)
import os, sys
import numpy as np
from PIL import Image, ImageFilter
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GEL = sys.argv[1]

def ayir(yol):
    p = np.asarray(Image.open(yol).convert('RGB'), np.float32)
    r, g, b = p[..., 0], p[..., 1], p[..., 2]
    m = np.clip(np.minimum(r, b) - g, 0, 255)          # magentalık
    zemin = Image.fromarray(((m > 200) * 255).astype(np.uint8))
    yakin = np.asarray(zemin.filter(ImageFilter.MaxFilter(13))) > 0   # zemine 6 px yakın: kenar karışımı
    golge = m > 45                                       # yumuşak gölge (koyu magenta)
    bant = yakin | golge
    a = np.where(bant, np.clip((1 - m / 255 - 0.04) / 0.9, 0, 1), 1.0)
    mg = np.array([255, 0, 255], np.float32)
    on = np.where(a[..., None] > 0.02, (p - (1 - a[..., None]) * mg) / np.maximum(a[..., None], 0.02), 0)
    on = np.clip(on, 0, 255)
    fazla = np.where(bant, np.clip(np.minimum(on[..., 0], on[..., 2]) - on[..., 1], 0, 255), 0)   # pembe hale
    on[..., 0] -= fazla; on[..., 2] -= fazla
    a[a < 0.03] = 0
    return Image.fromarray(np.dstack([on, a * 255]).astype(np.uint8), 'RGBA')

def kirp(im, pay=0):
    k = im.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
    return im.crop((max(0, k[0] - pay), max(0, k[1] - pay), min(im.width, k[2] + pay), min(im.height, k[3] + pay)))

def kucult(im, w, h):
    # önceden çarpılmış saydamlıkla küçült: saydam piksellerin rengi kenara karışmasın
    return im.convert('RGBa').resize((w, h), Image.LANCZOS).convert('RGBA')

def boya(im, uzun):
    k = uzun / max(im.size)
    return kucult(im, max(1, round(im.width * k)), max(1, round(im.height * k)))

def yaz(im, ad):
    im.save(os.path.join(KOK, 'assets', ad + '.webp'), 'WEBP', quality=92, alpha_quality=100, method=6)
    print(ad, im.size)

def uc_dilim(im, w, h, uc):
    # uç süsleri orantılı kalır; yalnız orta parça daraltılır/genişletilir
    tam = kucult(im, round(im.width * h / im.height), h)
    s = Image.new('RGBA', (w, h))
    s.paste(tam.crop((0, 0, uc, h)), (0, 0)); s.paste(tam.crop((tam.width - uc, 0, tam.width, h)), (w - uc, 0))
    s.paste(kucult(tam.crop((uc, 0, tam.width - uc, h)), w - 2 * uc, h), (uc, 0))
    return s

def al(ad): return kirp(ayir(os.path.join(GEL, ad + '.png')))

for ad in ('dg_k_ana', 'dg_k_ikincil', 'dg_k_pasif', 'dg_k_tehlike'):
    s = uc_dilim(al(ad), 260, 87, 60)
    yaz(s, ad)
    s.save(os.path.join(KOK, 'araclar', 'kaynak_gorsel', 'plaka', ad + '.webp'), 'WEBP', lossless=True)
for ad, uzun in (('ikon_ok_sol', 160), ('ikon_ok_sag', 160), ('ikon_soru', 160), ('ikon_hilal_kizil', 160), ('ikon_hazine_kucuk', 96),
                 ('nokta_dolu', 64), ('nokta_bos', 64), ('muhur_bos', 192), ('alindi_muhru', 192), ('ogretici_iz', 64),
                 ('yetenek_dugum_bos', 200), ('yetenek_dugum_siradaki', 200), ('yetenek_dugum_dolu', 200),
                 ('yetenek_bag_bos', 192), ('yetenek_bag_dolu', 192)):
    yaz(boya(al(ad), uzun), ad)
y = al('ui_yazi_alani'); yaz(kucult(y, round(y.width * 128 / y.height), 128), 'ui_yazi_alani')
# logo: eskisiyle birebir aynı yer ve ölçek (1920x1080 tuval, aynı sınır kutusu)
eski = Image.open(os.path.join(KOK, 'assets', 'logo_seffaf.webp')).convert('RGBA')
if not os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'N128', 'logo_eski.webp')):
    os.makedirs(os.path.join(KOK, 'notlar', 'inceleme', 'N128'), exist_ok=True)
    eski.save(os.path.join(KOK, 'notlar', 'inceleme', 'N128', 'logo_eski.webp'), 'WEBP', quality=90)
kutu = eski.getchannel('A').point(lambda v: 255 if v > 20 else 0).getbbox()
yeni = al('logo_seffaf'); k = (kutu[2] - kutu[0]) / yeni.width
yeni = kucult(yeni, kutu[2] - kutu[0], round(yeni.height * k))
t = Image.new('RGBA', eski.size)
t.paste(yeni, (kutu[0], (kutu[1] + kutu[3] - yeni.height) // 2))
print('logo eski kutu', kutu, 'yeni', t.getbbox())
yaz(t, 'logo_seffaf')
