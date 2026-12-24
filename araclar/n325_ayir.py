# N325/N326: avlu resmini (avlu_normal/gece/kis/firtina.png, 1536x1024 RGBA, sablon n325) oyunun iki katmanina cevirir: avlu_arka[_hava].webp = resmin tamami, avlu_on[_hava].webp = yalniz on sur.
# Resmin kendi pikselleri kullanilir (boyama yok); on sur maskesi inceleyenin n326/tak.py cizgisi: butun havalar ayni kalip, ayni maske. Sag giris diregi on katmanda YOK (kalenin kopru diregi var).
# python -X utf8 -E araclar/n325_ayir.py <resim.png> <cikti_dizin> <normal|gece|kis|firtina>
import sys, os
import numpy as np
from PIL import Image, ImageDraw, ImageChops
W, H = 1536, 1024; OX, OY, KG = 262, 14, 912
HAT = [(497, 789), (530, 798), (585, 821), (650, 849), (680, 861), (710, 863), (740, 854), (770, 842), (830, 821), (903, 802), (903, 792), (928, 777), (953, 792), (953, 790), (970, 783), (1046, 764), (1046, 749), (1071, 737), (1097, 751), (1100, 737), (1115, 729), (1137, 691), (1160, 684), (1177, 663), (1175, 638), (1198, 624), (1224, 640), (1260, 640), (1260, 990), (497, 990)]
yol, cik, hava = sys.argv[1:4]; I = Image.open(yol); bul = []
if I.size != (W, H) or I.mode != 'RGBA': print('BULGU: 1536x1024 RGBA degil', I.size, I.mode); sys.exit(1)
al = np.asarray(I)[..., 3]; y, x = np.nonzero(al > 40)
if max(al[:8].max(), al[-8:].max(), al[:, :8].max(), al[:, -8:].max()) > 8: bul.append('kenar saydam degil')
kutu = (x.min(), y.min(), x.max(), y.max()); print('opak kutu', *kutu, '(avlu_normal 290 373 1238 949)', 'BB', [round(float(v), 4) for v in ((kutu[0] - OX) / KG, (kutu[1] - OY) / KG, (kutu[2] - OX) / KG, (kutu[3] - OY) / KG)])
if max(abs(a - b) for a, b in zip(kutu, (290, 373, 1238, 949))) > 12: bul.append('avlu kalibi avlu_normal ile ortusmuyor (>12 px): ayni maske kullanilamaz')
m = Image.new('L', (W * 4, H * 4), 0); ImageDraw.Draw(m).polygon([(a * 4, b * 4) for a, b in HAT], fill=255); m = m.resize((W, H), Image.LANCZOS)
on = I.copy(); on.putalpha(ImageChops.multiply(I.getchannel('A'), m)); s = '' if hava == 'normal' else '_' + hava
for ad, r in (('avlu_arka', I), ('avlu_on', on)): r.save(os.path.join(cik, ad + s + '.webp'), 'WEBP', quality=92, method=6)
for b in bul: print('BULGU', b)
sys.exit(1 if bul else 0)
