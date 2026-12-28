# 28 Ara: 1, 3, 4. bolum resimleri ASIL boyamadan (git ea4fba813) yeniden kurulur; ust uste yamalar yolu inceltmis, agac/leke birakmisti.
# Yalniz yeri degisen plakaya dokunulur: eski yeri plaka boyunda elipsle komsu cayirdan kapatilir (yola degmez), plaka yeni yerine konur.
# python araclar/n389/asildan.py <plakalarin dogru yerde oldugu surum>
import cv2, numpy as np, subprocess, sys, re, json, os
from scipy.optimize import linear_sum_assignment as LSA
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); A = K + '/assets/'
H = {'stage1_tam': (['tablo_stage1_tam_e_a', 'tablo_stage1_tam_e_b'], (72, 836, 4.3136), (122, 68), [(511,50),(564,112),(695,68),(691,152),(423,193),(564,197),(367,248),(716,233),(511,275),(632,300),(445,317)]),
     'stage1_donus': (['tablo_stage1_donus_e'], (445, 380, 2.0209), (98, 58), [(578,275),(768,331),(1006,269),(992,420),(760,470),(535,455),(438,550),(731,618),(876,660),(629,675),(1024,563)]),
     'stage2_donus': (['tablo_stage2_donus_e'], (387, 709, 2.9445), (107, 61), [(689,32),(477,141),(651,169),(381,217),(590,243),(527,279),(723,294),(815,322),(598,356)])}
def al(r, L):
    return np.concatenate([cv2.imdecode(np.frombuffer(subprocess.run(['git', '-C', K, 'show', f'{r}:assets/{f}.webp'], capture_output=True, check=True).stdout, np.uint8), 1) for f in L], 1)
js = r"""const fs=require('fs'),src=fs.readFileSync('/tmp/h/oyun_surum.js','utf8'); const i=src.indexOf('var TABLO = {'), j=src.indexOf('\n};',i)+3;
const T=new Function('b','window','location','URLSearchParams',src.slice(i,j)+';return TABLO')((x,y)=>({x,y}),{}, {search:''},URLSearchParams); const t=T['harita_'+process.argv[1]];
console.log(JSON.stringify({ex:t.ex||0,ey:t.ey||0,y0:t.y0,sw:t.sw,sh:t.sh,eyb:t.eyb===undefined?null:t.eyb,sp:t.spots.map(q=>[q.x,q.y]),yol:t.paths.map(P=>P.map(q=>[q.x,q.y]))}))"""
KAY = {'stage1_tam': {3: None}, 'stage1_donus': {1: (0, 20)}, 'stage2_donus': {1: (8, -16)}}   # son dokunus (resim pikseli); None: plaka asil yerinde kalir
open('/tmp/h/oyun_surum.js', 'wb').write(subprocess.run(['git', '-C', K, 'show', sys.argv[1] + ':kaynak/oyun.js'], capture_output=True, check=True).stdout)
for key, (L, (ox, oy, ol), (a, b), YER) in H.items():
    t = json.loads(subprocess.run(['node', '-e', js, key], capture_output=True, text=True, check=True, cwd=K).stdout)
    O, S = al('ea4fba813', L), al(sys.argv[1], L); h, w = O.shape[:2]
    k = 2304 / t['sw']; gw = 2304 + 2 * t['ex'] * k; gh = (t['sh'] + t['ey'] + (t['ey'] if t['eyb'] is None else t['eyb'])) * k; f = lambda X, Y: ((X + t['ex'] * k) * w / gw, (Y + t['y0'] * k + t['ey'] * k) * h / gh)
    T = [f(X, Y + 25) for X, Y in t['sp']]; E = [(ox + x * ol, oy + y * ol) for x, y in YER]
    D = np.array([[np.hypot(p[0] - q[0], p[1] - q[1]) for q in E] for p in T]); C = []
    for i, j in zip(*LSA(D)):      # asil yeri: dogru surumdeki plakayla birebir hizalanir
        x, y = map(round, T[i]); P = S[y - b:y + b, x - a:x + a]; ex, ey = map(round, E[j]); r = 46; B = O[ey - b - r:ey + b + r, ex - a - r:ex + a + r]
        m = cv2.matchTemplate(B, P, cv2.TM_CCOEFF_NORMED); _, v, _, q = cv2.minMaxLoc(m); C.append((i, (x, y), (ex - r + q[0], ey - r + q[1]), v))
    sp = t['sp']; js_ = open(K + '/kaynak/oyun.js', 'rb').read().decode(); at = js_.index('spots: [', js_.index(f'  harita_{key}: {{')); so = js_.index('],', at)
    for n, (i, hd, asil, v) in enumerate(C):
        if i + 1 in KAY[key]:
            d = KAY[key][i + 1]; yn = asil if d is None else (hd[0] + d[0], hd[1] + d[1]); C[n] = (i, yn, asil, v); sp[i] = [round(sp[i][0] + (yn[0] - hd[0]) * gw / w), round(sp[i][1] + (yn[1] - hd[1]) * gh / h)]; print(key, i + 1, '->', sp[i])
    js_ = js_[:at] + 'spots: [' + ', '.join('b(%g, %g)' % tuple(q) for q in sp) + js_[so:]; open(K + '/kaynak/oyun.js', 'wb').write(js_.encode()); T = [c[1] for c in C]
    yol = np.zeros((h, w), np.uint8)
    for p in t['yol']: cv2.polylines(yol, [np.int32([f(*q) for q in p])], False, 255, int(118 * w / gw))
    dolu = yol > 0
    for x, y in E + T: cv2.ellipse(z := np.zeros((h, w), np.uint8), (int(x), int(y)), (a + 12, b + 14), 0, 0, 360, 1, -1); dolu |= z > 0
    el = lambda s, ka=0: cv2.GaussianBlur(cv2.ellipse(np.zeros((2 * b + 68, 2 * a + 68), np.uint8), (a + 34, b + 34), (a + ka, b + ka), 0, 0, 360, 255, -1), (0, 0), s)
    N = O.copy(); gri = cv2.cvtColor(O, cv2.COLOR_BGR2GRAY).astype(np.float32); G = [c for c in C if np.hypot(c[1][0] - c[2][0], c[1][1] - c[2][1]) > 5]; print(key, 'benzerlik', [round(c[3], 2) for c in C], 'tasinan', [(c[0] + 1, c[1][0] - c[2][0], c[1][1] - c[2][1]) for c in G], flush=True)
    Rb, Ra = b + 34, a + 34
    for i, _, (x, y), _ in G:
        ka = next((q for q in (22, 18, 14, 10, 6, 3) if not (yol[y - Rb:y + Rb, x - Ra:x + Ra] > 0)[el(.1, q) > 128].any()), 3); hal = np.clip(el(1, ka + 10)[..., None] / 255. - el(1, ka)[..., None] / 255., 0, 1) * (yol[y - Rb:y + Rb, x - Ra:x + Ra, None] == 0); cev = O[y - Rb:y + Rb, x - Ra:x + Ra]; ort = (cev * hal).sum((0, 1)) / hal.sum(); en = None
        for dy in range(-700, 701, 14):
            for dx in range(-900, 901, 18):
                X, Y = x + dx, y + dy
                if X - Ra < 0 or Y - Rb < 0 or X + Ra > w or Y + Rb > h or dolu[Y - Rb:Y + Rb, X - Ra:X + Ra].any(): continue
                p = O[Y - Rb:Y + Rb, X - Ra:X + Ra]; g = gri[Y - Rb:Y + Rb, X - Ra:X + Ra]; kb = cv2.resize(g, (6, 3), interpolation=3)
                m_ = .6 * np.abs(p.reshape(-1, 3).mean(0) - ort).sum() + 4 * kb.std() + 1.5 * g.std() + .15 * (g.max() - g.mean()) + .5 * (g.mean() - np.percentile(g, 1)) + np.hypot(dx, dy) * .008
                if en is None or m_ < en[0]: en = (m_, X, Y)
        X, Y = en[1:]; m = el(.1, ka); m[m < 128] = 0; N = cv2.seamlessClone(O[Y - Rb:Y + Rb, X - Ra:X + Ra].copy(), N, m, (x, y), cv2.NORMAL_CLONE)
    for i, (tx, ty), (x, y), _ in G:
        m = el(1.6, -1)[..., None] / 255.; N[ty - Rb:ty + Rb, tx - Ra:tx + Ra] = (O[y - Rb:y + Rb, x - Ra:x + Ra] * m + N[ty - Rb:ty + Rb, tx - Ra:tx + Ra] * (1 - m)).round().astype(np.uint8)
    fark = cv2.absdiff(N, O).max(2) > 20; ayrik = fark & (yol > 0); print('  yolda degisen piksel', int(ayrik.sum()))
    x = 0
    for q in L: n = cv2.imread(A + q + '.webp').shape[1]; cv2.imwrite(A + q + '.webp', N[:, x:x + n], [cv2.IMWRITE_WEBP_QUALITY, 92]); x += n
    y0, x0 = int(oy), int(ox); cv2.imwrite(f'/tmp/h/a_{key}.jpg', cv2.resize(N, None, fx=.42 if w > 4000 else .5, fy=.42 if w > 4000 else .5, interpolation=3)[int(h * .1):int(h * .36)] if 0 else cv2.resize(N[int(h * .22):int(h * .72), int(w * .12):int(w * .75)], (1500, int(1500 * h * .5 / (w * .63))), interpolation=3), [1, 90])
