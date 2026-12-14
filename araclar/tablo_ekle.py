# Yeni (ya da düzeltilmiş) tek tablo haritayı oyuna ekler.
#  python3 araclar/tablo_ekle.py NO resim.png [NO resim.png ...]
#  NO: araclar/bekleyen/olcum/veri.py anahtarı (ör. 12 -> harita_stage4_donus). Yol noktaları veri.py'den (ekran 1024x683, x1.5 = resim).
# Yapar: resmi assets/tablo_<ad>.webp (3072x2048) yazar, zt'ye ekler, TABLO'ya girdi ekler/yeniler (yollar, kale, canlı ışıklar),
# yuva sayısı eski bölümle aynı; yuvaları sonra araclar/tablo_yerlesim.py --yalniz <anahtar> --yaz kurar.
import sys, os, re, json
import numpy as np, cv2
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(KOK, 'araclar', 'bekleyen', 'olcum'))
from veri import D
ESKI = json.load(open(os.path.join(KOK, 'araclar', 'bekleyen', 'olcum', 'eski.json')))
K = 1.5; Y0 = 160; UE = 1296
ISIK_ELLE = {'30': [(104, 232, 'r'), (1424, 172, 'b'), (94, 942, 'y'), (1414, 972, 'g'), (614, 532, 'p')]}
RENK = {'y': 8257418, 'b': 9425151, 'r': 16734778, 'g': 10354506, 'p': 12611839, 'a': 16765562, 'o': 16742938}


def dunya(p):
    return (round(p[0] * 1.5 * K), round((p[1] * 1.5 - Y0) * K))


def yollar(no):
    key, Ys, ek = D[no]
    G0 = ek.get('kale', 540); W = []
    for Y in Ys:
        P = [dunya(p) for p in Y]
        cx, cy = P[-1]
        P[-1] = (round(cx - 0.3 * G0), round(cy + 0.3 * G0))
        x0, y0 = P[0]
        if x0 < 40: P = [(-90, y0)] + [p for p in P if p[0] > 0 or p is P[0]]
        elif y0 < 200: P = [(x0 + (x0 - P[1][0]) * 2, y0 - 120)] + P
        elif y0 > UE - 30: P = [(x0, UE + 90)] + P
        Q = [P[0]]
        for p in P[1:]:
            if p != Q[-1]: Q.append(p)
        W.append(Q)
    return W


def yol_ornek(P, adim=10):
    o = []
    for (x0, y0), (x1, y1) in zip(P, P[1:]):
        n = max(1, int(((x1 - x0) ** 2 + (y1 - y0) ** 2) ** 0.5 / adim))
        o += [(x0 + (x1 - x0) * t / n, y0 + (y1 - y0) * t / n) for t in range(n)]
    return o


def isiklar(im, W=()):
    """resimdeki ateş/fener (sıcak, parlak küçük lekeler) ve büyülü ışıklar (doygun parlak lekeler): resim pikseli"""
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV).astype(int)
    b, g, r = [im[..., i].astype(int) for i in range(3)]
    sicak = ((r > 225) & (g > 110) & (b < 120) & (r - b > 110)).astype(np.uint8)
    sicak[:150] = 0  # gökyüzü (gün batımı) değil
    n, lab, st, cen = cv2.connectedComponentsWithStats(cv2.dilate(sicak, np.ones((9, 9), np.uint8)))
    ates = []
    for i in range(1, n):
        a = st[i, cv2.CC_STAT_AREA]
        if a < 60: continue
        x, y = cen[i]
        # yolun kendisi (gün batımında parlayan toprak) ateş değil
        if any(min(((x - px / K) ** 2 + (y - (py / K + Y0)) ** 2) for px, py in yol_ornek(P)) < 28 ** 2 for P in W): continue
        if y < 200: continue
        ates.append([int(x), int(y), round(min(1.0, max(0.35, (a / 1500) ** 0.5)), 2)])
    ates.sort(key=lambda q: -q[2])
    # yakın lekeler (fener camı ve alevi) tek ışık
    tek = []
    for q in ates:
        if all((q[0] - t[0]) ** 2 + (q[1] - t[1]) ** 2 > 60 ** 2 for t in tek): tek.append(q)
    return tek[:10]


def ekle(no, png):
    s = open(os.path.join(KOK, 'kaynak', 'oyun.js')).read()
    key, Ys, ek = D[no]
    ad = key.replace('harita_', '')
    img = 'tablo_' + ad
    im = Image.open(png).convert('RGB')
    assert im.size == (1536, 1024), im.size
    im.resize((3072, 2048), Image.LANCZOS).save(os.path.join(KOK, 'assets', img + '.webp'), quality=88, method=6)
    os.makedirs('/tmp/h33/img', exist_ok=True)
    im.save(f'/tmp/h33/img/{img}.jpg', quality=92)
    if f'    {img}: "' not in s:
        s = s.replace('    tablo_stage3_tam: "assets/tablo_stage3_tam.webp",', f'    tablo_stage3_tam: "assets/tablo_stage3_tam.webp",\n    {img}: "assets/{img}.webp",', 1)
    W = yollar(no)
    h = key.split('stage')[1].split('_')[0] if 'stage' in key else '1'
    n = ESKI[h]['yuva']; nm = ESKI[h]['maden']
    cv = cv2.imread(png)
    ates = ek.get('ates') and isiklar(cv, W)
    if no == '21': ates = [q for q in ates if q[0] < 700]  # gün batımı ışığı alan toprak ateş değil
    if no == '20': ates = [[364, 536, 1.0]] + [q for q in ates if q[1] < 800][:8]  # yoldaki yanan araba; alttaki sonbahar yaprağı ateş değil
    if no == '12': ates = ates + [[786, 510, 0.4], [1080, 524, 0.4]]  # yol kenarı fenerleri
    canli = []
    if ates: canli.append('ates: [' + ', '.join(f'[{x}, {y}, {k}]' for x, y, k in ates) + ']')
    if 'ay' in ek: canli.append('ay: [%d, %d, %d]' % tuple(round(v * 1.5) for v in ek['ay']))
    if no in ISIK_ELLE: canli.append('isik: [' + ', '.join(f'[{x}, {y}, {RENK[c]}]' for x, y, c in ISIK_ELLE[no]) + ']')
    elif 'isik' in ek: canli.append('isik: [' + ', '.join(f'[{round(x * 1.5)}, {round(y * 1.5)}, {RENK[c]}]' for x, y, c in ek['isik']) + ']')
    canli += ['vadi: [170, 330]', 'zemin: [600, 1010]']
    # yer tutucu yuvalar (tablo_yerlesim gerçeğini kurar): yol boyunca
    P0 = W[0]
    yer = [P0[min(len(P0) - 1, 1 + i * (len(P0) - 2) // max(1, n))] for i in range(n)]
    gir = [f'  {key}: {{', f'    img: "{img}",', '    sw: 1536,', '    sh: 1024,', '    y0: 160,',
           '    paths: [' + ', '.join('[' + ', '.join(f'b({x}, {y})' for x, y in P) + ']' for P in W) + '],',
           '    spots: [' + ', '.join(f'b({x}, {y + 200})' for x, y in yer) + '],']
    if nm: gir.append('    mines: [' + ', '.join(str(i) for i in range(nm)) + '],')
    if 'kale' in ek: gir.append(f"    kale: {ek['kale']},")
    gir += [f'    castle: b({W[0][-1][0]}, {W[0][-1][1]}),', '    canli: { ' + ', '.join(canli) + ' },', '  },']
    blok = '\n'.join(gir)
    m = re.search(r'\n  ' + key + r': \{.*?\n  \},', s, re.S)
    if m: s = s[:m.start()] + '\n' + blok + s[m.end():]
    else:
        i = s.index('var TABLO_VIDEO'); j = s.rindex('\n};', 0, i)
        s = s[:j] + '\n' + blok + s[j:]
    open(os.path.join(KOK, 'kaynak', 'oyun.js'), 'w').write(s)
    print(key, 'yol', len(W), 'yuva', n, 'maden', nm, 'ateş', len(ates or []))


if __name__ == '__main__':
    a = sys.argv[1:]
    for no, png in zip(a[::2], a[1::2]): ekle(no, png)
