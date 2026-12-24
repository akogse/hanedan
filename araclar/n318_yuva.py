# N318: yuva listesi degerlendirme (kol A). Kullanim: python -X utf8 -E araclar/n318_yuva.py <stage_key> "x,y;x,y;..." ; t270 araclarini YALNIZ OKUR (bytecode yazmaz).
import sys, os, math, json
os.environ['PYTHONDONTWRITEBYTECODE'] = '1'; sys.dont_write_bytecode = True
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); sys.path.insert(0, os.path.join(SP, 't270', 'araclar'))
import yuva_yarar as Y, harita_denetim as HD, bplus_model as BM, e_paketi_uret as E, duzeltme_olc as DO, n280_kapsama as K
key = sys.argv[1]; hk = 'harita_' + key; d = dict(HD.veri()[hk]); T = E.tablo()
pl = [tuple(map(float, s.split(','))) for s in sys.argv[2].split(';')]
if os.environ.get('N318_YOL'):
    _o = json.load(open(os.environ['N318_YOL'])); d['paths'] = _o['paths']; d['castle'] = tuple(_o['castle']); d['ankraj'] = tuple(_o['ankraj'])
    _hd = HD.veri(); _hd[hk] = d
    HD.veri = lambda *a, **k: _hd
yol = {}
for i, p in enumerate(d['paths']):
    c = Y.TY.catmull(p) if len(p) > 3 else p; out = []
    for a, b in zip(c, c[1:]):
        n = max(1, int(math.dist(a, b) // 12)); out += [(a[0] + (b[0] - a[0]) * t / n, a[1] + (b[1] - a[1]) * t / n) for t in range(n)]
    yol[i] = out + [tuple(c[-1])]
kb = None
if d.get('ankraj'):
    G = d.get('kale') or 440; ax, ay = d['ankraj']; kb = (ax - 0.115 * G, ay - 0.915 * G, ax + 0.885 * G, ay + 0.085 * G)
def need(dx, d0, dxe): return d0 - (d0 - 126.0) * dx / dxe if dx < dxe else 0.0
sert = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if (abs(pl[i][0]-pl[j][0]) < 60 and abs(pl[i][1]-pl[j][1]) < need(abs(pl[i][0]-pl[j][0]), 150, 60)) or (abs(pl[i][0]-pl[j][0]) < 80 and abs(pl[i][1]-pl[j][1]) < need(abs(pl[i][0]-pl[j][0]), 180, 80))]
kum = [(i + 1, j + 1) for i in range(len(pl)) for j in range(i + 1, len(pl)) if math.hypot((pl[i][0]-pl[j][0]) / 250.0, (pl[i][1]-pl[j][1]) / 126.0) < 1.0]
r = BM.tum(T, hk, spots=pl); bad = {a: v['bad'] for a, v in r.items() if v['bad']}; m3 = {a: v['m3px'] for a, v in r.items() if v['m3px'] > 0}
bos = DO.g8h(pl, yol, kb, ())
dd = dict(d, spots=[tuple(q) for q in pl]); a = K.analiz(dd, Y.menziller(), [])
print('n', len(pl), 'SERT', sert, 'kum250', kum, 'bant', bad, 'hud_m3', m3, 'g8h', len(bos), bos[:4])
print('kapsama_min', a['ozet']['kapsama_min'], 'korumasiz', len(a['korumasiz']), 'uzak', [y['no'] for y in a['yuvalar'] if y['kapsama_pct'] <= 0 or y['yola_uzaklik'] > K.YOL_UZAK], 'eksik_aday', [(e['x'], e['y']) for e in a['eksik_aday'] if e.get('aday')][:4])
