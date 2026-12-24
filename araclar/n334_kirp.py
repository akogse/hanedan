# N334: her plakaya 2x kirpim montaji (taban resim, ince elips). python -X utf8 -E araclar/n334_kirp.py <h> [asset_adi] -> notlar/inceleme/n334/<h>_kirp.jpg
import sys, os, json, re
sys.dont_write_bytecode = True
import cv2, numpy as np
from PIL import Image
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')); h = sys.argv[1]
d = os.path.join(KO, 'teslim/tek', h + '_onhazirlik'); W = json.load(open(os.path.join(d, 'yuva_dunya.json')))
im = cv2.imread(os.path.join(d, '3_duzeltme_isaretli.png'))
base = cv2.cvtColor(np.array(Image.open(os.path.join(KO, 'assets', sys.argv[2] + '.webp') if len(sys.argv) > 2 else os.path.join(d, '1_sablon.png')).convert('RGB')), cv2.COLOR_RGB2BGR) if False else None
tiles = []
for i, (x, y) in enumerate(W):
    cx, cy = round(x * 2 / 3), round((y + 22 + 240) * 2 / 3)
    pad = cv2.copyMakeBorder(im, 120, 120, 150, 150, cv2.BORDER_CONSTANT, value=(0, 0, 0))
    c = pad[cy + 120 - 90:cy + 120 + 90, cx + 150 - 130:cx + 150 + 130]; c = cv2.resize(c, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)
    cv2.putText(c, 'G%d (%d,%d)' % (i + 1, x, y), (6, 24), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2); tiles.append(c)
while len(tiles) % 3: tiles.append(np.zeros_like(tiles[0]))
rows = [np.hstack(tiles[i:i + 3]) for i in range(0, len(tiles), 3)]
os.makedirs(os.path.join(KO, 'notlar/inceleme/n334'), exist_ok=True)
for k in range(0, len(rows), 2):
    cv2.imwrite(os.path.join(KO, 'notlar/inceleme/n334/%s_kirp%d.jpg' % (h, k // 2)), cv2.resize(np.vstack(rows[k:k + 2]), None, fx=0.6, fy=0.6, interpolation=cv2.INTER_AREA))
print(len(rows) // 2 + len(rows) % 2, 'dosya')
