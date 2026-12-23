"""N282 (4): gelen/ SON ONAYLI resim <-> oyundaki TABLO img (assets) SIFT karsilastirmasi -> notlar/inceleme/e_paketi_v2/onayli_bagli_degil.md.
Bagli: eslesme orani >= %90 (E genisletilmis ise onayli resim dokunun ICINDE: olcek 1, kayma = pad). Bagli degil: oran dusuk."""
import os, sys, re, json, glob
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_sablon_kok as K
KOK = K.KOK; s = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()
def tablo_img(key):
    i = s.index('\n  harita_%s: {' % key); m = re.search(r'\n    img: "([^"]+)"', s[i:i + 600]); return m.group(1) if m else None
def asset(img, key):
    p = os.path.join(KOK, 'assets', img + '.webp')
    if os.path.exists(p): return Image.open(p).convert('RGB')
    gj = os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json')
    if os.path.exists(gj):
        js = json.load(open(gj, encoding='utf-8'))
        if js.get('parcalar'):
            ps = [Image.open(os.path.join(KOK, 'assets', q['img'] + '.webp')).convert('RGB') for q in js['parcalar']]
            W = sum(x.width for x in ps); out = Image.new('RGB', (W, ps[0].height)); x = 0
            for q in ps: out.paste(q, (x, 0)); x += q.width
            return out
    return None
anahtarlar = sorted(set('stage%d_%s' % (int(m.group(1)), m.group(2)) for f in os.listdir(K.GELEN) for m in [re.match(r'harita(\d+)_(tam|donus)(?:_v\d+)?\.png$', f)] if m), key=lambda k: (int(re.search(r'\d+', k).group()), k))
R = []
for k in anahtarlar:
    img = tablo_img(k); ad = K.adaylar(k); son = ad[-1][1]
    if not img: R.append((k, None, os.path.basename(son), 'TABLO girdisi yok', None)); continue
    A = asset(img, k)
    if A is None: R.append((k, img, os.path.basename(son), 'asset dosyasi yok', None)); continue
    if A.width >= 2400: A = A.resize((A.width // 2, A.height // 2), Image.LANCZOS)
    try: r = K.esle_rapor(np.array(A), np.array(Image.open(son).convert('RGB')))
    except SystemExit as e: r = dict(oran=0.0, eslesme=0, inlier=0, olcek=0, kayma=[0, 0], piksel_fark=-1, hata=str(e))
    R.append((k, img, os.path.basename(son), 'BAGLI' if r['oran'] >= K.ESIK else 'BAGLI DEGIL', r))
L = ['# Onayli ama oyuna bagli olmayan haritalar (N282): gelen/ son onayli resim <-> TABLO img', '', 'Yontem: TABLO img asset (2x ise yariya) ile gelen/ en son surum SIFT eslesmesi; inlier/eslesme >= %90 -> bagli. E genisletilmis dokularda onayli resim dokunun icinde (olcek 1, kayma = pad).', '', '| harita | TABLO img | son onayli (gelen/) | eslesme / inlier / oran | olcek | kayma | sonuc |', '|---|---|---|---|---|---|---|']
for k, img, f, sn, r in R:
    L.append('| %s | %s | %s | %s | %s | %s | **%s** |' % (k, img, f, ('%s / %s / %s' % (r['eslesme'], r['inlier'], r['oran'])) if r else '-', r['olcek'] if r else '-', r['kayma'] if r else '-', sn))
degil = [k for k, i, f, sn, r in R if sn != 'BAGLI']
L += ['', 'BAGLI DEGIL / sorunlu: ' + (', '.join(degil) or 'yok')]
open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'onayli_bagli_degil.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L))
