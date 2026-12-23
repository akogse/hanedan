# N270: kale ayak izi (sprite alt %38 alfa) boyali avlu poligonuna ne kadar sigiyor + en iyi ankraj/G onerisi.
# python -X utf8 -E araclar/n270_kale.py <harita...>   -> avlu.json'a kale_oneri yazar
import os, sys, json, re
import numpy as np, cv2
from PIL import Image
K = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
FOOT = (0.115, 0.915)   # KOPRU_AYAK (yuvalar.json kale_buyuk)
def ayak(alt=0.62):
    a = np.array(Image.open(os.path.join(K, 'assets', 'kale_buyuk.webp')).convert('RGBA'))[..., 3] > 127
    a = cv2.resize(a.astype(np.uint8), (150, 150), interpolation=cv2.INTER_AREA) > 0
    ys, xs = np.nonzero(a); sel = ys >= int(alt * 150); return xs[sel] / 150.0, ys[sel] / 150.0   # sprite kesirleri
def oran(poly, anc, G, ayna=False, f=None):
    fx, fy = f if f else ayak(); X = (anc[0] + ((1 - fx if ayna else fx) - (1 - FOOT[0] if ayna else FOOT[0])) * G); Y = anc[1] + (fy - FOOT[1]) * G
    P = np.array(poly, np.float32).reshape(-1, 1, 2); ins = np.array([cv2.pointPolygonTest(P, (float(x), float(y)), False) >= 0 for x, y in zip(X[::3], Y[::3])]); return float(ins.mean())
def bant(k, castle_y):
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import e_paketi_uret as E
    t = E.tablo()['harita_' + k]['t']; sp = re.findall(r'spots: \[(.*?)\]', t, re.S)[-1]; ys = [int(m[1]) for m in re.findall(r'b\((-?\d+), (-?\d+)\)', sp)]
    a = min(y + 22 - 316 for y in ys); b0 = max(y + 22 + 53 for y in ys); return a, b0, max(b0, castle_y + 58)
def tablo_bilgi(key):
    s = open(os.path.join(K, 'kaynak', 'oyun.js'), encoding='utf-8').read(); i = s.index('harita_' + key + ':') if ('harita_' + key + ':') in s else -1
    return None
def uret(k):
    p = os.path.join(K, 'notlar', 'inceleme', 'n270', k, 'avlu.json'); d = json.load(open(p, encoding='utf-8'))
    if not d.get('avlu_var'): return None
    poly = d['avlu_poligon_dunya']; ank = d['oneri']['ankraj_dunya']; G0 = d['oneri']['kale_G_dunya']; mk = d['mevcut_kale_dunya']; Gm = d['mevcut_kale_G']; ayna = d['oneri'].get('ayna', False)
    gate = d['kapi']['merkez_dunya']; f = ayak()
    sonuc = dict(mevcut=dict(ankraj=mk, G=Gm, ayak_izi_poligon_icinde=round(oran(poly, mk, Gm, ayna, f), 2)), onerilen_simdi=dict(ankraj=ank, G=G0, ayak_izi_poligon_icinde=round(oran(poly, ank, G0, ayna, f), 2)))
    P = np.array(poly); x0, y0 = P.min(0); x1, y1 = P.max(0); best = None; f2 = ayak(0.35); PP = np.array(poly, np.float32).reshape(-1, 1, 2)
    sx, sy = d['resim_dunya_sol_ust']; W = d['resim_mantiksal_px'][0] * d['px_dunya_olcek'][0]; H = d['resim_mantiksal_px'][1] * d['px_dunya_olcek'][1]
    ayn = ayna
    def icinde(ax, ay, G, pad=12):
        L = ax - ((1 - FOOT[0]) if ayn else FOOT[0]) * G; R = L + G; T = ay - FOOT[1] * G * 0.985; B = ay + (1 - FOOT[1]) * G
        return L >= sx + pad and R <= sx + W - pad and B <= sy + H - pad
    for G in (440, 420, 400, 380, 360, 340, 320, 300, 280, 260):
        for ax in np.arange(x0, x1, 8):
            for ay in np.arange(y0, y1, 8):
                dg = np.hypot(ax - gate[0], ay - gate[1])
                if dg > 0.6 * G or cv2.pointPolygonTest(PP, (float(ax), float(ay)), False) < 0 or not icinde(ax, ay, G): continue
                o = oran(poly, (ax, ay), G, ayna, f); o2 = oran(poly, (ax, ay), G, ayna, f2)
                if min(o, o2) >= 0.6:
                    sc = G - 0.08 * dg
                    if best is None or sc > best[0]: best = (sc, G, ax, ay, o, o2)
        if best: break
    if best:
        a_, b0, b1 = bant(k, best[3]); am, bm0, bm1 = bant(k, mk[1])
        sonuc['kale_oneri'] = dict(x=round(float(best[2]), 1), y=round(float(best[3]), 1), G=int(best[1]), ankraj_dunya=[round(float(best[2]), 1), round(float(best[3]), 1)], ayak_izi_taban=round(best[4], 2), ayak_izi_genis=round(best[5], 2), kapiya_uzaklik=round(float(np.hypot(best[2] - gate[0], best[3] - gate[1])), 0),
                                  resim_icinde=True, bant_a_b_oneri=[a_, b1], bant_a_b_yuva_yalniz=[a_, b0], kale_bandi_genisletiyor=bool(b1 > b0), bant_a_b_mevcut=[am, bm1])
        d['oneri']['ankraj_dunya'] = sonuc['kale_oneri']['ankraj_dunya']; d['oneri']['ankraj_px'] = [round((best[2] - sx) / d['px_dunya_olcek'][0]), round((best[3] - sy) / d['px_dunya_olcek'][1])]; d['oneri']['kale_G_dunya'] = int(best[1]); d['oneri']['ayak_izi_orani_ic_genislik'] = round(best[1] / d['avlu_ic_genislik_dunya'], 2)
    else: sonuc['kale_oneri'] = dict(karar='avlu_yok/yerlestirilemez: hicbir G>=260 icin ayak izi >=%60 sigmiyor ve resim icinde kalmiyor', not_='kale avlu disinda (kapi onunde) kalmali ya da avlu poligonu genisletilmeli')
    d['kale_oneri_olcum'] = sonuc; json.dump(d, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(k, json.dumps(sonuc, ensure_ascii=False)); return sonuc
if __name__ == '__main__':
    for k in sys.argv[1:]: uret(k)

def isaretli(k, cikti=None):
    from PIL import ImageDraw
    d = json.load(open(os.path.join(K, 'notlar', 'inceleme', 'n270', k, 'avlu.json'), encoding='utf-8')); ko = d['kale_oneri_olcum']['kale_oneri']
    if 'x' not in ko: return
    I = Image.open(os.path.join(K, 'assets', d['resim'] + '.webp')).convert('RGBA'); sc = I.width / 1536; sx, sy = d['resim_dunya_sol_ust']; kx, ky = d['px_dunya_olcek']
    w2p = lambda wx, wy: ((wx - sx) / kx * sc, (wy - sy) / ky * sc)
    G = ko['G']; spr = Image.open(os.path.join(K, 'assets', 'kale_buyuk.webp')).convert('RGBA'); ayn = d['oneri'].get('ayna', False)
    if ayn: spr = spr.transpose(Image.FLIP_LEFT_RIGHT)
    gp_ = (G / kx * sc); spr = spr.resize((int(gp_), int(gp_))); fx = (1 - FOOT[0]) if ayn else FOOT[0]
    px, py = w2p(ko['x'], ko['y']); L = int(px - fx * gp_); T = int(py - FOOT[1] * gp_)
    lay = Image.new('RGBA', I.size, (0, 0, 0, 0)); lay.paste(spr, (L, T), spr); a = lay.getchannel('A').point(lambda v: int(v * 0.72)); lay.putalpha(a); I = Image.alpha_composite(I, lay)
    D = ImageDraw.Draw(I); pg = [w2p(*q) for q in d['avlu_poligon_dunya']]; D.line(pg + [pg[0]], fill=(0, 255, 0, 255), width=3)
    gk = d['kapi']['merkez_px']; r = d['kapi']['genislik_px'] / 2 * sc; D.ellipse([gk[0] * sc - r, gk[1] * sc - r, gk[0] * sc + r, gk[1] * sc + r], outline=(0, 255, 255, 255), width=3)
    D.ellipse([px - 6, py - 6, px + 6, py + 6], fill=(255, 0, 0, 255))
    xs = [p[0] for p in pg] + [L, L + gp_]; ys = [p[1] for p in pg] + [T, T + gp_]; box = (max(0, int(min(xs) - 40)), max(0, int(min(ys) - 40)), min(I.width, int(max(xs) + 40)), min(I.height, int(max(ys) + 40)))
    out = I.crop(box).convert('RGB'); out.thumbnail((1300, 900)); out.save(cikti or os.path.join(K, 'notlar', 'inceleme', 'n270', k, 'kale_oneri_isaretli.jpg'), quality=82)
