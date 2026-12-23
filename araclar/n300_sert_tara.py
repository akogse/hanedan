# N300: N249 SERT (|dx|<60 -> dy>=150-24*dx/60) + UYARI (|dx|<80 -> dy>=180-54*dx/80) taramasi, uretime girecek haritalarda (TABLO plakalari, gb2 TABLO).
import os, sys, json
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); GB2 = os.path.join(os.path.dirname(KO), 'gb2'); sys.path.insert(0, os.path.join(GB2, 'araclar'))
import e_paketi_uret as E, bplus_model as M
def need(dx, d0, dxe): return d0 - (d0 - 126.0) * dx / dxe if dx < dxe else 0.0
def tara(spots):
    ih, uy = [], []
    for i, (x1, y1) in enumerate(spots):
        for j in range(i + 1, len(spots)):
            x2, y2 = spots[j]; dx, dy = abs(x1 - x2), abs(y1 - y2)
            if dx < 60 and dy < need(dx, 150, 60): ih.append((i + 1, j + 1, round(dx), round(dy), round(need(dx, 150, 60))))
            elif dx < 80 and dy < need(dx, 180, 80): uy.append((i + 1, j + 1, round(dx), round(dy), round(need(dx, 180, 80))))
    return ih, uy
if __name__ == '__main__':
    T = E.tablo(); out = {}
    for k in sys.argv[1:]:
        sp = M.veri(T, 'harita_' + k)['spots']; ih, uy = tara(sp); out[k] = dict(n=len(sp), sert=ih, uyari=uy, spots=[[round(a), round(b)] for a, b in sp]); print(k, len(sp), 'SERT', ih, 'UYARI', uy)
    json.dump(out, open(os.path.join(KO, 'notlar', 'inceleme', 'n280', 'n300_sert.json'), 'w', encoding='utf-8'), indent=1)
