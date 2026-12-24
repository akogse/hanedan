# N313(1): h14t/h03d icin takim (F,G) taramasi: eski boyali avlunun disarida kalan payi + takimin resimden tasmasi + yuva cakismasi. Resme/oyuna dokunmaz. python -X utf8 -E araclar/n335_takim_tara.py
import numpy as np, os, json
from PIL import Image, ImageDraw
AS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'assets'); KF = (.115, .915); C = 4   # 4 br izgara
# eski avlu dis hatti: resim pikseli (1536x1024, elle izlendi); dunya = (px-161)*1.875+? -> yuva plakalariyla kalibre edilir
ESKI = {'stage14_tam': [(1035,612),(1050,608),(1090,590),(1088,530),(1110,525),(1122,545),(1155,520),(1158,478),(1190,475),(1200,500),(1250,480),(1275,455),(1298,446),(1320,446),(1330,462),(1398,460),(1420,470),(1470,480),(1475,412),(1495,407),(1512,420),(1515,515),(1522,560),(1515,650),(1500,690),(1440,720),(1270,742),(1225,715),(1190,700),(1130,715),(1105,705),(1108,660),(1060,670),(1035,655)],
        'stage3_donus': [(1070,690),(1095,672),(1200,670),(1210,655),(1135,625),(1140,530),(1180,480),(1185,445),(1205,437),(1225,450),(1345,420),(1345,392),(1368,380),(1390,395),(1445,370),(1536,315),(1536,725),(1495,752),(1360,745),(1250,790),(1235,818),(1200,810),(1200,765),(1110,745),(1070,745)]}
PLAKA = {'stage14_tam': [((255,227),(186,-42)),((860,575),(1310,615)),((1005,532),(1593,532)),((705,602),(1032,662))], 'stage3_donus': [((855,306),(1317,122)),((363,660),(393,763)),((1005,617),(1598,680)),((925,688),(1448,821))]}
YOLSON = {'stage14_tam': (1090,690), 'stage3_donus': (1115,770)}
def alfa(n): return Image.open(os.path.join(AS, n + '.webp')).convert('RGBA').getchannel('A')
def takim(G, hv):
    s = '_' + hv if hv else ''; k = G / 912; W, H = int(1536 * k / C) + 2, int(1024 * k / C) + 2; M = Image.new('L', (W, H), 0)
    for n, (x, y, w, h) in (('avlu_arka' + s, (284, 368, 960, 588)), ('avlu_on' + s, (492, 620, 752, 332)), ('kale_buyuk' + s, (262, 14, 912, 912))):
        a = alfa(n).resize((round(w * k / C), round(h * k / C)), 2); T = Image.new('L', (W, H), 0); T.paste(a, (round(x * k / C), round(y * k / C))); M = Image.fromarray(np.maximum(np.asarray(M), np.asarray(T)))
    return np.asarray(M) > 40, ((KF[0] * 912 + 262) * k, (KF[1] * 912 + 14) * k)
if __name__ == '__main__':
    for h, hv in (('stage14_tam', ''), ('stage3_donus', 'kis')):
        px = np.array([p[0] for p in PLAKA[h]], float); w = np.array([p[1] for p in PLAKA[h]], float); ax, bx = np.polyfit(px[:, 0], w[:, 0], 1); ay, by = np.polyfit(px[:, 1], w[:, 1], 1)
        D = lambda p: (ax * p[0] + bx, ay * p[1] + by); R = (*D((0, 0)), *D((1536, 1024))); E = [D(p) for p in ESKI[h]]; Y = D(YOLSON[h])
        print(h, 'olcek %.3f %.3f' % (ax, ay), 'resim', [round(v) for v in R], 'yol sonu', [round(v) for v in Y], 'eski avlu', [round(min(e[0] for e in E)), round(min(e[1] for e in E)), round(max(e[0] for e in E)), round(max(e[1] for e in E))])
        x0, y0 = R[0] - 1200, R[1] - 1200; NW, NH = int((R[2] - x0 + 1600) / C), int((R[3] - y0 + 1600) / C); I = Image.new('L', (NW, NH), 0); ImageDraw.Draw(I).polygon([((a - x0) / C, (b - y0) / C) for a, b in E], fill=1); EM = np.asarray(I) > 0; top = EM.sum(); en = []
        for G in range(700, 1301, 50):
            T, (ux, uy) = takim(G, hv); ys, xs = np.nonzero(T); r = (xs.max() * C - ux, ys.max() * C - uy)
            for dx in range(-240, 241, 40):
                for dy in range(-240, 241, 40):
                    fx, fy = Y[0] + dx, Y[1] + dy; i, j = int((fx - ux - x0) / C), int((fy - uy - y0) / C); q = EM[j:j + T.shape[0], i:i + T.shape[1]]; ort = (q & T[:q.shape[0], :q.shape[1]]).sum()
                    en.append((1 - ort / top, max(0, fx + r[0] - R[2]), max(0, fy + r[1] - R[3]), G, dx, dy))
        f = lambda c: min((e for e in en if c(e)), default=None)
        for ad, c in (('serbest', lambda e: 1), ('resim icinde', lambda e: e[1] == 0 and e[2] == 0), ('yola oturan (|dx|,|dy|<=40), resim icinde', lambda e: e[1] == 0 and e[2] == 0 and abs(e[4]) <= 40 and abs(e[5]) <= 40), ('yola oturan, tasma serbest', lambda e: abs(e[4]) <= 40 and abs(e[5]) <= 40)):
            e = f(c); print('  %-45s' % ad, e and 'acikta %%%.1f sag tasma %d alt tasma %d G %d dx %d dy %d' % (100 * e[0], *e[1:]))
