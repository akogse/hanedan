# N330: takim (arka+kale+on+dir) ve dolu kule siluetleri 3_duzeltme_isaretli.png uzerine yari saydam; kural olcumleri (madde 9 on denemesi).
# python -X utf8 -E araclar/n330_onizleme.py <h> [--out notlar/inceleme/n330/<h>_onizleme.jpg]. Girdi: teslim/tek/<h>_onhazirlik/{3_duzeltme_isaretli.png,yuva_dunya.json}, notlar/inceleme/n318/yol_duzeni_<h>.json, notlar/inceleme/n328/<key>_takim.json
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); h = sys.argv[1]
J = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h), encoding='utf-8')); key = J['harita']
T = json.load(open(os.path.join(KO, 'notlar/inceleme/n328/%s_takim.json' % key), encoding='utf-8')); G = T['G']; F = J['castle']
D = os.path.join(KO, 'teslim/tek/%s_onhazirlik' % h); pl = json.load(open(os.path.join(D, 'yuva_dunya.json'), encoding='utf-8'))
base = Image.open(os.path.join(D, '3_duzeltme_isaretli.png')).convert('RGBA'); S = 2 / 3
W2 = lambda x, y: (x * S, (y + 240) * S)  # dunya -> resim px
# N339: model hatasi (2/3 olcek) tekrarlanmasin: 3:2+E haritalari otomatik --geom, E asset haritalari otomatik --e
if h in ('h13t', 'h13d', 'h14t', 'h03d', 'h08d', 'h09d') and '--e' not in sys.argv: sys.argv.append('--geom')
if h in ('h03t', 'h04t', 'h04d', 'h15t', 'h02t', 'h11t_e') and '--geom' not in sys.argv: sys.argv.append('--e')
if '--geom' in sys.argv:  # N336: 3:2 disi / genisletilmis tuval: D.geom(tb,1536) modeli (h13t S=0.533); 3_ yuksekligi (IH) ile birlikte
    SPx = os.path.abspath(os.path.join(KO, '..')); sys.path.insert(0, SPx + '/t270/araclar'); _cw = os.getcwd(); os.chdir(SPx + '/t270')
    import e_paketi_uret as _E, duzeltme2_genel as _Dg; _k, _Gx, _Gy, _Gw, S = _Dg.geom(_E.tablo()['harita_' + key], 1536); os.chdir(_cw)
    W2 = lambda x, y: ((x - _Gx) * S, (y - _Gy) * S)
if '--e' in sys.argv:  # E asset 1536x1024 gorunumu (3924x2616): x_E=(X+687.4)/2.395
    S = 1 / 2.395; W2 = lambda x, y: ((x + 687.4) * S, (y + 698) * S)
TX = os.path.join(KO, 'notlar/inceleme/n330')
tx = lambda n: Image.open(os.path.join(TX, 't_%s.webp' % n)).convert('RGBA')
KF = (0.115, 0.915); kg, s0, ox, oy = 1200, 0.76, 262, 14; k = G / (kg * s0); ux = KF[0] * kg * s0 + ox; uy = KF[1] * kg * s0 + oy
kutu = {'arka': (284, 368, 960, 588), 'on': (492, 620, 752, 332), 'dir': (308, 640, 88, 136)}
def put(im, tex, x0, y0, w, h_):
    t = tex.resize((max(1, round(w * S)), max(1, round(h_ * S))), Image.LANCZOS); a = np.array(t); a[..., 3] = (a[..., 3] * 0.9).astype(np.uint8)
    px, py = W2(x0, y0); im.alpha_composite(Image.fromarray(a), (round(px), round(py)))
def katman(n):
    x, y, w, hh = kutu[n]; put(base, tx('avlu_' + n), F[0] - (ux - x) * k, F[1] - (uy - y) * k, w * k, hh * k)
katman('arka'); put(base, tx('kale_buyuk'), F[0] - KF[0] * G, F[1] - KF[1] * G, G, G); katman('on'); katman('dir')
# kule siluetleri (kule gorseli ~ 200 x 260 dunya br, taban = plaka merkezi)
ov = Image.new('RGBA', base.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
TW, TH = 200, 260
for i, (x, y) in enumerate(pl):
    cx, cy = W2(x, y + 22); hw = TW / 2 * S
    dr.polygon([(cx - hw, cy), (cx + hw, cy), (cx + hw * 0.7, cy - TH * S), (cx - hw * 0.7, cy - TH * S)], fill=(255, 255, 0, 85), outline=(255, 255, 0, 200))
    dr.ellipse([cx - 47, cy - 30, cx + 47, cy + 30], outline=(255, 255, 255, 230), width=2); dr.text((cx - 6, cy - 8), 'G%d' % (i + 1), fill=(255, 255, 255, 255))
base.alpha_composite(ov); out = sys.argv[sys.argv.index('--out') + 1] if '--out' in sys.argv else os.path.join(TX, '%s_onizleme.jpg' % h)
base.convert('RGB').save(out, quality=90)
# olcumler (n330_kural)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import n330_kural as K
HP = [((a - 166.75) / 0.7829, (b - 111.17) / 0.7829) for a, b in T.get('halka_E_tuval_px', [])]; bad = []
for i, (x, y) in enumerate(pl):
    m = K.ihlal_bir(x, y, J['paths'], F, G, HP)
    if m: bad.append('G%d (%d,%d): %s' % (i + 1, x, y, '; '.join(m)))
print(h, 'G', G, 'F', F, 'out', out); print('\n'.join(bad) if bad else 'olcum: ihlal yok (zemin turu gozle)')
