# N281: stage2 (h02) kale G secenek tablosu: taban kurali x konum kaymasi (dy) x ekran. python araclar/n281_secenek.py [harita] -> stdout markdown
import json, os, sys, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from n277_kale_ara import ic, KF, BB
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hm = sys.argv[1] if len(sys.argv) > 1 else 'stage2_tam'
d = json.load(open(os.path.join(KOK, 'notlar/inceleme/n277/dok.json')))[hm]; a = d['av']; F0 = (a['ank']['x'], a['ank']['y']); O = a['onsur']
spr = np.asarray(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))[:, :, 3] > 40
def yuzde(G, F, y0, sadece_poli=False):
    m = spr.copy(); m[:int(1200 * y0)] = False; ys, xs = np.nonzero(m); ys = ys[::37]; xs = xs[::37]; L = F[0] - KF[0] * G; T = F[1] - KF[1] * G; n = 0
    for yy, xx in zip(ys, xs):
        q = (L + xx / 1200 * G, T + yy / 1200 * G)
        n += ic(q, a['poli']) or (not sadece_poli and O['x'] <= q[0] <= O['x'] + O['w'] and O['y'] <= q[1] <= O['y'] + O['h'])
    return n / len(ys)
def gmax(F, y0, esik, sp=False):
    lo, hi = 300, 1400
    while hi - lo > 4:
        m = (lo + hi) // 2
        if yuzde(m, F, y0, sp) >= esik: lo = m
        else: hi = m
    return lo
EKR = {'667x375': (0.5222, -663.31, 375), '844x390': (0.6353, -486.05, 390), '1050x450': (0.6850, -426.61, 450)}   # z, vy, canvas yuksekligi (h02 acilis)
def hud(F, z, vy, ch, H=1080, MU=110):
    return ((F[1] - vy) * z - MU - 8 * H / ch) / (z * (KF[1] - BB[1]))
print('| kural | dy | G(taban) | HUD-G 667 | 844 | 1050 | min | taban% (G=min) |\n|---|---|---|---|---|---|---|---|')
for ad, y0, esik, sp in [('taban(alt%20) >=%97 poli/onsur', .80, .97, False), ('taban >=%90', .80, .90, False), ('alt%38 >=%60 (eski)', .62, .60, False), ('taban >=%97 SADECE poligon', .80, .97, True)]:
    for dy in (-40, 0, 40, 80):
        F = (F0[0], F0[1] + dy); g = gmax(F, y0, esik, sp); hs = [hud(F, *EKR[k][:2], EKR[k][2]) for k in EKR]; m = min([g] + hs)
        print(f'| {ad} | {dy:+d} | {g} | {hs[0]:.0f} | {hs[1]:.0f} | {hs[2]:.0f} | {m:.0f} | %{100*yuzde(m, F, .80, sp):.0f} |')
