# N382: boyali yol ucunu yeniden cizer: eski ucu temiz zeminle kapatir, duz yol parcasindan alinan dokuyu bezier boyunca serer, TABLO yollarinin kuyrugunu ayni egriye baglar.
# python -X utf8 araclar/n382/yol_ucu.py <cfg.py>   (koordinatlar 1536 px genislikli resim uzayinda). Resim HEAD'den okunur: tekrar kosulabilir.
import sys, os, io, re, json, subprocess, numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = {}; exec(open(sys.argv[1], encoding='utf-8').read(), C); key = C['KEY']
p = R + '/kaynak/oyun.js'; s = open(p, 'rb').read().decode()
js = r"""const fs=require('fs'),src=fs.readFileSync('kaynak/oyun.js','utf8'); const i=src.indexOf('var TABLO = {'), j=src.indexOf('\n};',i)+3;
const T=new Function('b','window','location','URLSearchParams',src.slice(i,j)+';return TABLO')((x,y)=>({x,y}),{}, {search:''},URLSearchParams); const t=T['harita_'+process.argv[1]];
console.log(JSON.stringify({ex:t.ex||0,ey:t.ey||0,y0:t.y0,sw:t.sw,sh:t.sh,img:t.img,parca:(t.genis_parcalar||[]).map(q=>q.img),eyb:t.eyb===undefined?null:t.eyb}))"""
t = json.loads(subprocess.run(['node', '-e', js, key], capture_output=True, text=True, check=True, cwd=R).stdout)
REF = os.environ.get('N382_REF', 'HEAD')       # resmin okundugu islem
def head(yol): return subprocess.run(['git', '-C', R, 'show', f'{REF}:{yol}'], capture_output=True, check=True).stdout
adlar = t['parca'] or [t['img']]
par = [np.array(Image.open(io.BytesIO(head(f'assets/{a}.webp'))).convert('RGB')) for a in adlar]
im = np.concatenate(par, 1).astype(np.float32)
H, Wd = im.shape[:2]; o = Wd / 1536.0
k = 2304 / t['sw']; gw = 2304 + 2 * t['ex'] * k; gh = (t['sh'] + t['ey'] + (t['ey'] if t['eyb'] is None else t['eyb'])) * k
zx = 1536 / gw; zy = H / o / gh; x0 = -t['ex'] * k; y0 = -t['y0'] * k - t['ey'] * k
ilk = im.copy(); yy, xx = np.mgrid[0:H, 0:Wd].astype(np.float32)
# 1) eski uc: temiz zemin (kaydirilmis kopya), yumusak kenar
for poli, (dx, dy) in C.get('SIL', []):
    m = np.zeros((H, Wd), np.float32); cv2.fillPoly(m, [(np.array(poli) * o).astype(np.int32)], 1.0); m = cv2.GaussianBlur(m, (0, 0), 7 * o)[:, :, None]
    src = cv2.remap(ilk, xx + dx * o, yy + dy * o, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    halka = (cv2.dilate((m[:, :, 0] > .5).astype(np.uint8), np.ones((int(30 * o) | 1,) * 2)) > 0) & (m[:, :, 0] < .05)
    kaynak = (cv2.dilate((m[:, :, 0] > .5).astype(np.uint8), np.ones((int(30 * o) | 1,) * 2)) > 0)
    fark = np.median(ilk[halka], 0) - np.median(src[kaynak], 0)
    im = im * (1 - m) + np.clip(src + fark * C.get('TON_UY', 0.5), 0, 255) * m
# 2) yol: bezier boyunca doku
(ax, ay), (bx, by), yari = C['ORNEK']                          # duz yol parcasi: iki uc (orta cizgi) + yari genislik
a, b = np.array((ax, ay)) * o, np.array((bx, by)) * o; L = np.linalg.norm(b - a); u = (b - a) / L; nr = np.array((-u[1], u[0])); hw = yari * o
P0, P1, P2, P3 = (np.array(q, float) * o for q in C['BEZIER']); tt = np.linspace(0, 1, 500)[:, None]
E = (1 - tt) ** 3 * P0 + 3 * (1 - tt) ** 2 * tt * P1 + 3 * (1 - tt) * tt * tt * P2 + tt ** 3 * P3
S = np.r_[0, np.cumsum(np.hypot(*np.diff(E, axis=0).T))]; T_ = np.gradient(E, axis=0); T_ /= np.hypot(*T_.T)[:, None]; N_ = np.stack([-T_[:, 1], T_[:, 0]], 1)
pay = int(hw * 2.2); X0, X1 = max(0, int(E[:, 0].min()) - pay), min(Wd, int(E[:, 0].max()) + pay); Y0, Y1 = max(0, int(E[:, 1].min()) - pay), min(H, int(E[:, 1].max()) + pay)
gx, gy = xx[Y0:Y1, X0:X1], yy[Y0:Y1, X0:X1]; best = np.full(gx.shape, 1e12, np.float32); U = np.zeros_like(gx); V = np.zeros_like(gx)
for i in range(len(E)):
    ddx, ddy = gx - E[i, 0], gy - E[i, 1]; d2 = ddx * ddx + ddy * ddy; w = d2 < best; best[w] = d2[w]; U[w] = S[i]; V[w] = (ddx * N_[i, 0] + ddy * N_[i, 1])[w]
tek = np.abs((U % (2 * L * .96)) - L * .96) + L * .02           # ileri-geri tekrar: dikis yok
genis = C.get('GENIS', 1.0)
# kopru agzina dogru yol genisler (agzin >= %90'i dolsun): son 120 px icinde AGIZ_GENIS katina
genis = genis * (1 + (C.get('AGIZ_GENIS', 1.0) - 1) * np.clip((U - (S[-1] - C.get('YELPAZE', 120) * o)) / (C.get('YELPAZE', 120) * .6 * o), 0, 1)); Vn = V / genis
mx = (a[0] + u[0] * tek + nr[0] * Vn).astype(np.float32); my = (a[1] + u[1] * tek + nr[1] * Vn).astype(np.float32)
doku = cv2.remap(ilk, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
if 'OZ' in C:
    # N388: agiz oncesi yelpaze: yolun ozu DOGAL boyda (esnetmeden, aynali katlanarak) serilir; acik kenar bandi agza girmez
    oz = hw * C['OZ']; Vf = np.abs((V + oz) % (4 * oz) - 2 * oz) - oz
    d2_ = cv2.remap(ilk, (a[0] + u[0] * tek + nr[0] * Vf).astype(np.float32), (a[1] + u[1] * tek + nr[1] * Vf).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    w_ = np.clip((U - (S[-1] - 75 * o)) / (45 * o), 0, 1)[:, :, None]; doku = doku * (1 - w_) + d2_ * w_
ng = cv2.GaussianBlur(np.random.default_rng(3).normal(size=gx.shape).astype(np.float32), (0, 0), 4 * o); ng /= ng.std()
al = np.clip((1.0 - np.sqrt(best) / (hw * genis) + ng * .07) / .28 + .1, 0, 1) * np.clip(U / (30 * o), 0, 1)
al = cv2.GaussianBlur(al.astype(np.float32), (0, 0), 1.2 * o)[:, :, None]
im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - al) + doku * al
yeni = np.clip(im, 0, 255).astype(np.uint8); x_ = 0
for a_, q_ in zip(adlar, par):
    Image.fromarray(yeni[:, x_:x_ + q_.shape[1]]).save(R + f'/assets/{a_}.webp', quality=90, method=5); x_ += q_.shape[1]
# canli video varsa degisen yerde video kapatilir (eski yol ustte gorunmesin)
img_ = t['img'].replace('tablo_', 'tablo_')
mv = re.search(r'\n  %s: \["([^"]+)", "([^"]+)"\]' % t['img'], s)
if mv:
    mp = mv.group(2); mk = cv2.imdecode(np.frombuffer(head(mp), np.uint8), -1)
    d_ = cv2.dilate((np.abs(yeni.astype(np.float32) - ilk).max(2) > 12).astype(np.uint8), np.ones((int(20 * o) | 1,) * 2))
    ex_, ey_ = int(t['ex'] * Wd * k / gw), int(t['ey'] * H * k / gh); d_ = d_[ey_:H - ey_, ex_:Wd - ex_]
    d_ = cv2.resize(d_, (mk.shape[1], mk.shape[0]), interpolation=0); mk[d_ > 0] = 0; cv2.imwrite(R + '/' + mp, mk); print('video maske guncellendi', mp)
# 3) yollar: P0'a en yakin noktadan sonrasi egri
i = s.index(f'harita_{key}: {{'); a_ = s.index('paths: [[', i) + len('paths: [['); b_ = s.index(']],', a_); yo = s[a_:b_].split('], [')
W = lambda q: (q[0] / o / zx + x0, q[1] / o / zy + y0)
kuyruk = [W(q) for q in E[::25]] + [W(E[-1])]; yn = []
for y in yo:
    P = [(float(x), float(v)) for x, v in re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)', y)]
    w0 = W(E[0]); n = min(range(len(P)), key=lambda j: (P[j][0] - w0[0]) ** 2 + (P[j][1] - w0[1]) ** 2)
    yn.append(', '.join('b(%d, %d)' % (round(x), round(v)) for x, v in P[:n] + kuyruk))
s = s[:a_] + '], ['.join(yn) + s[b_:]; open(p, 'wb').write(s.encode())
print(key, 'tamam', len(yn), 'yol')
