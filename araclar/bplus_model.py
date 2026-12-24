# N264/N265: B+ (zoom tabani 0,8, genis_resim kapisi) acilis modeli: n260/model.js + oyun.js (n260-secenek) setupCamera'nin Python karsiligi (tarayicisiz).
# Madde 1 (yuva): plaka alt (p+PH*z) > H-MENU_ALT, plaka ust (p-PH*z) < MENU_UST, kafa (p-316*z) < MENU_UST, yatay disari; madde 3: kale alt HUD girdisi.
import re, os, math, json, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E
RE_, UE_ = 2304, 1296; HEAD, PH, KALE_ALT = 316.0, 53.0, 58.0; MU, MA = 110, 150
SC = [('844x390', 844, 390), ('667x375', 667, 375), ('1050x450', 1050, 450)]
def b_list(t, ad):
    m = re.search(ad + r': \[(.*?)\],\n', t, re.S)
    return [(float(x), float(y)) for x, y in re.findall(r'b\((-?[\d.]+), ?(-?[\d.]+)\)', m.group(1))] if m else []
def veri(T, key):
    tb = T[key]; t = tb['t']
    spots = b_list(t, 'spots'); cs = re.search(r'castle: b\((-?[\d.]+), ?(-?[\d.]+)\)', t); al = re.search(r'alan: \[(-?[\d.]+), ?(-?[\d.]+)\]', t)
    return dict(spots=spots, castle=(float(cs.group(1)), float(cs.group(2))) if cs else None, alan=(float(al.group(1)), float(al.group(2))) if al else None, tb=tb)
def acilis(tb, spots, castle, alan, W, H, gx=0.0, bplus=0.8):
    k = RE_ / tb['sw']; exw = tb['ex'] * k; eyw = tb['ey'] * k; eyb = float(tb['eyb']) if tb['eyb'] is not None else tb['ey']
    Gw = RE_ + 2 * exw + 2 * gx; Gh = (tb['sh'] + tb['ey'] + eyb) * k; zc = max(W / Gw, H / Gh)
    y0, y1 = alan if alan else (min(q[1] for q in spots) - 275, max(q[1] for q in spots) + 100)
    sigZ = (H - MU - MA) / max(1, y1 - y0); kesik = 1 - sigZ / zc
    z0 = zc if kesik <= 0.05 else max(zc * 0.8, sigZ, 0)
    a = min(q[1] + 22 - HEAD for q in spots); b = max(q[1] + 22 + PH for q in spots); zr = (H - MU - MA) / max(1, b - a)
    zk = bplus * max(W / (Gw - 2 * gx), H / Gh)
    z0 = min(z0, max(zk, min(zc, zr)))
    cy = (a + b) / 2 + (MA - MU) / 2 / z0 if (b - a) * z0 <= H - MU - MA + 1 else b - (H - MA) / z0 + H / 2 / z0
    vt = cy - H / 2 / z0; vl = RE_ / 2 - W / 2 / z0; vr = RE_ / 2 + W / 2 / z0; top, bot = MU, H - MA; z = z0; bad = []
    for i, s in enumerate(spots):
        p = (s[1] + 22 - vt) * z; pb = p + PH * z; pt = p - PH * z; hd = p - HEAD * z
        xo = s[0] - 115 < vl or s[0] + 115 > vr
        if pb > bot or pt < top or hd < top or pb > H or hd < 0 or xo: bad.append(i + 1)
    ka = (castle[1] + KALE_ALT - vt) * z if castle else None; m3 = max(0.0, ka - bot) if ka is not None else 0.0
    return dict(vl=vl, vt=vt, z0r=z0, z0=round(z0, 3), bad=bad, m3px=round(m3 * H / 1080 * 0 + m3 * 1.0, 1), span=round(b - a), band=round((H - MU - MA) / z0))
def tum(T, anahtar, spots=None, castle=None, alan=None, gx=0.0, tb=None):
    v = veri(T, anahtar)
    if tb: v['tb'] = tb
    sp = spots or v['spots']; cs = castle or v['castle']; al = alan if alan is not None else v['alan']; r = {}
    for ad, w, h in SC:
        W = 1080.0 * w / h; r[ad] = acilis(v['tb'], sp, cs, al, W, 1080.0, gx)
    return r
