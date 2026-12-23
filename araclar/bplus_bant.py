# N267 --bplus: B+ kamera (bplus_model.acilis kopyasi) + YASAK ALANLAR ekran uzayinda (portre, buyu dugmeleri, dalga dugmesi; mantiksal 1080 tuval).
# Kullanim: python -X utf8 -E araclar/bplus_bant.py <tablo_anahtar> <yuva.json> [gx=397]
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E, bplus_model as M
YASAK = {'portre': lambda O: (10, 789, 296, 1072), 'buyu': lambda O: (301, 909, 775, 1067), 'dalga': lambda O: (O - 527, 928, O - 37, 1048)}
def kamera(tb, spots, castle, alan, W, H, gx, bplus=0.8):
    RE_ = M.RE_; MU, MA, HEAD, PH = M.MU, M.MA, M.HEAD, M.PH
    k = RE_ / tb['sw']; exw = tb['ex'] * k; eyb = float(tb['eyb']) if tb['eyb'] is not None else tb['ey']
    Gw = RE_ + 2 * exw + 2 * gx; Gh = (tb['sh'] + tb['ey'] + eyb) * k; zc = max(W / Gw, H / Gh)
    y0, y1 = alan if alan else (min(q[1] for q in spots) - 275, max(q[1] for q in spots) + 100)
    sigZ = (H - MU - MA) / max(1, y1 - y0); kesik = 1 - sigZ / zc
    z0 = zc if kesik <= 0.05 else max(zc * 0.8, sigZ, 0)
    a = min(q[1] + 22 - HEAD for q in spots); b = max(q[1] + 22 + PH for q in spots); zr = (H - MU - MA) / max(1, b - a)
    zk = bplus * max(W / (Gw - 2 * gx), H / Gh); z0 = min(z0, max(zk, min(zc, zr)))
    cy = (a + b) / 2 + (MA - MU) / 2 / z0 if (b - a) * z0 <= H - MU - MA + 1 else b - (H - MA) / z0 + H / 2 / z0
    return z0, cy - H / 2 / z0, RE_ / 2 - W / 2 / z0
_T = None
def kontrol(key, spots, gx=397.0, dikey=None, kale_ust=None):
    global _T
    if '_T' not in globals() or _T is None: _T = E.tablo()
    T = _T; v = M.veri(T, 'harita_' + key); tb = dict(v['tb']); out = {}
    dikey = float(os.environ.get('BPLUS_DIKEY', '0')) if dikey is None else dikey   # N265: E dikey pay (dunya birimi, ust ve alt ayri; 3:2 E tuvali 264,9)
    if dikey:
        kk = M.RE_ / tb['sw']; tb['ey'] = tb['ey'] + dikey / kk; tb['eyb'] = (float(tb['eyb']) if tb['eyb'] is not None else v['tb']['ey']) + dikey / kk
    for ad, w, h in M.SC:
        W = 1080.0 * w / h; z, vt, vl = kamera(tb, spots, v['castle'], v['alan'], W, 1080.0, gx); bad = []
        for i, (x, y) in enumerate(spots):
            p = (y + 22 - vt) * z; sx = (x - vl) * z; rect = [(sx - 60 * z, p - 316 * z, sx + 60 * z, p), (sx - 115 * z, p - 53 * z, sx + 115 * z, p + 53 * z)]
            nedenler = []
            if p + 53 * z > 1080 - 150: nedenler.append('alt HUD')
            if p - 53 * z < 110 or p - 316 * z < 110: nedenler.append('ust HUD')
            if x - 115 < vl or x + 115 > vl + W / z: nedenler.append('yatay')
            for yn, f in YASAK.items():
                a, b, c, d = f(W)
                if any(r[0] < c and r[2] > a and r[1] < d and r[3] > b for r in rect): nedenler.append('yasak:' + yn)
            if nedenler: bad.append((i + 1, [round(x), round(y)], nedenler))
        out[ad] = dict(zoom=round(z, 3), bad=bad)
        if kale_ust is not None: out[ad]['kale_ust_ekran'] = round((kale_ust - vt) * z, 1)   # N277: kale en ust noktasi ekran y (mantiksal 1080); ust HUD alt kenari 110
    return out
if __name__ == '__main__':
    sp = [tuple(q) for q in json.load(open(sys.argv[2]))]; gx = float(sys.argv[3]) if len(sys.argv) > 3 else 397.0
    r = kontrol(sys.argv[1], sp, gx)
    for ad, v in r.items(): print(ad, 'zoom', v['zoom'], 'UYGUN' if not v['bad'] else v['bad'])
