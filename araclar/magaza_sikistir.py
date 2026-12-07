"""Mağaza paketi için www/assets görsellerini küçültür (depodaki asıllara dokunmaz).
- Harita arka planları (harita_*): ekranda setDisplaySize ile çizildiği için %75 boyuta indirilir.
- Diğer tüm webp: boyut aynı (kare tabloları bozulmasın), kalite 80'e yeniden kodlanır; kazanç yoksa asıl kalır.
Kullanım: python3 araclar/magaza_sikistir.py www/assets
"""
import os, sys, io
from PIL import Image
kok = sys.argv[1] if len(sys.argv) > 1 else "www/assets"
once = sonra = 0
for ad in sorted(os.listdir(kok)):
    if not ad.endswith(".webp"): continue
    yol = os.path.join(kok, ad); o = os.path.getsize(yol); once += o
    try:
        im = Image.open(yol)
        if getattr(im, "is_animated", False): sonra += o; continue
        im.load()
        if ad.startswith("harita_") and im.width >= 2000:
            im = im.resize((round(im.width * 0.75), round(im.height * 0.75)), Image.LANCZOS)
        b = io.BytesIO(); im.save(b, "WEBP", quality=80, method=6)
        if b.tell() < o * 0.95:
            open(yol, "wb").write(b.getvalue()); sonra += b.tell()
        else: sonra += o
    except Exception as e:
        print("atlandı", ad, e); sonra += o
print(f"assets: {once/1e6:.0f} MB -> {sonra/1e6:.0f} MB")
