# N328: h10d'de surun ONUNDE duran savas sancagi (direk + kiris + bayrak + soldaki mizrak ucu) avlu takiminin on katmaninin altinda kalmasin: resmin KENDI pikselleri kesilir (boyama yok, onsur ile ayni yontem).
# python -X utf8 -E araclar/n328_sancak.py <h10d_E_resmi.webp> <cikti.webp>   -> dunya kutusunu yazar
import sys
from PIL import Image, ImageDraw
I = Image.open(sys.argv[1]).convert('RGB'); z = I.width / 3678.75; X, Y, X1, Y1 = 2080, 624, 2340, 896
# noktalar: (2080,600) koseli, 4 px = 1 dunya birimi buyutmede okundu
P = [[(482, 116), (506, 240), (490, 262), (462, 345), (430, 420), (330, 960), (290, 1160), (250, 1160), (300, 930), (358, 610), (392, 430), (420, 340), (432, 280), (418, 215)],
     [(303, 372), (340, 346), (420, 346), (600, 344), (770, 352), (800, 338), (812, 356), (868, 356), (862, 318), (884, 290), (898, 230), (916, 288), (938, 296), (918, 318), (924, 350), (985, 362), (1020, 390), (960, 418), (908, 404), (890, 518), (878, 404), (806, 404), (790, 460), (735, 420), (470, 418), (430, 412), (345, 416), (303, 400)],
     [(440, 410), (740, 410), (800, 440), (790, 520), (725, 1050), (690, 1160), (660, 1160), (690, 1040), (672, 940), (560, 1090), (490, 1170), (425, 1050), (362, 940), (440, 440)]]
s = 4; m = Image.new('L', (int((X1 - X) * z * s), int((Y1 - Y) * z * s)), 0); d = ImageDraw.Draw(m)
for p in P: d.polygon([((a / 4 + 2080 - X) * z * s, (b / 4 + 600 - Y) * z * s) for a, b in p], fill=255)
q = I.crop((round((X + 687.375) * z), round((Y + 698.25) * z), round((X1 + 687.375) * z), round((Y1 + 698.25) * z))).convert('RGBA'); q.putalpha(m.resize(q.size, Image.LANCZOS)); q.save(sys.argv[2], 'WEBP', quality=92, method=6)
print({'img': 'tablo_stage10_donus_sancak', 'x': X, 'y': Y, 'w': X1 - X, 'h': Y1 - Y}, q.size)
