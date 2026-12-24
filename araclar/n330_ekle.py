# N330: ihlalli plakalari at, yerine kural-temiz yeni plaka(lar) ekle (n330_kural + n318_yuva temiz). python -X utf8 -E araclar/n330_ekle.py <h> "<x,y;...>" <hedef_sayi>
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.argv_ = sys.argv; h = sys.argv[1]; P = [list(map(float, s.split(','))) for s in sys.argv[2].split(';')]; HED = int(sys.argv[3])
sys.argv = [sys.argv[0], h]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'n330_ara.py'), encoding='utf-8').read().split("print('baslangic'")[0]; exec(src)
pl = [[round(a), round(b)] for a, b in P]; KB = int(os.environ.get('N330_KB', 0)); print('baslangic', yuva(pl))
import itertools
cands = []
for x in range(120, 1900, 40):
    for y in range(160, 1100, 40):
        Q = pl + [[x, y]]
        if ih(Q, len(Q) - 1) or not kum(Q, len(Q) - 1): continue
        if min(math.hypot(x - a, y - b) for a, b in pl) < 130: continue
        cands.append((x, y))
cands.sort(key=lambda c: min(K.segd(c, a, b) for P_ in J['paths'] for a, b in zip(P_, P_[1:])))
print('aday', len(cands))
while len(pl) < HED:
    best = None
    for c in cands:
        ok, msg = yuva(pl + [list(c)])
        if ok: best = c; break
    if not best: print('temiz ekleme yok', len(pl)); break
    pl.append(list(best)); cands = [c for c in cands if math.hypot(c[0] - best[0], c[1] - best[1]) > 130 and kum(pl + [list(c)], len(pl))]; print('eklendi', best)
print('YUVA', ';'.join('%d,%d' % tuple(p) for p in pl)); print(yuva(pl)); print('ihlal', [(i + 1, ih(pl, i)) for i in range(len(pl)) if ih(pl, i)])
