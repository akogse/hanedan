# N334: gevsek kural aramasi: sabit plakalar + serbest N yuva icin ihlal_bir (yola>=GAP px, kule/halka) temiz adaylar, kum250 + bant/yuva dogrulamasi. python -X utf8 -E araclar/n334_ara2.py <h> "<sabit x,y;..>" N [GAP=8]
import sys, os, re, math, itertools
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); h = sys.argv[1]; FIX = [list(map(float, s.split(','))) for s in sys.argv[2].split(';') if s]; NN = int(sys.argv[3]); GAP = float(sys.argv[4]) if len(sys.argv) > 4 else 8
sys.argv = [sys.argv[0], h]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'n330_ara.py'), encoding='utf-8').read().split("print('baslangic'")[0]; exec(src)
def ok1(Q, i):
    for m in ih(Q, i):
        r = re.search(r'yola (-?\d+) px', m)
        if r and int(r.group(1)) >= GAP: continue
        return False
    return True
fix = [[round(a), round(b)] for a, b in FIX]
cands = [(x, y) for x in range(80, int(os.environ.get("N334_X1", 1700)), 30) for y in range(int(os.environ.get("N334_Y0", 120)), int(os.environ.get("N334_Y1", 1150)), 30) if ok1(fix + [[x, y]], len(fix)) and kum(fix + [[x, y]], len(fix)) and min(K.segd((x, y), a, b) for P_ in J['paths'] for a, b in zip(P_, P_[1:])) <= float(os.environ.get('N334_DMAX', 230))]
print('aday', len(cands)); print(cands) if os.environ.get('N334_LIST') else 0
import random; random.seed(1); best = None
for t in range(int(os.environ.get('N334_TRIAL', 25))):
    sel = []; pool = cands[:]; random.shuffle(pool)
    for c in pool:
        Q = fix + sel + [list(c)]
        if kum(Q, len(Q) - 1) and ok1(Q, len(Q) - 1): sel.append(list(c))
        if len(sel) == NN: break
    if len(sel) < NN: continue
    ok, msg = yuva(fix + sel)
    m = re.search(r'korumasiz (\d+)', msg); sc = (0 if ok else 1, int(m.group(1)) if m else 9)
    if best is None or sc < best[0]: best = (sc, sel, msg); print(sc, ';'.join('%d,%d' % tuple(p) for p in fix + sel), msg[:200], flush=True)
    if sc == (0, 0): break
