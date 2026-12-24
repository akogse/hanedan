# N277/N278: kale G'sinin EKRANDAN BAGIMSIZ ust siniri (TABLO.avlu.kaleMax) ve alt siniri (kaleMin) + calisma-ani formulunun offline dogrulayicisi.
# Girdi: notlar/inceleme/n277/dok.json (n249_w/n277_dok.py: yol noktalari, yuvalar, avlu), avlu.json (ic genislik). Cikti: notlar/inceleme/n277/kale_g_tablo.md + kale_g.json
# Kural (kaleMax): ayak izi (sprite alt %38 opak piksel) >= %60 avlu poligonu/on sur kutusunda; sprite govde kutusu hicbir yuvanin kule kutusunu (x+-120, y-352..y+75) ortmez;
#  ayak izi kutusu yol noktalarina >= G8g (113 birim; kapi 220 yaricapi haric). kaleMin = 0,9 * avlu ic genisligi / 0,95 (govde avlunun >= %90'i).
# Ekrana bagli sinirlar (ust HUD +8 px, kenar/alt HUD) oyun kodunda n278KaleOlcek'te; burada ayni formul python'da (ekran_G) test icin.
import json, os, sys
import numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KF = (0.115, 0.915)
def dxdy(k):
    """TABLO.avlu.dx/dy (oyunun gercek ayak konumu = ankraj + dx,dy; N287 duzeltme: onceki surum ankraji ham aliyordu)"""
    src = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read(); i = src.index(f'  harita_{k}: {{'); m = __import__('re').search(r'avlu: \{ dx: (-?\d+), dy: (-?\d+)', src[i:i + 6000])
    return (int(m.group(1)), int(m.group(2))) if m else (0, 0)
BB = (0.0333, 0.0258, 0.9942, 0.96)   # sprite opak sinir kutusu (4 hava varyantinin birlesimi, bayrak dahil), 1200'e oranli
def ic(p, poly):
    x, y = p; n = len(poly); c = False; j = n - 1
    for i in range(n):
        xi, yi = poly[i]; xj, yj = poly[j]
        if (yi > y) != (yj > y) and x < (xj - xi) * (y - yi) / (yj - yi) + xi: c = not c
        j = i
    return c
def ekran_G(F, vx, vy, z, W, H, MU, MA, pay_px, canvas_h, bb=BB, kf=KF):
    """Ekrana bagli ust sinir (tasarim birimi: H=1080). F: ayak (dunya). pay: ust HUD alti 8 px, kenar 8 px."""
    pay = pay_px * H / canvas_h
    ust = (F[1] - vy) * z - (MU + pay)                        # ayak ekran y - ust sinir
    g_ust = ust / (z * (kf[1] - bb[1]))                      # tepe: F.y - (kf.y-bt)*G
    g_sol = ((F[0] - vx) * z - pay) / (z * (kf[0] - bb[0]))
    g_sag = ((W - pay) - (F[0] - vx) * z) / (z * (bb[2] - kf[0]))
    g_alt = ((H - MA) - (F[1] - vy) * z) / (z * (bb[3] - kf[1]))
    return min(g_ust, g_sol, g_sag, g_alt), dict(ust=g_ust, sol=g_sol, sag=g_sag, alt=g_alt)
def main():
    d = json.load(open(os.path.join(KOK, 'notlar/inceleme/n277/dok.json'))); out = {}; satir = []
    sp = np.asarray(Image.open(os.path.join(KOK, 'assets/kale_buyuk.webp')).convert('RGBA'))[:, :, 3] > 40
    sp[:int(1200 * 0.80)] = False; ys, xs = np.nonzero(sp); ys = ys[::37]; xs = xs[::37]   # N281: TABAN (alt %20) opak pikselleri
    for k, e in d.items():
        a = e['av']; _dx, _dy = dxdy(k); F = (a['ank']['x'] + _dx, a['ank']['y'] + _dy); O = a['onsur']; kapi = a['kapi']
        iw = json.load(open(os.path.join(KOK, f'notlar/inceleme/n270/{k}/avlu.json'), encoding='utf-8'))['avlu_ic_genislik_dunya']
        yol = [q for P in e['paths'] for q in P if ((q[0] - kapi['x']) ** 2 + (q[1] - kapi['y']) ** 2) ** 0.5 > 220]
        def kontrol(G):
            L = F[0] - KF[0] * G; T0 = F[1] - KF[1] * G
            n = sum(1 for yy, xx in zip(ys, xs) if (lambda q: ic(q, a['poli']) or (O['x'] <= q[0] <= O['x'] + O['w'] and O['y'] <= q[1] <= O['y'] + O['h']))((L + xx / 1200 * G, T0 + yy / 1200 * G)))
            if n / len(ys) < 0.97: return 'taban avlu disi (<%97)'
            bx0, by0, bx1, by1 = L + BB[0] * G, T0 + BB[1] * G, L + BB[2] * G, T0 + BB[3] * G
            for (sx, sy) in e['spots']:
                if bx0 < sx + 120 and bx1 > sx - 120 and by0 < sy + 75 and by1 > sy - 352: return 'yuva ortusmesi'
            fx0, fy0, fx1, fy1 = bx0, T0 + 0.62 * G, bx1, by1
            for (qx, qy) in yol:
                if bx0 <= qx <= bx1 and qy >= fy0 and qy <= by1: return 'yol kalenin onunde/altinda (kale yolu ortuyor)'   # N281 G8g: yol sprite'in ARKASINDA kalabilir, onunde/icinde degil
                dx = max(fx0 - qx, 0, qx - fx1); dy = max(fy0 - qy, 0, qy - fy1)
                if (dx * dx + dy * dy) ** 0.5 < 113: return 'G8g yol mesafesi'
            return None
        lo, hi = 300.0, 2000.0
        if kontrol(lo): out[k] = dict(kaleMax=None, neden=kontrol(lo)); continue
        while hi - lo > 2:
            mid = (lo + hi) / 2
            if kontrol(mid): hi = mid
            else: lo = mid
        gmax = int(lo); neden = kontrol(gmax + 6) or '-'
        gmin = int(0.9 * iw / 0.95)
        out[k] = dict(kaleMax=gmax, kaleMin=gmin, bagli=a['kale'], sinirlayici=neden)
        satir.append(f'| {k} | {gmax} | {gmin} | {a["kale"]} | {neden} |')
    json.dump(out, open(os.path.join(KOK, 'notlar/inceleme/n277/kale_g.json'), 'w'), indent=1)
    open(os.path.join(KOK, 'notlar/inceleme/n277/kale_g_tablo.md'), 'w', encoding='utf-8').write('# Kale G araligi (N277/N278)\n\nkaleMax = ekrandan bagimsiz ust sinir (avlu ayak izi, yuva ortusmesi, G8g); ekrana bagli sinirlar calisma aninda (n278KaleOlcek).\n\n| harita | kaleMax | kaleMin | su anki | sinirlayici |\n|---|---|---|---|---|\n' + '\n'.join(satir) + '\n')
    print('\n'.join(satir)); print({k: v for k, v in out.items() if v.get('kaleMax') is None})
if __name__ == '__main__': main()
