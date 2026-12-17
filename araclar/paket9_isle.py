"""N89: Paket 9 kaynaklarını (paket9-gelen dalı) oyun dosyalarına çevirir.
kullanım: python -I araclar/paket9_isle.py KAYNAK_KLASOR assets
Magenta ayrıştırma: alfa karışım oranından, renk M=(255,0,255) katkısı çıkarılarak geri bulunur."""
import sys, os, json, math, site
sys.path.append(site.getusersitepackages())
import cv2, numpy as np
from PIL import Image

kay, cik = sys.argv[1], sys.argv[2]

def ayikla(rgb):
    p = rgb.astype(np.float32)
    m = np.minimum(p[..., 0], p[..., 2]) - p[..., 1]
    a = np.clip((225.0 - m) / (225.0 - 25.0), 0, 1)
    a[a < 0.04] = 0
    M = np.array([255.0, 0.0, 255.0])
    f = (p - (1 - a[..., None]) * M) / np.maximum(a[..., None], 0.05)
    f = np.clip(f, 0, 255)
    # kenar ve yarı saydam bölgede kalan pembe: r,b fazlası yeşile indirilir
    kenar = cv2.dilate((a < 0.5).astype(np.uint8), np.ones((9, 9), np.uint8)).astype(bool) | (a < 0.999)
    fazla = np.clip(np.minimum(f[..., 0], f[..., 2]) - f[..., 1], 0, None) * kenar
    f[..., 0] -= fazla
    f[..., 2] -= fazla
    f[a == 0] = 0
    return Image.fromarray(np.dstack([f, a * 255]).round().astype(np.uint8))

def kucult(im, w=None, h=None):
    if w is None:
        w = round(im.width * h / im.height)
    h = round(im.height * w / im.width)
    # ön çarpımlı küçültme: saydam piksellerin rengi kenara sızmaz
    return im.convert('RGBa').resize((w, h), Image.LANCZOS).convert('RGBA')

def kaydet(im, ad, q=92):
    im.save(os.path.join(cik, ad + '.webp'), 'WEBP', quality=q, method=6)
    print(ad, im.size, os.path.getsize(os.path.join(cik, ad + '.webp')) // 1024, 'KB')

RESIM = {'oneri_kurdele': (256, None), 'kimlik_metin_plakasi': (640, None), 'bildirim_muhru': (128, None),
         'ogretici_iz': (48, None), 'bilgi_balonu': (720, None), 'rozet_zemin_kirmizi': (384, None),
         'agac_ad_plakasi': (480, None), 'menu_ad_plakasi': (640, None), 'ors_cubugu': (1024, None),
         'ors_isaret': (None, 320), 'rehber_vurgu': (512, None), 'kilit_baslangic': (256, None)}
for ad, (w, h) in RESIM.items():
    im = ayikla(np.array(Image.open(os.path.join(kay, ad + '.png')).convert('RGB')))
    im = im.crop(im.getchannel('A').point(lambda v: 255 if v > 12 else 0).getbbox())
    kaydet(kucult(im, w, h), ad)

# aynı boy kalması gerekenler: ortak kırpma kutusu
for grup, w in ((['brf_takviye_karti', 'brf_takviye_karti_secili'], 384),
                (['takvim_gun_karti', 'takvim_gun_karti_bugun', 'takvim_gun_karti_yedinci'], 288)):
    ims = [ayikla(np.array(Image.open(os.path.join(kay, a + '.png')).convert('RGB'))) for a in grup]
    kutular = [i.getchannel('A').point(lambda v: 255 if v > 12 else 0).getbbox() for i in ims]
    k = (min(b[0] for b in kutular), min(b[1] for b in kutular), max(b[2] for b in kutular), max(b[3] for b in kutular))
    for a, i in zip(grup, ims):
        kaydet(kucult(i.crop(k), w), a)

# son sahne: 2532x1170 oranına üstten/alttan kırp
im = Image.open(os.path.join(kay, 'son_sahne.png')).convert('RGB')
yh = round(im.width * 1170 / 2532)
y0 = (im.height - yh) // 2
kaydet(im.crop((0, y0, im.width, y0 + yh)), 'son_sahne', 86)

def sonen(kareler):
    """Parçalar birlikte söner: her kare için TEK saydamlık bulunur (parça rengi magentaya karışmadan önceki
    karelerin ortalama magentalığıyla karşılaştırılarak), renk ona göre geri çıkarılır."""
    M = np.array([255.0, 0.0, 255.0])
    cik_, mf, k0 = [], None, None
    for f in kareler:
        p = f.astype(np.float32)
        m = np.minimum(p[..., 0], p[..., 2]) - p[..., 1]
        var = m < 243
        if var.sum() < 50:
            cik_.append(Image.new('RGBA', (f.shape[1], f.shape[0])))
            continue
        ic = cv2.erode(var.astype(np.uint8), np.ones((5, 5), np.uint8)).astype(bool)
        orta = float(np.median(m[ic if ic.sum() > 50 else var]))
        koyu = float(np.percentile(m[var], 10))
        k0 = koyu if k0 is None else k0
        if koyu < k0 + 18:
            mf = orta if mf is None else mf
            cik_.append(ayikla(f))
            continue
        g = float(np.clip((255 - orta) / (255 - mf), 0.03, 1))
        ortu = np.clip((255 - m) / max(255 - orta, 1) * 1.4 - 0.15, 0, 1)
        F = np.clip((p - (1 - g) * M) / g, 0, 255)
        fazla = np.clip(np.minimum(F[..., 0], F[..., 2]) - F[..., 1], 0, None)
        F[..., 0] -= fazla
        F[..., 2] -= fazla
        al = ortu * g
        F[al == 0] = 0
        cik_.append(Image.fromarray(np.dstack([F, al * 255]).round().astype(np.uint8)))
    return cik_

def video(ad, n, en, mod, bas=0):
    cap = cv2.VideoCapture(os.path.join(kay, ad + '.mp4'))
    tum = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        tum.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    tum = tum[bas:]
    sec = [tum[round(k * (len(tum) - 1) / (n - 1))] for k in range(n)]
    if mod == 'magenta':
        kare = sonen(sec) if ad == 'kilit_acilis' else [ayikla(f) for f in sec]
        dolu = np.max([np.array(k.getchannel('A')) for k in kare], axis=0) > 12
    else:
        # sıkıştırma gürültüsü ADD'de gri pus yapmasın: siyah tam 0
        kare = [Image.fromarray((np.clip(f.astype(np.float32) - 10, 0, 245) * (255 / 245)).astype(np.uint8)).convert('RGBA') for f in sec]
        dolu = np.max([np.array(k.convert('L')) for k in kare], axis=0) > 6
    ys, xs = np.where(dolu)
    k = (int(xs.min()), int(ys.min()), int(xs.max()) + 1, int(ys.max()) + 1)
    kare = [kucult(i.crop(k), en) for i in kare]
    w, h = kare[0].size
    sut = max(1, min(n, 2048 // w))
    s = Image.new('RGBA', (w * sut, h * math.ceil(n / sut)), (0, 0, 0, 0 if mod == 'magenta' else 255))
    for i, im in enumerate(kare):
        s.paste(im, ((i % sut) * w, (i // sut) * h))
    kaydet(s, 'efx_' + ad, 88)
    print('   frameWidth', w, 'frameHeight', h, 'frames', n)

video('kazanim_parilti', 16, 384, 'siyah')
video('seviye_atlama', 20, 384, 'siyah')
video('kilit_acilis', 20, 320, 'magenta')
video('vaka_yazildi', 24, 480, 'magenta', bas=14)

# sayfa çevirme: video kitapla bire bir (ilk/son kare = vakayiname_cerceve); yalnız sayfaların bölgesi kare olur
def sayfa(n=18, en=800):
    cap = cv2.VideoCapture(os.path.join(kay, 'sayfa_cevir.mp4'))
    tum = []
    while True:
        ok, f = cap.read()
        if not ok:
            break
        tum.append(cv2.cvtColor(f, cv2.COLOR_BGR2RGB))
    boy = round(923 * en / 1606)
    s = Image.new('RGB', (en * 5, boy * math.ceil(n / 5)))
    for k in range(n):
        f = tum[round(3 + k * (len(tum) - 7) / (n - 1))][35:958, 157:1763]
        s.paste(Image.fromarray(f).resize((en, boy), Image.LANCZOS), ((k % 5) * en, (k // 5) * boy))
    kaydet(s, 'efx_sayfa_cevir', 82)
    print('   frameWidth', en, 'frameHeight', boy, 'frames', n)

sayfa()
