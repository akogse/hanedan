import sys, os, json, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from anahtar import anahtarla
HAM, ALFA, CIKTI = sys.argv[1:4]
MAXK = {'sancak_kizilay': 512, 'arma_kizilay': 384, 'zafer_tepelik_kizilay': 512}
for ad, mk in MAXK.items():
    raw = anahtarla(np.array(Image.open(os.path.join(HAM, ad + '.png')).convert('RGB')))
    Image.fromarray(raw).save(os.path.join(ALFA, ad + '.png'))
    ys, xs = np.nonzero(raw[..., 3] > 0)
    c = Image.fromarray(raw[ys.min():ys.max() + 1, xs.min():xs.max() + 1], 'RGBA')
    k = min(1, mk / max(c.size)); c = c.resize((round(c.width * k), round(c.height * k)), Image.LANCZOS)
    c.save(os.path.join(CIKTI, ad + '.webp'), quality=88, method=6)
    print(ad, c.size)
v = Image.open(os.path.join(HAM, 'vitrin_kizilay.png')).convert('RGB')
v = v.resize((1024, round(1024 * v.height / v.width)), Image.LANCZOS)
v.save(os.path.join(CIKTI, 'vitrin_kizilay.webp'), quality=84, method=6); print('vitrin', v.size)
