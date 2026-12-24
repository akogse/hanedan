# N121: her düğme görselinin iç plakasını ölçer ve camı o biçime göre üretir (assets/cam/<ad>.webp, görselle aynı boy).
# Plaka dışına taşma / köşede açıkta plaka olmaz: camın kenarı plaka sınırının kendisinden hesaplanır.
# Kaynak sanat: araclar/kaynak_gorsel/cam_bombeli_seffaf.png (inceleyen onaylı). Kullanım: python araclar/cam_uret.py [--maske çıktı.png]
import os, sys
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as nd
from scipy.spatial import ConvexHull
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# ad: (renk toleransı, biçim) — biçim: 'z' dışbükey düğme plakası · 'd' disk · 'p' pencere iç paneli (süslemeler hariç)
DUGME = {'dg_ana': (105, 'z'), 'dg_ikincil': (48, 'z'), 'dg_tehlike': (90, 'z'), 'dg_pasif': (34, 'z'),
         'dg_k_ana': (60, 'z'), 'dg_k_ikincil': (30, 'z'), 'dg_k_tehlike': (55, 'z'), 'dg_k_pasif': (16, 'z'),
         'dugme_ana': (75, 'z'), 'dugme_ikincil': (66, 'z'), 'dugme_tehlike': (90, 'z'), 'brf_dugme_savas': (60, 'z'),
         'dugme_yuvarlak': (90, 'd'), 'ui_dugme_yuvarlak': (40, 'd'), 'dugme_kapat': (0, 'd'),
         'konusma_kutusu': (42, 'p'), 'bilgi_balonu': (48, 'p'), 'ui_bilgi_karti': (26, 'p'), 'ipucu_balonu': (60, 'z'),
         'ui_ipucu_seridi': (30, 'z'), 'yuk_ipucu_panel': (30, 'p'),
         # N122: yazı/rakam taşıyan diğer lacivert mine-kadife plakalar (altın, ahşap, parşömen kapsam dışı)
         'hud_kaynak_plakasi': (48, 'z'), 'z_fiyat_plakasi': (30, 'z'), 'menu_ad_plakasi': (34, 'p'), 'kimlik_metin_plakasi': (30, 'p'),
         'paket_karti': (30, 'p'), 'paket_karti_populer': (30, 'p'), 'z_odul_karti': (30, 'p'), 'kh_kart': (30, 'p'), 'panel_kucuk': (60, 'p')}
# plaka görselin ortasında değilse tohum noktaları (oran)
MERKEZ = {'hud_kaynak_plakasi': [(0.62, 0.50)], 'menu_ad_plakasi': [(0.45, 0.40), (0.45, 0.80)], 'kimlik_metin_plakasi': [(0.5, 0.70)],
          'paket_karti': [(0.5, 0.855)], 'paket_karti_populer': [(0.5, 0.855)], 'z_odul_karti': [(0.5, 0.855)], 'kh_kart': [(0.5, 0.80)]}
# 9 parçalı görsellerde sol dilim genişliği (px): parlama bu dilimde kalır, esneyen ortaya taşmaz
DILIM = {'dg_ana': 250, 'dg_ikincil': 250, 'dg_tehlike': 250, 'dg_pasif': 250, 'dg_k_ana': 60, 'dg_k_ikincil': 60,
         'dg_k_tehlike': 60, 'dg_k_pasif': 60, 'bilgi_balonu': 70, 'konusma_kutusu': 330,
         'z_fiyat_plakasi': 40, 'panel_kucuk': 220}
# yuvarlaklar ekranda ~100-200 px: 512'ye indirilir (KTX2 yerine webp açılınca bellek artmasın)
BOY_SINIRI = {'dugme_yuvarlak': 512, 'dugme_kapat': 512}
# N124: görselin oyun birimi başına doku pikseli. Kenar ışığı ve parlama EKRAN boyuna göre çizilir;
# doku küçültülerek gösterilse de incelip kaybolmaz.
PPU = {'dg_ana': 2.8, 'dg_ikincil': 2.8, 'dg_tehlike': 2.8, 'dg_pasif': 2.8, 'dugme_ana': 2.8, 'dugme_ikincil': 3.0, 'dugme_tehlike': 3.0,
       'brf_dugme_savas': 2.7, 'dugme_yuvarlak': 8.0, 'ui_dugme_yuvarlak': 2.4, 'dugme_kapat': 9.0, 'hud_kaynak_plakasi': 3.0,
       'paket_karti': 1.8, 'paket_karti_populer': 1.8, 'z_odul_karti': 1.5, 'kh_kart': 1.4, 'panel_kucuk': 2.0,
       'menu_ad_plakasi': 1.4, 'kimlik_metin_plakasi': 1.3, 'ipucu_balonu': 2.0, 'yuk_ipucu_panel': 1.4}
ASIL = os.path.join(KOK, 'araclar', 'kaynak_gorsel', 'plaka')
CAM = os.path.join(KOK, 'araclar', 'kaynak_gorsel', 'cam_bombeli_seffaf.png')

def asil(ad):
    """Camsız asıl görsel (ilk çalıştırmada assets'ten kopyalanır; üretim hep bundan yapılır)."""
    y = os.path.join(ASIL, ad + '.webp')
    if not os.path.exists(y):
        os.makedirs(ASIL, exist_ok=True)
        with open(os.path.join(KOK, 'assets', ad + '.webp'), 'rb') as a, open(y, 'wb') as b: b.write(a.read())
    return Image.open(y).convert('RGBA')

def plaka(ad):
    tol, bicim = DUGME[ad]
    im = np.asarray(asil(ad)).astype(float)
    h, w = im.shape[:2]
    if ad == 'dugme_kapat':  # plaka yok (kılıçlı madalyon): iç dairenin tamamı
        yy, xx = np.mgrid[0:h, 0:w]
        return (xx - w * 0.5) ** 2 + (yy - h * 0.51) ** 2 <= (w * 0.315) ** 2
    cy, cx = h // 2, w // 2
    if ad == 'konusma_kutusu': cx = int(w * 0.62)
    if ad == 'ui_bilgi_karti': cx = int(w * 0.65)
    if ad == 'dugme_yuvarlak': cy = int(h * 0.50)
    if ad == 'brf_dugme_savas': cy = int(h * 0.52)
    rgb = nd.gaussian_filter(im[..., :3], (1.2, 1.2, 0))
    def bolge(cx, cy):
        orta = rgb[max(0, cy - h // 24):cy + h // 24 + 1, cx - w // 12:cx + w // 12].reshape(-1, 3)
        ref = np.median(orta, axis=0)
        m = (np.sqrt(((rgb - ref) ** 2).sum(axis=2)) < tol) & (im[..., 3] > 200)
        m = nd.binary_opening(m, iterations=k)
        et, _ = nd.label(m)
        degerler = et[max(0, cy - h // 24):cy + h // 24 + 1, cx - w // 12:cx + w // 12]
        degerler = degerler[degerler > 0]
        m = et == np.bincount(degerler).argmax()
        return nd.binary_fill_holes(nd.binary_closing(m, iterations=k * 2))
    k = max(2, h // 80) if h > 120 else 1
    noktalar = [(int(w * a), int(h * b)) for a, b in MERKEZ[ad]] if ad in MERKEZ else [(cx, cy)]
    m = np.zeros((h, w), bool)
    for nx, ny in noktalar: m |= bolge(nx, ny)
    ys, xs = np.nonzero(m)
    if bicim == 'p':  # iç panel: süsleri izleyen dalgalı kenar "yırtık" görünür; panelin düz kenarlarından temiz yuvarlak dikdörtgen
        ys, xs = np.nonzero(m)
        satir = [np.nonzero(m[y])[0] for y in range(ys.min(), ys.max() + 1)]
        sutun = [np.nonzero(m[:, x])[0] for x in range(xs.min(), xs.max() + 1)]
        x0, x1 = np.percentile([n[0] for n in satir if len(n)], 60), np.percentile([n[-1] for n in satir if len(n)], 40)
        y0, y1 = np.percentile([n[0] for n in sutun if len(n)], 60), np.percentile([n[-1] for n in sutun if len(n)], 40)
        t = Image.new('1', (w, h), 0)
        ImageDraw.Draw(t).rounded_rectangle([x0, y0, x1, y1], radius=(y1 - y0) * 0.14, fill=1)
        return np.asarray(t).copy()
    if bicim == 'd':  # disk: alana eşit daire (parlama/doku delikleri biçimi bozmasın)
        r = (xs.max() - xs.min() + ys.max() - ys.min()) / 4
        ox, oy = (xs.max() + xs.min()) / 2, (ys.max() + ys.min()) / 2
        yy, xx = np.mgrid[0:h, 0:w]
        return (xx - ox) ** 2 + (yy - oy) ** 2 <= r * r
    # plakalar dışbükey ve sol-sağ simetrik: dışbükey zarf, parlama deliklerini ve doku pürüzünü kapatır
    orta_x = (xs.min() + xs.max()) / 2
    nokta = np.column_stack([xs, ys]).astype(float)
    ayna = nokta.copy(); ayna[:, 0] = 2 * orta_x - ayna[:, 0]
    nokta = np.vstack([nokta, ayna])
    zarf = nokta[ConvexHull(nokta).vertices]
    t = Image.new('1', (w, h), 0)
    ImageDraw.Draw(t).polygon([tuple(p) for p in zarf], fill=1, outline=1)
    return np.asarray(t).copy()

def cam_katmani(ad, m):
    """Plaka maskesinin biçiminde cam: kenar profili cam sanatının dört kenarından, yöne göre karıştırılır."""
    cam = np.asarray(Image.open(CAM).convert('RGBA')).astype(float) / 255
    cam[..., :3] *= cam[..., 3:]
    h, w = m.shape
    ys, xs = np.nonzero(m)
    ph = ys.max() - ys.min() + 1
    k = PPU.get(ad, 1.1) * (0.62 if DUGME[ad][1] != 'p' else 0.45)
    k = max(0.2, min(k, ph / 70))  # kenar, plakanın yarısını geçmesin
    dolgu = np.pad(m, 1)
    d, (iy, ix) = nd.distance_transform_edt(dolgu, return_indices=True)
    yy, xx = np.mgrid[0:h + 2, 0:w + 2]
    ny, nx = (iy - yy).astype(float), (ix - xx).astype(float)
    ny, nx = nd.gaussian_filter(ny * dolgu, k * 6 + 1), nd.gaussian_filter(nx * dolgu, k * 6 + 1)
    boy = np.hypot(nx, ny) + 1e-6
    nx, ny = (nx / boy)[1:-1, 1:-1], (ny / boy)[1:-1, 1:-1]
    d = d[1:-1, 1:-1]
    t = np.clip((d - 0.5) / k, 0, 40)
    mx, my = cam.shape[1] // 2, cam.shape[0] // 2
    ix_, profil = np.arange(cam.shape[1]), np.zeros((h, w, 4))
    for agirlik, p in ((np.maximum(0, -ny) ** 2, cam[:48, mx]), (np.maximum(0, ny) ** 2, cam[::-1][:48, mx]),
                       (np.maximum(0, -nx) ** 2, cam[my, :48]), (np.maximum(0, nx) ** 2, cam[my, ::-1][:48])):
        for c in range(4):
            profil[..., c] += agirlik * np.interp(t, np.arange(48), p[:, c])
    profil *= np.clip((40 - t) / 8, 0, 1)[..., None]
    profil = np.clip(profil * 1.35, 0, 1)
    profil[~m] = 0
    # sol üst parlama: sabit boy, köşe diliminde; kenar çizgisinden içeride
    x0, y0 = xs.min(), ys.min()
    par = np.asarray(Image.open(CAM).convert('RGBA').crop((30, 14, 340, 80))).astype(float) / 255
    gen = min(310 * k, (xs.max() - xs.min()) * 0.45)
    if ad in DILIM: gen = min(gen, max(8, DILIM[ad] - x0 - 2))
    gw, gh = max(2, int(gen)), max(2, int(min(66 * k, ph * 0.3, gen * 0.3)))
    par = np.asarray(Image.fromarray((par * 255).astype(np.uint8)).resize((gw, gh), Image.LANCZOS)).astype(float) / 255
    par[..., :3] *= par[..., 3:]
    kat = np.zeros((h, w, 4))
    if DUGME[ad][1] == 'd':  # disk: parlama sol üstte, 40 derece eğik
        r = (xs.max() - xs.min()) / 2
        egik = Image.fromarray((par * 255).astype(np.uint8), 'RGBa').resize((int(r * 1.0), max(2, int(r * 0.22))), Image.LANCZOS).rotate(40, expand=True, resample=Image.BICUBIC)
        g = np.asarray(egik).astype(float) / 255
        px, py = int((x0 + xs.max()) / 2 - r * 0.50 - g.shape[1] / 2), int((y0 + ys.max()) / 2 - r * 0.50 - g.shape[0] / 2)
    else:
        g, px, py = par, x0 + int(14 * k), y0 + int(6 * k)
    px, py = max(0, px), max(0, py)
    gh, gw = min(g.shape[0], h - py), min(g.shape[1], w - px)
    kat[py:py + gh, px:px + gw] = g[:gh, :gw]
    kat[~nd.binary_erosion(m)] = 0
    sonuc = kat + profil * (1 - kat[..., 3:])
    if ad.endswith('pasif'): sonuc *= 0.45
    if DUGME[ad][1] == 'p': sonuc *= 0.8  # geniş panelde yazıyla yarışmasın
    return sonuc

def bindir(im, kat):
    a = np.asarray(im).astype(float) / 255
    rgb = kat[..., :3] + a[..., :3] * (1 - kat[..., 3:])
    return Image.fromarray((np.dstack([rgb, a[..., 3]]).clip(0, 1) * 255).round().astype(np.uint8), 'RGBA')

def ic_bosalt(son, asil_im):
    """Pencere çerçevesinin mavi iç paneli saydam yapılır: zemin (brf_zemin) çerçevenin ALTINA çizilir,
    köşelerde mavi kare yama kalmaz. Süslemeler ve iki altın çizgi arasındaki mavi bant korunur."""
    a = np.asarray(asil_im).astype(int)
    mavi = (a[..., 3] > 200) & (a[..., 2] > a[..., 0] + 25) & (a[..., 2] >= a[..., 1] - 12)
    et, _ = nd.label(mavi)
    ic = nd.binary_dilation(et == et[a.shape[0] // 2, a.shape[1] // 2], np.ones((3, 3)), iterations=2)
    kalan = 1 - nd.gaussian_filter(ic.astype(float), 0.8)
    c = np.asarray(son).copy()
    c[..., 3] = (c[..., 3] * kalan).round().astype(np.uint8)
    return Image.fromarray(c, 'RGBA')

def uret(ad):
    im = asil(ad)
    kat = cam_katmani(ad, plaka(ad))
    son = bindir(im, kat)
    if ad == 'panel_kucuk': son = ic_bosalt(son, im)
    for alt in ('', 'k'):
        yol = os.path.join(KOK, 'assets', alt, ad + '.webp')
        if alt and not os.path.exists(yol): continue
        c = son
        if alt: c = son.resize(Image.open(yol).size, Image.LANCZOS)
        if ad in BOY_SINIRI and max(c.size) > BOY_SINIRI[ad]:
            c = c.resize(tuple(round(v * BOY_SINIRI[ad] / max(c.size)) for v in c.size), Image.LANCZOS)
        c.save(yol, quality=92, method=6, exact=True)

def denetle():
    """'Cam oturması': plaka sınır pikselleri camsız kalmamalı ve cam plaka dışına taşmamalı. Sorun listesi döner."""
    sorun = []
    for ad in DUGME:
        m = plaka(ad)
        kat = cam_katmani(ad, m)
        sinir = m & ~nd.binary_erosion(m, iterations=2)
        acik = int((sinir & (kat[..., 3] < 0.02)).sum())
        tasan = int((~m & (kat[..., 3] > 0.02)).sum())
        if acik > sinir.sum() * 0.01 or tasan: sorun.append((ad, 'camsız sınır pikseli', acik, 'taşan', tasan))
        yayinda = Image.open(os.path.join(KOK, 'assets', ad + '.webp')).convert('RGBA')
        beklenen = bindir(asil(ad), kat).resize(yayinda.size, Image.LANCZOS)
        fark = np.abs(np.asarray(yayinda).astype(int) - np.asarray(beklenen).astype(int))[np.asarray(yayinda)[..., 3] > 200].mean()
        if fark > 6: sorun.append((ad, 'yayındaki görselde cam yok/eski', round(float(fark), 1)))
    return sorun

if __name__ == '__main__':
    if '--maske' in sys.argv:
        c = Image.new('RGB', (1500, 2100), (90, 90, 90))
        for i, a in enumerate(DUGME):
            im = asil(a); m = plaka(a)
            boya = np.asarray(im).copy(); boya[m, :3] = (boya[m, :3] * 0.4 + np.array([0, 255, 0]) * 0.6).astype(np.uint8)
            t = Image.fromarray(boya); t.thumbnail((480, 290)); c.paste(t, ((i % 3) * 500 + 10, (i // 3) * 300 + 5), t)
        c.save(sys.argv[sys.argv.index('--maske') + 1])
    elif '--denetle' in sys.argv:
        s = denetle(); print('cam oturması:', s or 'sorun yok'); sys.exit(1 if s else 0)
    else:
        for a in DUGME: uret(a); print('cam', a)
