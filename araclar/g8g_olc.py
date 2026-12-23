# N237: G8g yol - kale ayak izi (sprite siniri kutusu, kale 440) en kisa mesafesi. Kullanim: python -X utf8 -E araclar/g8g_olc.py [olc_klasorleri...]
# Yol = resimden_*.json paths (dunya birimi); kutu = ankrajdan, ayak kesri (0.116, 0.916) (s5 olcusu: kutu x 809..1249 y 562..1002, ankraj 860,965); yol son 230 birimden gelen yon sola ise ayna. Kural: >= 60 px (1536 olcegi = 112.5 birim) HER YERDE, yalniz kapi kopru bolgesinde (ankraja <= KOPRU birim) birlesir.
import sys, os, json, glob, math
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = 1536 / 2880; KOPRU = 150
def kutu(ank, ayna, G=440, f=(0.116, 0.916)):
    fx = 1 - f[0] if ayna else f[0]; x0 = ank[0] - fx * G; y0 = ank[1] - f[1] * G; return x0, y0, x0 + G, y0 + G
def uzak(p, k):
    dx = max(k[0] - p[0], 0, p[0] - k[2]); dy = max(k[1] - p[1], 0, p[1] - k[3]); return math.hypot(dx, dy)
def olc(d, G=440):
    ank = d['ankraj']; sonuc = []
    for c in d['paths']:
        c = [tuple(q) for q in c]; cum = [0]
        for i in range(1, len(c)): cum[-1 + 1:] = [cum[-1] + math.hypot(c[i][0] - c[i - 1][0], c[i][1] - c[i - 1][1])]
        j = min(range(len(c)), key=lambda i: math.hypot(c[i][0] - ank[0], c[i][1] - ank[1])); ya = c[max(0, j - 10)]; yb = c[j]
        ayna = yb[0] - ya[0] < -0.5 * math.hypot(yb[0] - ya[0], yb[1] - ya[1]); k = kutu(ank, ayna, G)
        # yol ankrajda biter: son yaklasim (ankraja <= KOPRU birim) kopru sayilir; geri kalan noktalar kutuya olcusu
        m = min((uzak(c[i], k) for i in range(j + 1) if math.hypot(c[i][0] - ank[0], c[i][1] - ank[1]) > KOPRU), default=None)
        sonuc.append((m * P if m is not None else None, ayna))
    return sonuc
if __name__ == '__main__':
    for dd in sys.argv[1:] or sorted(glob.glob(os.path.join(KOK, 'notlar', 'inceleme', 'paket11', 'olc_s*'))):
        for f in glob.glob(os.path.join(dd, 'resimden_*.json')):
            d = json.load(open(f, encoding='utf-8')); r = olc(d)
            print(os.path.basename(dd), ' | '.join('kol%d min %s px (1536) %s%s' % (i, 'yok' if m is None else '%.0f' % m, 'IHLAL' if m is not None and m < 60 else 'tamam', ' ayna' if a else '') for i, (m, a) in enumerate(r)))
