# Yatay 3 parçaya uygun düğme görselleri: mevcut sanattan orta süsü (taç, mücevher) atılmış sürüm.
# Sonuç: 600 px genişlik, iki uç 250 px sabit, orta 100 px esner.  Kullanım: python araclar/dugme_ince.py
import numpy as np
from PIL import Image, ImageEnhance, ImageOps

def ince(ad, x_orta, ust, alt):
    im = Image.open(f'assets/{ad}.webp').convert('RGBA').crop((0, ust, 1024, alt))
    H = alt - ust
    o = Image.new('RGBA', (600, H))
    o.paste(im.crop((0, 0, 250, H)), (0, 0))
    # orta: dokulu gerçek bir şerit; renk farkı iki uca doğru dağıtılır (dikiş izi ve çizgilenme olmaz)
    m = np.asarray(im.crop((x_orta[0], 0, x_orta[1], H)).resize((100, H), Image.LANCZOS), dtype=np.float32)
    k = np.asarray(im, dtype=np.float32)
    d0 = k[:, 246:250].mean(1) - m[:, :4].mean(1)
    d1 = k[:, 774:778].mean(1) - m[:, -4:].mean(1)
    t = np.linspace(0, 1, 100)[None, :, None]
    m = np.clip(m + d0[:, None, :] * (1 - t) + d1[:, None, :] * t, 0, 255)
    o.paste(Image.fromarray(m.astype(np.uint8), 'RGBA'), (250, 0))
    o.paste(im.crop((774, 0, 1024, H)), (350, 0))
    return o

ana = ince('dugme_ana', (300, 500), 0, 248)
iki = ince('dugme_ikincil', (292, 332), 50, 300)
teh = ince('dugme_tehlike', (260, 420), 30, 285)
gri = ImageOps.grayscale(iki).convert('RGB')
gri = ImageEnhance.Brightness(gri).enhance(0.62).convert('RGBA')
gri.putalpha(iki.getchannel('A'))
for n, o in [('dg_ana', ana), ('dg_ikincil', iki), ('dg_tehlike', teh), ('dg_pasif', gri)]:
    o.save(f'assets/{n}.webp', quality=92, method=6)
    print(n, o.size)

# küçük düğmeler: z_fiyat_plakasi (sade altın çerçeve); iç zemin rengi varyanta göre boyanır
k = np.asarray(Image.open('assets/z_fiyat_plakasi.webp').convert('RGBA'), dtype=np.float32)
ic = (k[..., 2] > k[..., 0] + 15) & (k[..., 0] < 90)
isik = k[..., :3].mean(2)
def boya(renk):
    o = k.copy()
    o[..., :3][ic] = np.clip(np.array(renk, np.float32) * (isik[ic] / max(1.0, isik[ic].mean()))[:, None], 0, 255)
    return Image.fromarray(o.astype(np.uint8), 'RGBA')
ikk = Image.fromarray(k.astype(np.uint8), 'RGBA')
kg = ImageEnhance.Brightness(ImageOps.grayscale(ikk).convert('RGB')).enhance(0.6).convert('RGBA')
kg.putalpha(ikk.getchannel('A'))
for n, o in [('dg_k_ana', boya((26, 64, 170))), ('dg_k_ikincil', ikk), ('dg_k_tehlike', boya((128, 20, 20))), ('dg_k_pasif', kg)]:
    o.save(f'assets/{n}.webp', quality=92, method=6)
