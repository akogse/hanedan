# N274 G10c: kale ekranda en uzun kulenin >=2 kati yukseklik, ~2,5 kati genislik -> G ~750-850. Her haritada ayak izi avlu poligonuna sigiyor mu, G_max, yuva cakismasi.
# python -X utf8 -E araclar/n270_g10c.py  -> notlar/inceleme/n270/g10c_sigma.md + g10c.json
import os, sys, re, json, glob
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'); FOOT = (0.115, 0.915)
spr = np.array(Image.open(os.path.join(K, 'assets', 'kale_buyuk.webp')).convert('RGBA'))[..., 3] > 127
def pts(alt, n=260):
    ys, xs = np.nonzero(spr[::4, ::4]); sel = ys * 4 >= alt * 1200; xs, ys = xs[sel] * 4 / 1200, ys[sel] * 4 / 1200; i = np.linspace(0, len(xs) - 1, n).astype(int); return xs[i], ys[i]
TB, GN = pts(0.62), pts(0.35)
ys_, xs_ = np.nonzero(spr[::4, ::4]); TAM_BOY = (ys_.max() - ys_.min()) * 4 / 1200
tb_w = (TB[0].max() - TB[0].min()); body_w = (xs_.max() - xs_.min()) * 4 / 1200
def inpoly(px, py, poly):
    P = np.array(poly); x = px[..., None]; y = py[..., None]; xi = P[:, 0]; yi = P[:, 1]; xj = np.roll(xi, 1); yj = np.roll(yi, 1)
    cond = ((yi > y) != (yj > y)) & (x < (xj - xi) * (y - yi) / (yj - yi + 1e-9) + xi); return (cond.sum(-1) % 2) == 1
def oran(poly, anc, G, f, ayna=False):
    fx, fy = f; X = anc[0] + ((1 - fx if ayna else fx) - (1 - FOOT[0] if ayna else FOOT[0])) * G; Y = anc[1] + (fy - FOOT[1]) * G; return inpoly(X, Y, poly).mean(-1)
def ara(d, G, sx, sy, W, H, ayna, poly=None, step=14, resim_only=False):
    gate = d['kapi']['merkez_dunya']; best = None
    if poly is None: return None
    P = np.array(poly); x0, y0 = P.min(0); x1, y1 = P.max(0)
    ax, ay = np.meshgrid(np.arange(x0, x1, step), np.arange(y0, y1, step)); ax = ax.ravel(); ay = ay.ravel()
    ok = inpoly(ax[:, None], ay[:, None], poly)[:, 0]
    L = ax - ((1 - FOOT[0]) if ayna else FOOT[0]) * G; R = L + G; B = ay + (1 - FOOT[1]) * G
    ok &= (L >= sx + 12) & (R <= sx + W - 12) & (B <= sy + H - 12)
    if not resim_only: ok &= (np.hypot(ax - gate[0], ay - gate[1]) <= 0.9 * G)
    if not ok.any(): return None
    ax, ay = ax[ok], ay[ok]; X1 = ax[:, None] + ((1 - TB[0] if ayna else TB[0]) - (1 - FOOT[0] if ayna else FOOT[0])) * G; Y1 = ay[:, None] + (TB[1] - FOOT[1]) * G
    o1 = inpoly(X1, Y1, poly).mean(-1); X2 = ax[:, None] + ((1 - GN[0] if ayna else GN[0]) - (1 - FOOT[0] if ayna else FOOT[0])) * G; Y2 = ay[:, None] + (GN[1] - FOOT[1]) * G; o2 = inpoly(X2, Y2, poly).mean(-1)
    m = np.minimum(o1, o2); good = m >= 0.6; dg = np.hypot(ax - gate[0], ay - gate[1])
    if not good.any():
        i = int(np.argmax(m)); return (float(ax[i]), float(ay[i]), float(o1[i]), float(o2[i]), False)
    i = np.argmin(np.where(good, dg, 1e9)); return (float(ax[i]), float(ay[i]), float(o1[i]), float(o2[i]), True)
def spots(k):
    t = E.tablo()['harita_' + k]['t']; sp = re.findall(r'spots: \[(.*?)\]', t, re.S)[-1]; return [(int(a), int(b)) for a, b in re.findall(r'b\((-?\d+), (-?\d+)\)', sp)]
def cakisma(sp, anc, G, ayna=False, r=26):
    n = 0; liste = []
    for (x, y) in sp:
        hit = False
        for dx, dy in [(0, 0)] + [(r * np.cos(a), r * np.sin(a)) for a in np.linspace(0, 6.28, 8, endpoint=False)]:
            u = ((x + dx - anc[0]) / G + (1 - FOOT[0] if ayna else FOOT[0])); v = (y + dy - anc[1]) / G + FOOT[1]
            if ayna: u = 1 - u + (1 - 2 * FOOT[0]) if False else u
            iu, iv = int(u * 1200), int(v * 1200)
            if 0 <= iu < 1200 and 0 <= iv < 1200 and spr[iv, iu]: hit = True; break
        if hit: n += 1; liste.append([x, y])
    return n, liste
def hesapla(k, d, sp, sx, sy, W, H):
    r = {}
    if d['avlu_var']:
        poly = d['avlu_poligon_dunya']; ayna = d['oneri'].get('ayna', False); gmax = None; sonuc = {}
        for G in sorted(set(list(range(900, 250, -20)) + [750, 850]), reverse=True):
            a = ara(d, G, sx, sy, W, H, ayna, poly)
            if G in (750, 850): sonuc[G] = a
            if a and a[4] and gmax is None: gmax = (G, a)
        r['G_max'] = gmax[0] if gmax else None; r['G_max_anc'] = [round(gmax[1][0], 1), round(gmax[1][1], 1)] if gmax else None
        for G in (750, 850):
            a = sonuc[G]; r[f'G{G}'] = dict(sigar=bool(a and a[4]), anc=[round(a[0], 1), round(a[1], 1)] if a else None, taban=round(a[2], 2) if a else None, genis=round(a[3], 2) if a else None)
            if a and sp: n, ls = cakisma(sp, (a[0], a[1]), G, ayna); r[f'G{G}']['cakisan_yuva'] = n; r[f'G{G}']['cakisan_yuva_konum'] = ls
    else:
        m = d['meydan_merkez_dunya']; gm = None; ma = m
        for G in range(1000, 250, -20):
            for ddx in range(-300, 301, 30):
                for ddy in range(-200, 201, 30):
                    ax_, ay_ = m[0] + ddx, m[1] + ddy; L = ax_ - FOOT[0] * G; R = L + G; B = ay_ + (1 - FOOT[1]) * G
                    if L >= sx + 12 and R <= sx + W - 12 and B <= sy + H - 12 and gm is None: gm = G; ma = [ax_, ay_]
            if gm: break
        r['G_max'] = gm
        for G in (750, 850):
            r[f'G{G}'] = dict(sigar=bool(gm and gm >= G))
            if gm and gm >= G:
                ok = None
                for ddx in range(-300, 301, 30):
                    for ddy in range(-200, 201, 30):
                        ax_, ay_ = m[0] + ddx, m[1] + ddy; L = ax_ - FOOT[0] * G; R = L + G; B = ay_ + (1 - FOOT[1]) * G
                        if L >= sx + 12 and R <= sx + W - 12 and B <= sy + H - 12 and (ok is None or abs(ddx) + abs(ddy) < ok[2]): ok = (ax_, ay_, abs(ddx) + abs(ddy))
                n, ls = cakisma(sp, (ok[0], ok[1]), G); r[f'G{G}'].update(anc=[ok[0], ok[1]], cakisan_yuva=n, cakisan_yuva_konum=ls)
    return r
def main():
    rows = {}; EX, EY = 399, 266
    for f in sorted(glob.glob(os.path.join(K, 'notlar', 'inceleme', 'n270', '*', 'avlu.json'))):
        k = os.path.basename(os.path.dirname(f)); d = json.load(open(f, encoding='utf-8')); sx, sy = d['resim_dunya_sol_ust']; W = d['resim_mantiksal_px'][0] * d['px_dunya_olcek'][0]; H = d['resim_mantiksal_px'][1] * d['px_dunya_olcek'][1]
        sp = spots(k); r = dict(harita=k, avlu_var=d['avlu_var'], spot_sayisi=len(sp))
        if d['avlu_var']:
            P = np.array(d['avlu_poligon_dunya']); area = 0.5 * abs(np.dot(P[:, 0], np.roll(P[:, 1], 1)) - np.dot(P[:, 1], np.roll(P[:, 0], 1))); r.update(ic_genislik=d['avlu_ic_genislik_dunya'], derinlik=round(area / d['avlu_ic_genislik_dunya']))
        r['simdi'] = hesapla(k, d, sp, sx, sy, W, H)
        ex_pad = 0 if k in ('stage1_tam', 'stage2_tam', 'stage3_tam', 'stage4_tam') else 1   # 1-4_tam zaten genisletilmis degil (resim 1536); hepsi icin E varsayimi
        r['E_sonrasi'] = hesapla(k, d, sp, sx - EX, sy - EY, W + 2 * EX, H + 2 * EY); r['E_pad_dunya'] = [EX, EY]
        rows[k] = r; print(k, r.get('ic_genislik'), r['simdi']['G_max'], r['E_sonrasi']['G_max'], r['E_sonrasi']['G750'].get('sigar'), r['E_sonrasi']['G850'].get('sigar'), r['E_sonrasi']['G750'].get('cakisan_yuva'), r['E_sonrasi']['G850'].get('cakisan_yuva'), flush=True)
    json.dump(rows, open(os.path.join(K, 'notlar', 'inceleme', 'n270', 'g10c.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1); return rows
if __name__ == '__main__': main()
