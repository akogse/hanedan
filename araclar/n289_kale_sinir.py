# N289: TEK OLCU (N281(2), kol C n277_kale_ara.py kurali): taban >=%97 (avlu poligonu U on sur kutusu) icinde, sprite govdesi yuva kule kutusunu ortmez, ayak izi yola G8g (113) yakin degil.
# Ankraj SERBEST (tablo bagli degil) -> en buyuk G; TABLO bagli 5 haritada gercek ayak = kol C kale_g.json degeri kullanilir. Yazar: avlu.json kale_sinir.kaleMax (+ kaleMax_eski)
import os, sys, json, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import n270_g10c as G, duzeltme2_genel as D, e_paketi_uret as E
from PIL import Image, ImageDraw
KOK = E.KOK; EX, EY = 399, 266; PAY = 12; BB = (0.0333, 0.0258, 0.9942, 0.96); KF = (0.115, 0.915); RES = 6
sp_a = np.asarray(Image.open(f'{KOK}/assets/kale_buyuk.webp').convert('RGBA'))[:, :, 3] > 40; sp_a[:int(1200 * 0.80)] = False; YS, XS = np.nonzero(sp_a); YS = YS[::37] / 1200.0; XS = XS[::37] / 1200.0
def maske(polys, x0, y0, w, h):
    im = Image.new('L', (int(w / RES) + 2, int(h / RES) + 2), 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([((x - x0) / RES, (y - y0) / RES) for x, y in p], fill=1)
    return np.asarray(im, bool)
def yol_pts(yol):
    out = []
    for c in yol:
        for (a, b) in zip(c[:-1], c[1:]):
            n = max(1, int(np.hypot(b[0] - a[0], b[1] - a[1]) // 20))
            for t in np.linspace(0, 1, n, endpoint=False): out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
    return np.array(out) if out else np.zeros((0, 2))
def gmax_ara(M, x0, y0, bbox, bounds, sp, yol, kapi):
    bx0, by0, bx1, by1 = bbox; X0, Y0, X1, Y1 = bounds
    ax, ay = np.meshgrid(np.arange(bx0 - 250, bx1 + 250, 20), np.arange(by0 - 150, by1 + 450, 20)); ax = ax.ravel().astype(float); ay = ay.ravel().astype(float)
    for Gs in range(1000, 290, -5):
        L = ax - KF[0] * Gs; T0 = ay - KF[1] * Gs
        ok = (L >= X0 + PAY) & (L + Gs <= X1 - PAY) & (ay + (1 - KF[1]) * Gs <= Y1 - PAY) & (T0 >= Y0)
        if not ok.any(): continue
        a_, b_, L_, T_ = ax[ok], ay[ok], L[ok], T0[ok]
        X = L_[:, None] + XS[None, :] * Gs; Y = T_[:, None] + YS[None, :] * Gs
        ix = ((X - x0) / RES).astype(int); iy = ((Y - y0) / RES).astype(int); v = (ix >= 0) & (iy >= 0) & (ix < M.shape[1]) & (iy < M.shape[0]); r = np.zeros(X.shape, bool); r[v] = M[iy[v], ix[v]]
        good = r.mean(1) >= 0.97
        for i in np.nonzero(good)[0]:
            L1, T1 = L_[i], T_[i]; gx0, gy0, gx1, gy1 = L1 + BB[0] * Gs, T1 + BB[1] * Gs, L1 + BB[2] * Gs, T1 + BB[3] * Gs
            if any(gx0 < sx + 120 and gx1 > sx - 120 and gy0 < sy + 75 and gy1 > sy - 352 for sx, sy in sp): continue
            fy0 = T1 + 0.62 * Gs
            if len(yol):
                qx, qy = yol[:, 0], yol[:, 1]
                far = (np.hypot(kapi[0] - qx, kapi[1] - qy) > 220) if kapi is not None else np.ones(len(qx), bool)
                qx, qy = qx[far], qy[far]
                if ((qx >= gx0) & (qx <= gx1) & (qy >= fy0) & (qy <= gy1)).any(): continue
                dx = np.maximum.reduce([gx0 - qx, np.zeros_like(qx), qx - gx1]); dy = np.maximum.reduce([fy0 - qy, np.zeros_like(qy), qy - gy1])
                if (np.hypot(dx, dy) < 113).any(): continue
            return Gs, [round(float(a_[i]), 1), round(float(b_[i]), 1)]
    return None, None
def main(sec=None):
    T = E.tablo(); kg = json.load(open(os.path.join(KOK, '..', 't270', 'notlar/inceleme/n277/kale_g.json'), encoding='utf-8')) if os.path.exists(os.path.join(KOK, '..', 't270', 'notlar/inceleme/n277/kale_g.json')) else {}
    for f in sorted(glob.glob(f'{KOK}/notlar/inceleme/n270/*/avlu.json')):
        k = os.path.basename(os.path.dirname(f))
        if sec and k not in sec: continue
        d = json.load(open(f, encoding='utf-8'))
        if not d['avlu_var']: continue
        ks = d['kale_sinir']; sx, sy = d['resim_dunya_sol_ust']; W = d['resim_mantiksal_px'][0] * d['px_dunya_olcek'][0]; H = d['resim_mantiksal_px'][1] * d['px_dunya_olcek'][1]
        sx -= EX; sy -= EY; W += 2 * EX; H += 2 * EY
        poly = d['avlu_poligon_dunya']; polys = [poly]; om = d.get('on_sur_maske')
        if om: polys.append([[om['dunya_x'], om['dunya_y']], [om['dunya_x'] + om['dunya_w'], om['dunya_y']], [om['dunya_x'] + om['dunya_w'], om['dunya_y'] + om['dunya_h']], [om['dunya_x'], om['dunya_y'] + om['dunya_h']]])
        M = maske(polys, sx, sy, W, H); P = np.array(poly); yol = yol_pts(D.yollar(T['harita_' + k]['t']))
        g, anc = gmax_ara(M, sx, sy, (P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()), (sx, sy, sx + W, sy + H), G.spots(k), yol, d['kapi']['merkez_dunya'])
        eski = ks.get('kaleMax_eski', ks.get('kaleMax')); bagli = kg.get(k, {}).get('kaleMax')
        ks['kaleMax_eski'] = eski; ks['kaleMax_serbest_ankraj'] = g; ks['kaleMax_serbest_ankraj_pos'] = anc
        ks['kaleMax'] = bagli if bagli else g; ks['kaleMax_kaynak'] = 'kol C n277_kale_ara.py (TABLO bagli gercek ayak, taban>=%97)' if bagli else 'n289_kale_sinir.py (serbest ankraj, ayni kural: taban>=%97 avlu U on sur kutusu, yuva ortusmesi, G8g)'
        ks['kaleMin'] = min(ks.get('kaleMin', 440), ks['kaleMax'] or 9999)
        d['kale_sinir'] = ks; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        print(k, 'eski', eski, 'serbest', g, 'bagli(kol C)', bagli, '->', ks['kaleMax'], flush=True)
if __name__ == '__main__': main(sys.argv[1:] or None)
