# N276: 4 harita (h09=stage9_tam, s7=stage7_tam, s7d=stage7_donus, h14t=stage14_tam) yuva duzeltmesi: B+ + E + YENI KALE BOYU (G10c). python -X utf8 -E araclar/duzeltme3_uret.py
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2
import n270_g10c as G, duzeltme2_genel as D, e_paketi_uret as E
from PIL import Image
KOK = E.KOK; EX, EY = 399, 266
HARITA = {'stage9_tam': 'h09', 'stage7_tam': 's7', 'stage7_donus': 's7d', 'stage14_tam': 'h14t'}
def kale_maske_fn(anc, Gs, yari=(115, 53)):
    def f(c):
        for dx, dy in [(0, 0)] + [(yari[0] * math.cos(a), yari[1] * math.sin(a)) for a in np.linspace(0, 6.283, 12, endpoint=False)]:
            u = (c[0] + dx - anc[0]) / Gs + G.FOOT[0]; v = (c[1] + 22 + dy - anc[1]) / Gs + G.FOOT[1]; iu, iv = int(u * 1200), int(v * 1200)
            if 0 <= iu < 1200 and 0 <= iv < 1200 and G.spr[iv, iu]: return True
        return False
    return f
def calis(k):
    d = json.load(open(f'{KOK}/notlar/inceleme/n270/{k}/avlu.json', encoding='utf-8')); sx, sy = d['resim_dunya_sol_ust']; W = d['resim_mantiksal_px'][0] * d['px_dunya_olcek'][0]; H = d['resim_mantiksal_px'][1] * d['px_dunya_olcek'][1]
    poly = d['avlu_poligon_dunya']; gm = None
    for Gs in [815] + list(range(800, 300, -20)):
        a = G.ara(d, Gs, sx - EX, sy - EY, W + 2 * EX, H + 2 * EY, False, poly)
        if a and a[4]: gm = (Gs, a); break
    Gs, a = gm; anc = (a[0], a[1]); fn = kale_maske_fn(anc, Gs)
    T = E.tablo(); import bplus_model as M, duzeltme2_olc as D2; v = M.veri(T, 'harita_' + k); sp = v['spots']; yasak = ()
    if k in ('stage9_tam', 'stage7_tam'):   # paket 2 baslangici: resimdeki boyali plaka merkezleri (config.json)
        sp = [D2.w(q) for q in json.load(open(f'{KOK}/notlar/inceleme/duzeltme_paketi_1/{HARITA[k]}/config.json', encoding='utf-8'))['plakalar']]
    if k == 'stage7_donus': yasak = [(790, 270, 1180, 370), (1190, 430, 1345, 520), (530, 330, 1360, 740)]   # yesil asit havuzlari + cadir/erzak (1536 px, gozle)
    if k == 'stage7_tam': yasak = [(720, 240, 1000, 400), (940, 230, 1210, 400), (1150, 400, 1400, 600), (530, 330, 1400, 740)]   # paket 2: yesil havuzlar + cadir
    cak = [i + 1 for i, c in enumerate(sp) if fn(c)]
    # eski kale (mevcut G) kutusu icin de ayni olcum
    eskiG = d['mevcut_kale_G']; eskianc = tuple(d['mevcut_kale_dunya']); fe = kale_maske_fn(eskianc, eskiG); cak_eski = [i + 1 for i, c in enumerate(sp) if fe(c)]
    cik = f'{KOK}/teslim/duzeltme_v3/{HARITA[k]}'
    o = D.calistir(k, yasak_px=yasak, cikti=cik, castle_ov=anc, kale_cak=fn, zorunlu=cak, spots_ov=sp)
    bb = (anc[0] - G.FOOT[0] * Gs, anc[1] - G.FOOT[1] * Gs, anc[0] + (1 - G.FOOT[0]) * Gs, anc[1] + (1 - G.FOOT[1]) * Gs)
    cak_kutu = [i + 1 for i, c in enumerate(sp) if bb[0] - 115 <= c[0] <= bb[2] + 115 and bb[1] - 53 <= c[1] + 22 <= bb[3] + 53]
    o.update(yeni_G=Gs, yeni_ankraj=[round(anc[0], 1), round(anc[1], 1)], taban_genis_oran=[round(a[2], 2), round(a[3], 2)], eski_G=eskiG, cakisan_yuva_eski_kale=cak_eski, cakisan_yuva_yeni_kale=cak, cakisan_yuva_G_kutusu_dikdortgen=cak_kutu, kale_kutusu_dunya=[round(x) for x in bb], G10c_hedef=815, avlu_ic_genislik=d['avlu_ic_genislik_dunya'])
    # isaretli resme kale kutusu + sprite sinir cizimi
    tb = T['harita_' + k]; I = Image.open(f"{KOK}/assets/{tb['img']}.webp"); Wi = I.size[0] // 2; kk, Gx, Gy, Gw, s = D.geom(tb, Wi)
    im = cv2.imread(f'{cik}/{k}_duzeltme_isaretli.png'); P = lambda p: (int((p[0] - Gx) * s), int((p[1] - Gy) * s))
    m = (G.spr[::8, ::8] * 255).astype(np.uint8); ys, xs = np.nonzero(m)
    for (xx, yy) in zip(xs, ys):
        px_ = P((anc[0] + (xx * 8 / 1200 - G.FOOT[0]) * Gs, anc[1] + (yy * 8 / 1200 - G.FOOT[1]) * Gs)); cv2.circle(im, px_, 3, (255, 160, 0), -1)
    a0 = P((anc[0] - G.FOOT[0] * Gs, anc[1] - G.FOOT[1] * Gs)); a1 = P((anc[0] + (1 - G.FOOT[0]) * Gs, anc[1] + (1 - G.FOOT[1]) * Gs)); cv2.rectangle(im, a0, a1, (255, 160, 0), 4)
    for q in sp:  # eski yuvalar gri elips
        cv2.ellipse(im, P((q[0], q[1] + 22)), (int(115 * s), int(53 * s)), 0, 0, 360, (140, 140, 140), 2)
    cv2.imwrite(f'{cik}/{k}_duzeltme_isaretli.png', im); cv2.imwrite(f'{cik}/{k}_duzeltme_isaretli.jpg', cv2.resize(im, (1300, int(1300 * im.shape[0] / im.shape[1]))), [cv2.IMWRITE_JPEG_QUALITY, 72])
    json.dump(o, open(f'{cik}/oneri_v3.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); os.remove(f'{cik}/oneri.json')
    return o
if __name__ == '__main__':
    for k in HARITA:
        o = calis(k); print(k, 'G', o['yeni_G'], 'anc', o['yeni_ankraj'], 'cak eski/yeni', o['cakisan_yuva_eski_kale'], o['cakisan_yuva_yeni_kale'], 'hareket', o['hareket'], 'yuva', o['yuva_mevcut'], '->', o['yuva_yeni'], 'bad', o['yeni']['bad'], 'm3', o['yeni']['m3'], flush=True)
