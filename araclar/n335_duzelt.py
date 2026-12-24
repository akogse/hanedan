# N335: HUD/yol/yigilma ihlali olan yuvalari en yakin temiz yere tasir. python -X utf8 -E araclar/n335_duzelt.py <h> "<plakalar>" [R=150] [GAP=30]
import sys, os, re, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); h = sys.argv[1]; PL = [list(map(float, s.split(','))) for s in sys.argv[2].split(';')]; R = float(sys.argv[3]) if len(sys.argv) > 3 else 150; GAP = float(sys.argv[4]) if len(sys.argv) > 4 else 30
sys.argv = [sys.argv[0], h]
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'n330_ara.py'), encoding='utf-8').read().split("print('baslangic'")[0]; exec(src)
from n335_hud_eval import degerlendir
def ok1(Q, i):
    for m in ih(Q, i):
        r = re.search(r'yola (-?\d+) px', m)
        if r and int(r.group(1)) >= GAP: continue
        return False
    return True
def hud_bad(Q):
    r = degerlendir(h, Q); b = set()
    for ek, v in r.items():
        for i, w in v:
            if any(('HUD' in x or 'alt kenar' in x or 'kenar' in x or 'orter' in x) for x in w): b.add(i - 1)
    return b
Q = [[round(a), round(b)] for a, b in PL]
for it in range(6):
    bad = hud_bad(Q) | {i for i in range(len(Q)) if not ok1(Q, i)}
    print('bad', sorted(i + 1 for i in bad), flush=True)
    if not bad: break
    for i in sorted(bad):
        best = None
        for dx in range(-int(R), int(R) + 1, 20):
            for dy in range(-int(R), int(R) + 1, 20):
                c = [Q[i][0] + dx, Q[i][1] + dy]; T = Q[:i] + [c] + Q[i + 1:]
                if not ok1(T, i) or not kum(T, i): continue
                if i in hud_bad(T): continue
                d = math.hypot(dx, dy)
                if best is None or d < best[0]: best = (d, c)
        if best: Q[i] = best[1]; print('G%d -> %s' % (i + 1, best[1]), flush=True)
        else: print('G%d: aday yok' % (i + 1), flush=True)
ok, msg = yuva(Q); print(ok, msg[:300]); print(';'.join('%d,%d' % tuple(p) for p in Q))
