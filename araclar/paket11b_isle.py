"""N182 / paket 11b: gelen SAYDAM png'ler (kullanici izgarayi kesip son olcuye getirdi) -> oyun dosyalari. Kesim/anahtarlama YOK.
Kullanim: python -E -P araclar/paket11b_isle.py [ham_klasor=paket11b_gelen]
Cikti: assets/ui/<ad>.webp (yeni dosyalar); z_zafer_sancagi / z_yenilgi_sancagi / karsi_saldiri_karti ayni adla assets/ altinda DEGISIR.
Kurallar:
  - dugum_sancak ailesi tek cozunurluge (320x440) getirilir: kilitli/boss 160x220 gelmisti, ayni geometri -> 2x Lanczos.
  - gri maskeler (rodaj_*, vinyet_panel_ic, L) -> RGB gri (MUL karisim icin), kayipsiz.
  - menzil_halkasi: ton oyun anlamina (S5: kizil = tehlike) ters dustugu icin MENZIL_TON ile altina kaydirilir (renk eslemesi; cizim degil).
  - Kizil Ay kuleleri bu betikte degil: araclar/kizilay/hizala.py (saydam png'i dogrudan alir).
"""
import colorsys, os, sys
import numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAM = sys.argv[1] if len(sys.argv) > 1 else os.path.join(KOK, 'paket11b_gelen')
UI = os.path.join(KOK, 'assets', 'ui')
os.makedirs(UI, exist_ok=True)
# ad: (hedef klasor, kayipsiz mi, kalite)
YENI = {
    'plaka_kaynak_buyuk': 0, 'plaka_fiyat_uzun': 0, 'plaka_hap': 0,
    'cerceve9_altin_demir': 0, 'cerceve9_ahsap_pirinc': 0, 'cerceve9_tas_altin': 0, 'cerceve9_kadife_altin': 0,
    'rodaj_dikdortgen': 1, 'rodaj_daire': 1, 'rodaj_kemer': 1, 'golge_elips': 1, 'vinyet_perde': 1, 'vinyet_panel_ic': 1,
    'dugum_sancak': 0, 'dugum_sancak_kilitli': 0, 'dugum_sancak_boss': 0, 'giris_sancagi': 0,
    'rozet_daire_buyuk': 0, 'rozet_etiket_kizil': 0, 'ikon_kapat_x': 0, 'anahtar_dolgu_acik': 0, 'anahtar_dolgu_kapali': 0, 'geri_sayim_halkasi': 0,
    'menzil_halkasi': 1,
}
DEGISEN = ['z_zafer_sancagi', 'z_yenilgi_sancagi', 'karsi_saldiri_karti']   # assets/ altinda ayni ad


def ton_kaydir(im, hedef_derece):
    a = np.array(im.convert('RGBA')).astype(np.float32) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    mx, mn = np.maximum(np.maximum(r, g), b), np.minimum(np.minimum(r, g), b)
    d = mx - mn + 1e-9
    h = np.where(mx == r, ((g - b) / d) % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    s = np.where(mx > 0, (mx - mn) / np.maximum(mx, 1e-9), 0)
    ort = float((h * (a[..., 3] > .5) * s).sum() / max(1e-9, ((a[..., 3] > .5) * s).sum()))   # doygunluk agirlikli ortalama ton
    h2 = (h + (hedef_derece - ort)) % 360
    c = mx * s; x = c * (1 - np.abs((h2 / 60) % 2 - 1)); m = mx - c
    sect = (h2 // 60).astype(int) % 6
    rgb = np.zeros_like(a[..., :3])
    for k, (rr, gg, bb) in enumerate([(c, x, 0 * c), (x, c, 0 * c), (0 * c, c, x), (0 * c, x, c), (x, 0 * c, c), (c, 0 * c, x)]):
        mk = sect == k
        rgb[..., 0][mk], rgb[..., 1][mk], rgb[..., 2][mk] = (rr + m)[mk], (gg + m)[mk], (bb + m)[mk]
    o = np.concatenate([rgb, a[..., 3:]], -1)
    return Image.fromarray((np.clip(o, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA'), ort


def halka_esle(im, hedef_ton=35.0, hedef_doy=0.78, r0=0.74):
    """ikon_kapat_x: dis halka (r > r0, yumusak gecis) rozet ailesinin altin tonuna (ton ~35, doygunluk ~0.78) kaydirilir; ic X ve lacivert yuzey ayni kalir.
    Olcum (kapat_x halka: ton 27, doyg 0.61; rozet_daire_buyuk: 35 / 0.80; geri_sayim: 33 / 0.71): bakir-pembe kayma, renk eslemesi cizim degil."""
    a = np.array(im.convert('RGBA')).astype(np.float32) / 255
    H, W = a.shape[:2]
    yy, xx = np.mgrid[:H, :W]; r = np.hypot(xx - W / 2 + .5, yy - H / 2 + .5) / (W / 2)
    w = np.clip((r - r0) / 0.06, 0, 1)
    rgb = a[..., :3]
    mx, mn = rgb.max(-1), rgb.min(-1); d = mx - mn + 1e-9
    h = np.where(mx == rgb[..., 0], ((rgb[..., 1] - rgb[..., 2]) / d) % 6, np.where(mx == rgb[..., 1], (rgb[..., 2] - rgb[..., 0]) / d + 2, (rgb[..., 0] - rgb[..., 1]) / d + 4)) * 60
    sat = np.where(mx > 0, d / np.maximum(mx, 1e-9), 0)
    sicak = (h > 5) & (h < 60) & (sat > 0.35)   # yalniz altin/bakir pikseller (mavi elmaslar, gri celik dokunulmaz)
    k = w * sicak
    h2 = h + (hedef_ton - 27.4) * k
    s2 = np.clip(sat * (1 + (hedef_doy / 0.61 - 1) * k), 0, 1)
    c = mx * s2; x = c * (1 - np.abs((h2 / 60) % 2 - 1)); m = mx - c
    sect = (h2 // 60).astype(int) % 6
    out = np.zeros_like(rgb)
    for i, (rr, gg, bb) in enumerate([(c, x, 0 * c), (x, c, 0 * c), (0 * c, c, x), (0 * c, x, c), (x, 0 * c, c), (c, 0 * c, x)]):
        mk = sect == i
        out[..., 0][mk], out[..., 1][mk], out[..., 2][mk] = (rr + m)[mk], (gg + m)[mk], (bb + m)[mk]
    res = np.concatenate([out, a[..., 3:]], -1)
    return Image.fromarray((np.clip(res, 0, 1) * 255 + .5).astype(np.uint8), 'RGBA')


def kaydet(im, yol, kayipsiz):
    if kayipsiz: im.save(yol, 'WEBP', lossless=True, exact=True, method=6)
    else: im.save(yol, 'WEBP', quality=92, method=6, alpha_quality=100)
    return os.path.getsize(yol)


def calistir(menzil_ton=None):
    for ad, kayipsiz in YENI.items():
        im = Image.open(os.path.join(HAM, ad + '.png'))
        if im.mode == 'L': im = im.convert('RGB')
        else: im = im.convert('RGBA')
        if ad in ('dugum_sancak_kilitli', 'dugum_sancak_boss'): im = im.resize((320, 440), Image.LANCZOS)
        if ad == 'ikon_kapat_x': im = halka_esle(im)
        if ad == 'menzil_halkasi' and menzil_ton is not None:
            im, ort = ton_kaydir(im, menzil_ton); print('menzil_halkasi ton', round(ort), '->', menzil_ton)
        b = kaydet(im, os.path.join(UI, ad + '.webp'), kayipsiz)
        print(f'assets/ui/{ad}.webp {im.size[0]}x{im.size[1]} {b} bayt')
    for ad in DEGISEN:
        im = Image.open(os.path.join(HAM, ad + '.png')).convert('RGBA')
        if ad == 'karsi_saldiri_karti': im = im.resize((864, 1152), Image.LANCZOS)   # oyunda 300x400 birim (3x = 900 px): 1152x1536 GPU'da 7 MB, 864x1152 4 MB
        b = kaydet(im, os.path.join(KOK, 'assets', ad + '.webp'), 0)
        print(f'assets/{ad}.webp {im.size[0]}x{im.size[1]} {b} bayt')


if __name__ == '__main__':
    t = os.environ.get('MENZIL_TON', '40')   # KARAR (calisan): bakir-kizil ton S5 (kizil = tehlike) ile celisir -> altin (ton 40)
    calistir(float(t) if t else None)
