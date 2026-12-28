# 28 Ara: yandan kapili kalelerde yere dusen golge ve ot etegi kalenin OYUNDAKI yerine (TABLO.yan) gore yeniden uretilir. Kale sonradan kaydirilmis, golge eski yerinde kalmisti: kale havada duruyordu.
# Resimdeki sonraki duzeltmeler korunur: resim *= yeni_golge / eski_golge. python kale_otur.py [stage4_tam ...]
import sys, os, re, json, numpy as np, cv2
K = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); src = open(K + '/araclar/kale_yan/uret.py', encoding='utf-8').read().split("if __name__=='__main__':")[0]
src = src.replace('((15+6*n1+4.5*n2+3*ay)*u-d)', '((ETEK+OY*n1+4.5*n2+3*ay)*u-d)').replace("open(KY+'gecis_yer.txt','a').write", "YER.append")
U = {'__file__': K + '/araclar/kale_yan/uret.py', 'ETEK': 15, 'OY': 6, 'YER': []}; exec(src, U); ES = json.load(open(K + '/araclar/n389/eski_yer.json')) if os.path.exists(K + '/araclar/n389/eski_yer.json') else {}
KAY = json.loads(os.environ.get('KAY', '{}'))
CIK = {}; asil_yaz = U['yaz']; U['yaz'] = lambda p, i, q=92: CIK.__setitem__(os.path.basename(p), i); U['ek'](); H = U['HRT']
p = K + '/kaynak/oyun.js'; s = open(p, 'rb').read().decode()
for k in (sys.argv[1:] or list(H)):
    i = s.index(f'  harita_{k}: {{'); m = re.compile(r'yan: \{ x: ([\d.]+), y: ([\d.]+), g: ([\d.]+), ton: (\w+), gecis: \{ img: "(\w+)", x: [\d.]+, y: [\d.]+, w: [\d.]+, h: [\d.]+ \} \}').search(s, i)
    x, y, g = map(float, m.groups()[:3]); y = y - (12 if False else 0); h = H[k]; e = ES.get(k) or [h['F'][0], h['F'][1], h['g'], .55]; ES.setdefault(k, e)
    U['ETEK'], U['OY'] = 15, 6; h['F'], h['g'] = (e[0], e[1]), e[2]; U['harita'](k, golge=e[3]); a = CIK[h['img'] + '.webp'].astype(np.float32); eskiY = U['YER'][-1].split()
    # oyunda kale (yan.y) ile uretim F.y arasindaki sabit fark: gecis katmaninin iki yerinden okunur
    fy = float(re.search(r'gecis: \{ img: "\w+", x: ([\d.]+), y: ([\d.]+)', s[m.start():])[2]) - float(eskiY[2]); fx = float(re.search(r'gecis: \{ img: "\w+", x: ([\d.]+)', s[m.start():])[1]) - float(eskiY[1])
    kx, ky = KAY.get(k, [0, 0]); fx += kx; fy += ky
    U['ETEK'], U['OY'] = 30, 11; h['F'] = (e[0] + fx, e[1] + fy); U['harita'](k, golge=.27); b = CIK[h['img'] + '.webp'].astype(np.float32); Y = U['YER'][-1].split()
    c = cv2.imread(K + f"/assets/{h['img']}.webp").astype(np.float32); o = (b + 4) / (a + 4); n = np.where(np.abs(b - a) > .6, c * cv2.GaussianBlur(o, (0, 0), 1.2), c)
    asil_yaz(K + f"/assets/{h['img']}.webp", n.clip(0, 255).astype(np.uint8), 93); asil_yaz(K + f'/assets/gecis_{k}.webp', CIK[f'gecis_{k}.webp'], 88); ES[k] = [e[0] + fx, e[1] + fy, e[2], .27]
    t = m[0]; t2 = re.sub(r'(gecis: \{ img: "\w+", ).*', lambda q: q[1] + f'x: {Y[1]}, y: {Y[2]}, w: {Y[3]}, h: {Y[4]} }} }}', t); t2 = re.sub(r'yan: \{ x: [\d.]+, y: [\d.]+', f'yan: {{ x: {x + kx:g}, y: {y + ky:g}', t2); s = s[:m.start()] + t2 + s[m.end():]; print(k, 'kayma', round(fx, 1), round(fy, 1), 'yan', x, y, 'F', e[:2], flush=True)
json.dump(ES, open(K + '/araclar/n389/eski_yer.json', 'w')); open(p, 'wb').write(s.encode())
