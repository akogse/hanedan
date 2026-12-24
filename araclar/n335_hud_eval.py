# N335: kayitli kamera+HUD (hud_cam_<h>.json) ile yuva adaylarini cevrimdisi dene. python -X utf8 -E araclar/n335_hud_eval.py <h> "x,y;x,y..."
import sys, os, json
KO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
def degerlendir(h, sp):
    C = json.load(open(os.path.join(KO, 'notlar/inceleme/n335/hud_cam_%s.json' % h))); R = {}
    for ek, c in C.items():
        hd = c['hud']; v = c['v']; z = v['z']; pts = [((q[0] - v['vx']) * v['cz'] * v['s'], (q[1] + 22 - v['vy']) * v['cz'] * v['s']) for q in sp]; bad = []
        for i, (px, py) in enumerate(pts):
            sil = (px - 100 * z, py - 260 * z, px + 100 * z, py + 40 * z); pl = (px - 125 * z, py - 63 * z, px + 125 * z, py + 63 * z); why = []
            for (n, x, y, ww, h2) in hd['o']:
                if n == 'container' and abs(ww - h2) < 3 and 0.163 < ww / hd['H'] < 0.186: continue  # dinamik erken-dalga dugmesi (parcacik)
                ix = max(0, min(sil[2], x + ww) - max(sil[0], x)); iy = max(0, min(sil[3], y + h2) - max(sil[1], y)); ar = ix * iy / max(1, (sil[2] - sil[0]) * (sil[3] - sil[1]))
                ip = max(0, min(pl[2], x + ww) - max(pl[0], x)) * max(0, min(pl[3], y + h2) - max(pl[1], y)) / max(1, (pl[2] - pl[0]) * (pl[3] - pl[1]))
                if ip > 0.02 or ar > 0.10: why.append('HUD %s kutu %.0f%% kule %.0f%%' % (n, ip * 100, ar * 100))
            if py + 63 * z > hd['H'] - 4: why.append('alt kenar')
            if py - 260 * z < 0: why.append('ust kenar kule basi')
            if px - 125 * z < 0 or px + 125 * z > hd['W']: why.append('yan kenar')
            for j, (qx, qy) in enumerate(pts):
                if j != i and abs(qx - px) < 80 * z and 20 * z < py - qy < 200 * z: why.append('kule G%d plaka G%d ustunu orter' % (i + 1, j + 1))
            if why: bad.append((i + 1, why))
        R[ek] = bad
    return R
if __name__ == '__main__':
    print(degerlendir(sys.argv[1], [list(map(float, s.split(','))) for s in sys.argv[2].split(';')]))

def paketten(h):
    return degerlendir(h, json.load(open(os.path.join(KO, 'teslim/tek/%s_onhazirlik/yuva_dunya.json' % h))))
