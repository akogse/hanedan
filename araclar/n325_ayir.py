# N325/N326: avlu resmini (avlu_normal/gece/kis/firtina.png, 1536x1024 RGBA, sablon n325) oyunun iki katmanina cevirir: avlu_arka[_hava].webp = resmin tamami, avlu_on[_hava].webp = yalniz on sur.
# Resmin kendi pikselleri kullanilir (boyama yok); on sur maskesi inceleyenin n326/tak.py cizgisi: butun havalar ayni kalip, ayni maske. Sag giris diregi on katmanda YOK (kalenin kopru diregi var).
# python -X utf8 -E araclar/n325_ayir.py <resim.png> <cikti_dizin> <normal|gece|kis|firtina>
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageChops
from scipy.ndimage import binary_fill_holes, distance_transform_edt
W, H = 1536, 1024; OX, OY, KG = 262, 14, 912
HAT = [(497, 789), (530, 798), (585, 821), (650, 849), (680, 861), (710, 863), (740, 854), (770, 842), (830, 821), (903, 802), (903, 792), (928, 777), (953, 792), (953, 790), (970, 783), (1046, 764), (1046, 749), (1071, 737), (1097, 751), (1100, 737), (1115, 729), (1137, 691), (1160, 684), (1177, 663), (1175, 638), (1198, 624), (1224, 640), (1260, 640), (1260, 990), (497, 990)]
yol, cik, hava = sys.argv[1:4]; I = Image.open(yol); bul = []
if I.size != (W, H) or I.mode != 'RGBA': print('BULGU: 1536x1024 RGBA degil', I.size, I.mode); sys.exit(1)
al = np.asarray(I)[..., 3]; y, x = np.nonzero(al > 40)
if max(al[:8].max(), al[-8:].max(), al[:, :8].max(), al[:, -8:].max()) > 8: bul.append('kenar saydam degil')
kutu = (x.min(), y.min(), x.max(), y.max()); print('opak kutu', *kutu, '(avlu_normal 290 373 1238 949)', 'BB', [round(float(v), 4) for v in ((kutu[0] - OX) / KG, (kutu[1] - OY) / KG, (kutu[2] - OX) / KG, (kutu[3] - OY) / KG)])
if max(abs(a - b) for a, b in zip(kutu, (290, 373, 1238, 949))) > 12: bul.append('avlu kalibi avlu_normal ile ortusmuyor (>12 px): ayni maske kullanilamaz')
# N334 (goz H5): sag-alt cim etegi 14 pikselde saydamlasir (yalniz alfa, renk ayni); surun taslarina ve sol/ust kenara dokunmaz
D = np.clip(distance_transform_edt(binary_fill_holes(al > 40)) / 14, 0, 1); D = D * D * (3 - 2 * D); GX, GY = np.meshgrid(np.arange(W), np.arange(H))
ETEK = np.clip((GY - (1000 - .62 * (GX - 700))) / 60, 0, 1) * np.clip((GX - 740) / 80, 0, 1); I.putalpha(Image.fromarray((al * (1 - ETEK * (1 - D))).round().astype(np.uint8)))
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).polygon([(a * 4, b * 4) for a, b in HAT], fill=255); m = m.resize((W, H), Image.LANCZOS)
on = I.copy(); on.putalpha(ImageChops.multiply(I.getchannel('A'), m)); s = '' if hava == 'normal' else '_' + hava
# sol dis direk (avlu_dir): direk silueti EKSI kalenin kopru diregi + korkulugu (onlar direk onunde). Karda basligin ustunde kar kubbesi var.
UST = [(327, 670), (327, 665), (340, 650), (347, 647), (358, 647), (371, 655), (380, 665), (381, 671)] if hava == 'kis' else [(353.5, 652.5)]
DIR = [(316.5, 677)] + UST + [(390.5, 677), (390.5, 688.5), (384, 691), (383, 740), (385.5, 742), (387, 762), (355, 770), (315, 757), (315, 742), (321, 738), (321, 692), (316.5, 688)]
KOPRU = [(296, 790), (307, 773), (328.5, 758), (349, 773), (349, 780), (379, 759), (379, 749), (392, 743), (404, 749), (404, 900), (296, 900)]
m = Image.new('L', (W * 4, H * 4), 0); dr = ImageDraw.Draw(m)
for q, c in ((DIR, 255), (KOPRU, 0)): dr.polygon([(a * 4, b * 4) for a, b in q], fill=c)
m = m.resize((W, H), Image.LANCZOS); drk = I.copy(); drk.putalpha(ImageChops.multiply(I.getchannel('A'), m))
KUTU = {'avlu_dir': (308, 640, 88, 136), 'avlu_arka': (284, 368, 960, 588), 'avlu_on': (492, 620, 752, 332)}   # oyun.js AVLUTAKIM.kutu ile ayni: yalniz dolu parca (4'un kati)
for ad, r in (('avlu_arka', I), ('avlu_on', on), ('avlu_dir', drk)):
    x, y, w, h = KUTU[ad]; d = np.asarray(r)[..., 3].copy(); d[y:y + h, x:x + w] = 0
    if d.max() > 8: bul.append(ad + ': dolu piksel kutu disinda kaliyor')
    p = os.path.join(cik, ad + s + '.webp'); q = r.crop((x, y, x + w, y + h)); q.save(p, 'WEBP', **({'lossless': True} if ad == 'avlu_dir' else {'quality': 90}), method=6)
    A, B = (np.asarray(z).astype(float) for z in (q, Image.open(p).convert('RGBA'))); f = A[..., 3] > 40; psnr = 10 * np.log10(255 ** 2 / ((A[f][:, :3] - B[f][:, :3]) ** 2).mean() + 1e-9); print(ad + s, '%dx%d' % (w, h), '%d KB' % (os.path.getsize(p) // 1024), 'PSNR %.1f' % psnr)
    if psnr < 32: bul.append(ad + ': PSNR < 32')
for b in bul: print('BULGU', b)
sys.exit(1 if bul else 0)
