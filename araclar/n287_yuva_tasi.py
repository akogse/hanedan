# N287: kod ile yuva tasima onerisi (sayi sabit, yalniz yer). python araclar/n287_yuva_tasi.py <harita_anahtari> <tasinacak_indeksler(1 tabanli)>[ <hedef x,y> ...]
# Model: okcu menzili elips hypot(dx, dy*1.15) <= 300; kapsama = yol ornek noktalarinin (12 birim) menzilde orani. Kisit: diger yuvalara >=150, yol cizgisine >=110, kale kutusu (+60), alan bandi icinde.
import json, math, os, subprocess, sys
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JS = r"""const fs=require('fs');const src=fs.readFileSync(process.argv[1],'utf8').split('\n');
let i0=src.findIndex(l=>l.startsWith('var TABLO = {')),i1=src.findIndex((l,i)=>i>i0&&l.startsWith('};'));
const b=(x,y)=>({x,y});const T=eval('('+src.slice(i0,i1+1).join('\n').replace('var TABLO = ','').replace(/;\s*$/,'')+')');
console.log(JSON.stringify(T[process.argv[2]]));"""
k = sys.argv[1]; r = subprocess.run(['node', '-e', JS, os.path.join(KOK, 'kaynak', 'oyun.js'), 'harita_' + k], capture_output=True, text=True); T = json.loads(r.stdout)
def samp(P):
    o = []
    for a, c in zip(P, P[1:]):
        n = max(1, int(math.hypot(c['x'] - a['x'], c['y'] - a['y']) / 12))
        o += [(a['x'] + (c['x'] - a['x']) * i / n, a['y'] + (c['y'] - a['y']) * i / n) for i in range(n)]
    return [p for p in o if p[0] > 0]
S = [p for P in T['paths'] for p in samp(P)]; sp = [(q['x'], q['y']) for q in T['spots']]
cov = lambda q: 100 * sum(1 for p in S if math.hypot(p[0] - q[0], (p[1] - q[1]) * 1.15) <= 300) / len(S)
ank = T.get('ankraj') or T.get('castle'); G = T.get('kale', 440)
kut = (ank['x'] - 0.115 * G - 130, ank["y"] - 0.9 * G - 130, ank["x"] + 0.88 * G + 130, ank["y"] + 0.1 * G + 130)
ic = lambda q: kut[0] <= q[0] <= kut[2] and kut[1] <= q[1] <= kut[3]
print('yuva sayisi', len(sp), 'kale kutusu', [round(v) for v in kut]); print('mevcut kapsama', [f'{i+1}:{cov(q):.0f}' for i, q in enumerate(sp)]); print('kale kutusunda:', [i + 1 for i, q in enumerate(sp) if ic(q)])
tas = [int(x) for x in sys.argv[2].split(',')] if len(sys.argv) > 2 else []; hedef = {}
for a in sys.argv[3:]: x, y = a.split(','); hedef[len(hedef)] = (float(x), float(y))
y0, y1 = T['alan']; yeni = list(sp)
YMIN = float(os.environ.get('YMIN', 0)); y0 = max(y0, YMIN - 60)   # N287: ust plakalar HUD altina: YMIN ortam degiskeni (dunya y alt siniri)
for j, idx in enumerate(tas):
    others = [q for i, q in enumerate(yeni) if i != idx - 1]; best = None
    cand = [hedef[j]] if j in hedef else [(x, y) for x in range(100, 2250, 12) for y in range(int(y0) + 60, int(y1) - 60, 12)]
    for q in cand:
        if ic(q) or any(math.hypot(q[0] - o[0], q[1] - o[1]) < 190 for o in others) or not (70 if j in hedef else 110) <= min(math.hypot(q[0] - p[0], q[1] - p[1]) for p in S) <= 150: continue   # N287: yola 70-150 (kol B 'gecerli yesil' kurali)
        c = cov(q)
        if best is None or c > best[0]: best = (c, q)
    print(f'yuva {idx}: {sp[idx-1]} (%{cov(sp[idx-1]):.0f}) -> {best[1] if best else None} (%{best[0]:.0f})' if best else f'yuva {idx}: aday yok')
    if best: yeni[idx - 1] = best[1]
print('YENI spots: [' + ', '.join(f'b({round(q[0])}, {round(q[1])})' for q in yeni) + ']')
print('yeni kapsama', [f'{i+1}:{cov(q):.0f}' for i, q in enumerate(yeni)])
print('yol mesafesi (mevcut)', [f'{i+1}:{min(math.hypot(q[0]-p[0],q[1]-p[1]) for p in S):.0f}' for i, q in enumerate(sp)])
print('yol mesafesi (yeni)', [f'{i+1}:{min(math.hypot(q[0]-p[0],q[1]-p[1]) for p in S):.0f}' for i, q in enumerate(yeni)])
