"""kenar_kontrol.py rgba.png cikti.jpg x y w h [olcek] : koyu+acik zeminde 1:1 kirpik, ve sacak olcumu"""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as ndi
p, o = sys.argv[1], sys.argv[2]
x, y, w, h = map(int, sys.argv[3:7]); k = int(sys.argv[7]) if len(sys.argv) > 7 else 3
im = Image.open(p).convert('RGBA')
a = np.array(im).astype(int)
al = a[..., 3] > 0
kenar = ndi.binary_dilation(~al, iterations=3) & al
mag = np.minimum(a[..., 0], a[..., 2]) - a[..., 1]
bad = kenar & (mag > 60) & (a[..., 0] > 150) & (a[..., 2] > 120)
print('kenar px', kenar.sum(), 'magenta-ish sacak px', bad.sum())
tiles = []
for bg in [(20, 18, 24), (235, 232, 225)]:
    c = im.crop((x, y, x + w, y + h)); b = Image.new('RGBA', c.size, bg + (255,)); b.alpha_composite(c)
    tiles.append(b.convert('RGB').resize((w * k, h * k), Image.NEAREST))
W = Image.new('RGB', (w * k * 2 + 10, h * k), (128, 128, 128)); W.paste(tiles[0], (0, 0)); W.paste(tiles[1], (w * k + 10, 0)); W.save(o, quality=88)
