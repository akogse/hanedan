# N384 rotusu: boyali plakayi kaydirir, lekeyi komsu dokuyla kapatir.
# python -X utf8 araclar/n382/rotus.py <cfg.py>   (koordinatlar 1536 px genislikli resim uzayinda). Resim HEAD'den okunur: tekrar kosulabilir.
# cfg: KEY; TASI={yuva_no: (dx, dy)}; DOLGU={yuva_no: (ox, oy)}; LEKE=[(x, y, r, ox, oy)]
import sys, os, io, re, json, subprocess, numpy as np, cv2
from PIL import Image
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
C = {}; exec(open(sys.argv[1], encoding='utf-8').read(), C); key = C['KEY']
p = R + '/kaynak/oyun.js'; s = open(p, 'rb').read().decode()
js = r"""const fs=require('fs'),src=fs.readFileSync('kaynak/oyun.js','utf8'); const i=src.indexOf('var TABLO = {'), j=src.indexOf('\n};',i)+3;
const T=new Function('b','window','location','URLSearchParams',src.slice(i,j)+';return TABLO')((x,y)=>({x,y}),{}, {search:''},URLSearchParams); const t=T['harita_'+process.argv[1]];
console.log(JSON.stringify({ex:t.ex||0,ey:t.ey||0,y0:t.y0,sw:t.sw,sh:t.sh,img:t.img,eyb:t.eyb===undefined?null:t.eyb,parca:(t.genis_parcalar||[]).map(q=>q.img),sp:t.spots.map(q=>[q.x,q.y]),yol:(t.paths||[]).map(P=>P.map(q=>[q.x,q.y]))}))"""
t = json.loads(subprocess.run(['node', '-e', js, key], capture_output=True, text=True, check=True, cwd=R).stdout)
def head(yol): return subprocess.run(['git', '-C', R, 'show', 'HEAD:' + yol], capture_output=True, check=True).stdout
adlar = t['parca'] or [t['img']]
par = [np.array(Image.open(io.BytesIO(head(f'assets/{a}.webp'))).convert('RGB')) for a in adlar]
ilk = np.concatenate(par, 1).astype(np.float32); im = ilk.copy(); H, Wd = im.shape[:2]; o = Wd / 1536.0
k = 2304 / t['sw']; gw = 2304 + 2 * t['ex'] * k; gh = (t['sh'] + t['ey'] + (t['ey'] if t['eyb'] is None else t['eyb'])) * k
zx = 1536 / gw; zy = H / o / gh; x0 = -t['ex'] * k; y0 = -t['y0'] * k - t['ey'] * k
yy, xx = np.mgrid[0:H, 0:Wd].astype(np.float32)
def yumusak(m, s_): return cv2.GaussianBlur(m.astype(np.float32), (0, 0), s_ * o)[:, :, None]
# 1) leke: komsu parca (ox, oy kadar oteden) yumusak daireyle, halka tonuna esitlenerek
for x, y, r, ox, oy in C.get('LEKE', []):
    m = np.zeros((H, Wd), np.float32); cv2.circle(m, (int(x * o), int(y * o)), int(r * o), 1.0, -1)
    src = cv2.remap(im, (xx + ox * o).astype(np.float32), (yy + oy * o).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = yumusak(m, r * .25)
    im = im * (1 - a) + src * a
# 2) plaka tasima: once butun eski yerler gercek zeminle kapatilir, sonra plakalar (ilk resimden) yeni yerlerine yapistirilir
tasi = dict(C.get('TASI', {})); DOLGU = C.get('DOLGU', {}); yeni_sp = {}
if C.get('TASI_JSON'):     # yuva_coz.py ciktisi: dunya birimi -> resim pikseli
    for n_, (dx, dy) in json.load(open(R + '/' + C['TASI_JSON'])).items(): tasi[int(n_)] = (dx * zx, dy * zy)
merkez = [((X - x0) * zx * o, (Y + 25 - y0) * zy * o) for X, Y in t['sp']]
BUYUK = C.get('BUYUK', 1.0)     # plakasi buyuk boyanmis haritada maske orani
def elips(cx, cy, a, b):
    a, b = a * BUYUK, b * BUYUK
    m = np.zeros((H, Wd), np.uint8); cv2.ellipse(m, (int(cx), int(cy)), (int(a * o), int(b * o)), 0, 0, 360, 255, -1); return m
dolu = sum((elips(cx, cy + 5 * o, 62, 46) > 0).astype(np.uint8) for cx, cy in merkez) > 0
for no, (dx, dy) in tasi.items(): dolu |= elips(merkez[no - 1][0] + dx * o, merkez[no - 1][1] + (dy + 5) * o, 62, 46) > 0
# N388: yol ne kaynak olabilir ne de ton olcusune girer (cimde yol kirintisi / pembe leke yapiyordu)
yolm = np.zeros((H, Wd), np.uint8)
for P in t['yol']:
    q_ = np.int32([[(X - x0) * zx * o, (Y - y0) * zy * o] for X, Y in P]); cv2.polylines(yolm, [q_], False, 255, int(2 * 62 * zx * o))
yolk = np.zeros((H, Wd), np.uint8)
for P in t['yol']:
    q_ = np.int32([[(X - x0) * zx * o, (Y - y0) * zy * o] for X, Y in P]); cv2.polylines(yolk, [q_], False, 255, int(2 * 50 * zx * o))
yolk = yumusak(yolk > 0, 2.5)
yolm = yolm > 0
ham = ilk.astype(np.uint8); gri = cv2.cvtColor(ham, cv2.COLOR_RGB2GRAY).astype(np.float32)
for no in tasi:
    cx, cy = merkez[no - 1]; cy += 5 * o
    m = elips(cx, cy, 56, 41); halka = (elips(cx, cy, 72, 56) > 0) & ~(elips(cx, cy, 58, 43) > 0) & ~dolu & ~yolm
    ic = m > 0; iy, ix = np.nonzero(ic); hy, hx = np.nonzero(halka)
    engel = dolu | yolm
    def uygun(ox, oy):
        for ys_, xs_ in ((iy, ix), (hy, hx)):
            u, v = xs_ + ox, ys_ + oy
            if len(u) and (u.min() < 0 or v.min() < 0 or u.max() >= Wd or v.max() >= H): return False
        return not engel[iy + oy, ix + ox].any() and not yolm[hy + oy, hx + ox].any()
    if no in DOLGU: ox, oy = int(DOLGU[no][0] * o), int(DOLGU[no][1] * o)
    else:                  # en benzer cevre + en sade ic: halka farki + ic sapmanin cevreye farki
        hs = gri[hy, hx].std() if len(hy) else 20; aday = []
        for ox in range(int(-300 * o), int(301 * o), max(4, int(12 * o))):
            for oy in range(int(-200 * o), int(201 * o), max(4, int(12 * o))):
                if not uygun(ox, oy): continue
                f = np.abs(ilk[hy + oy, hx + ox] - ilk[hy, hx]).mean() if len(hy) else 0
                aday.append((f + abs(gri[iy + oy, ix + ox].std() - hs) + np.hypot(ox, oy) * .03 / o, ox, oy))
        assert aday, f'yuva {no}: temiz zemin yok'; _, ox, oy = min(aday)
    src = cv2.remap(ilk, (xx + ox).astype(np.float32), (yy + oy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    if len(hy): src = src + (np.median(ilk[hy, hx], 0) - np.median(src[hy, hx], 0))
    a = yumusak(ic, 4) * (1 - yolk); im = im * (1 - a) + np.clip(src, 0, 255) * a      # dolgu yol boyasina gecmez
for no, (dx, dy) in tasi.items():
    cx, cy = merkez[no - 1]
    a = yumusak(elips(cx, cy + 4 * o, 53, 37) > 0, 2.5)
    M_ = np.float32([[1, 0, dx * o], [0, 1, dy * o]])
    a2 = cv2.warpAffine(a[:, :, 0], M_, (Wd, H))[:, :, None]
    kaydir = cv2.warpAffine(ilk, M_, (Wd, H), borderMode=cv2.BORDER_REFLECT)
    im = im * (1 - a2) + kaydir * a2
    X, Y = t['sp'][no - 1]; yeni_sp[no] = (round(X + dx / zx), round(Y + dy / zy))
yeni = np.clip(im, 0, 255).astype(np.uint8)
x = 0
for a_, q in zip(adlar, par):
    Image.fromarray(yeni[:, x:x + q.shape[1]]).save(R + f'/assets/{a_}.webp', quality=90, method=5); x += q.shape[1]
# canli video varsa degisen yerde video kapatilir
mv = re.search(r'\n  %s: \["([^"]+)", "([^"]+)"\]' % t['img'], s)
if mv:
    mp = mv.group(2); mk = cv2.imdecode(np.frombuffer(head(mp), np.uint8), -1)
    d_ = cv2.dilate((np.abs(yeni.astype(np.float32) - ilk).max(2) > 12).astype(np.uint8), np.ones((int(20 * o) | 1,) * 2))
    ex_, ey_ = int(t['ex'] * Wd * k / gw), int(t['ey'] * H * k / gh); d_ = d_[ey_:H - ey_, ex_:Wd - ex_]
    d_ = cv2.resize(d_, (mk.shape[1], mk.shape[0]), interpolation=0); mk[d_ > 0] = 0; cv2.imwrite(R + '/' + mp, mk)
if yeni_sp:
    i = s.index(f'harita_{key}: {{'); a_ = s.index('spots: [', i) + len('spots: ['); b_ = s.index('],', a_)
    L = re.findall(r'b\((-?[\d.]+), (-?[\d.]+)\)', s[a_:b_]); assert len(L) == len(t['sp']), 'yuva listesi okunamadi'
    for no, (X, Y) in yeni_sp.items(): L[no - 1] = (str(X), str(Y))
    s = s[:a_] + ', '.join('b(%s, %s)' % q for q in L) + s[b_:]; open(p, 'wb').write(s.encode())
print(key, 'tamam', yeni_sp)
