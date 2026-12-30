"""Her haritada her kule yerinden yolun ne kadari vurulabiliyor? (kulenin 1. seviye menzili; dikey uzaklik oyundaki gibi x1,15)
kullanim: python3 -E araclar/menzil_olc.py [ozet]"""
import re, os, math, json
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
s = open(os.path.join(KOK, 'kaynak', 'oyun.js'), encoding='utf-8').read()
T = s[s.index('var TABLO = {'):]; T = T[:T.index('\n};')]
MEN = {'kisla': 230, 'ates': 280, 'buz': 285, 'okcu': 300, 'balista': 330}
def noktalar(q): return [(int(a), int(b)) for a, b in re.findall(r'b\((-?\d+), (-?\d+)\)', q)]
def sik(p):
    o = []
    for (a, b), (c, d) in zip(p, p[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / 6)); o += [(a + (c - a) * i / n, b + (d - b) * i / n, math.hypot(c - a, d - b) / n) for i in range(n)]
    return o
def olc():
    R = {}
    for m in re.finditer(r'\n  (harita_\w+): \{', T):
        g = T[m.end():]; g = g[:g.index('\n  },')]
        ys = re.search(r'\n    paths: (\[\[.*?\]\])', g, re.S); sp = re.search(r'\n    spots: \[(.*?)\]', g, re.S)
        if not ys or not sp: continue
        yol = [sik(noktalar(q)) for q in re.findall(r'\[(b\(.*?\))\]', ys.group(1), re.S)]
        L = []
        for x, y in noktalar(sp.group(1)):
            uz = min(math.hypot(px - x, (py - y) * 1.15) for p in yol for px, py, _ in p)
            L.append(dict(x=x, y=y, uz=round(uz), **{k: round(sum(max(0, 0) or l for p in yol for px, py, l in p if math.hypot(px - x, (py - y) * 1.15) <= r)) for k, r in MEN.items()}))
        R[m.group(1)[7:]] = L
    return R
if __name__ == '__main__':
    R = olc(); hep = [q for L in R.values() for q in L]
    print('harita', len(R), 'yuva', len(hep)); 
    for k in MEN: v = sorted(q[k] for q in hep); print(k, 'hic', sum(a == 0 for a in v), '<200', sum(a < 200 for a in v), 'ortanca', v[len(v) // 2])
    for h, L in R.items():
        z = [(i + 1, q['uz'], q['okcu'], q['ates']) for i, q in enumerate(L) if q['ates'] < 260]
        if z: print(h, ' '.join('%d:uzak%d okcu%d ates%d' % a for a in z))
