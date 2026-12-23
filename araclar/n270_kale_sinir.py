# N277: kale_sinir (makine okunur) -> avlu.json; G_max (avlu) ve G_max (avlu+meydan, yaklasik). python -X utf8 -E araclar/n270_kale_sinir.py [harita...]
import os, sys, json, glob, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import n270_g10c as G, duzeltme2_genel as D, e_paketi_uret as E
from PIL import Image, ImageDraw
KOK = E.KOK; EX, EY = 399, 266; PAY = 12; R_YOL = 60; ELIPS = (115, 53); RES = 6
def poli_maske(polys, x0, y0, w, h):
    im = Image.new('L', (int(w / RES) + 1, int(h / RES) + 1), 0); d = ImageDraw.Draw(im)
    for p in polys: d.polygon([((x - x0) / RES, (y - y0) / RES) for x, y in p], fill=1)
    return np.asarray(im, bool)
def yasak_maske(yol, sp, x0, y0, w, h):
    im = Image.new('L', (int(w / RES) + 1, int(h / RES) + 1), 0); d = ImageDraw.Draw(im)
    for c in yol: d.line([((x - x0) / RES, (y - y0) / RES) for x, y in c], fill=1, width=int(2 * R_YOL / RES))
    for (x, y) in sp: cx, cy = (x - x0) / RES, (y + 22 - y0) / RES; d.ellipse([cx - ELIPS[0] / RES, cy - ELIPS[1] / RES, cx + ELIPS[0] / RES, cy + ELIPS[1] / RES], fill=1)
    return np.asarray(im, bool)
def ara_m(Gs, sx, sy, W, H, ayna, mask_av, mask_top, x0, y0, gate, kapi_mesafe=True, step=14):
    X0 = sx + PAY; X1 = sx + W - PAY; Y1 = sy + H - PAY; best = None
    ax, ay = np.meshgrid(np.arange(sx, sx + W, step), np.arange(sy, sy + H, step)); ax = ax.ravel(); ay = ay.ravel()
    L = ax - G.FOOT[0] * Gs; ok = (L >= X0) & (L + Gs <= X1) & (ay + (1 - G.FOOT[1]) * Gs <= Y1)
    if kapi_mesafe and gate is not None: ok &= np.hypot(ax - gate[0], ay - gate[1]) <= 0.9 * Gs
    ax, ay = ax[ok], ay[ok]
    if not len(ax): return None
    def oran(f, M):
        X = ax[:, None] + (f[0][None, :] - G.FOOT[0]) * Gs; Y = ay[:, None] + (f[1][None, :] - G.FOOT[1]) * Gs
        ix = ((X - x0) / RES).astype(int); iy = ((Y - y0) / RES).astype(int); v = (ix >= 0) & (iy >= 0) & (ix < M.shape[1]) & (iy < M.shape[0]); r = np.zeros(X.shape, bool); r[v] = M[iy[v], ix[v]]; return r.mean(1)
    ia = ((ax - x0) / RES).astype(int); ja = ((ay - y0) / RES).astype(int); an = np.zeros(len(ax), bool); v_ = (ia >= 0) & (ja >= 0) & (ia < mask_top.shape[1]) & (ja < mask_top.shape[0]); an[v_] = mask_top[ja[v_], ia[v_]]
    t1, t2 = oran(G.TB, mask_top), oran(G.GN, mask_top); good = (np.minimum(t1, t2) >= 0.6) & an
    if not good.any(): return None
    a1, a2 = oran(G.TB, mask_av), oran(G.GN, mask_av)
    dg = np.hypot(ax - gate[0], ay - gate[1]) if gate is not None else np.zeros(len(ax)); i = int(np.argmin(np.where(good, dg, 1e9)))
    return dict(anc=[round(float(ax[i]), 1), round(float(ay[i]), 1)], taban_toplam=round(float(t1[i]), 2), genis_toplam=round(float(t2[i]), 2), taban_avluda=round(float(a1[i]), 2), genis_avluda=round(float(a2[i]), 2))
def main(sec=None):
    T = E.tablo(); rows = json.load(open(f'{KOK}/notlar/inceleme/n270/g10c.json', encoding='utf-8'))
    for f in sorted(glob.glob(f'{KOK}/notlar/inceleme/n270/*/avlu.json')):
        k = os.path.basename(os.path.dirname(f))
        if sec and k not in sec: continue
        d = json.load(open(f, encoding='utf-8')); sx, sy = d['resim_dunya_sol_ust']; W = d['resim_mantiksal_px'][0] * d['px_dunya_olcek'][0]; H = d['resim_mantiksal_px'][1] * d['px_dunya_olcek'][1]
        sx -= EX; sy -= EY; W += 2 * EX; H += 2 * EY
        yol = D.yollar(T['harita_' + k]['t']); sp = G.spots(k); ayna = d.get('oneri', {}).get('ayna', False) if d['avlu_var'] else False
        if d['avlu_var']:
            poly = d['avlu_poligon_dunya']; P = np.array(poly); bx0, by0, bx1, by1 = P[:, 0].min(), P[:, 1].min(), P[:, 0].max(), P[:, 1].max()
            mx0, mx1, my0, my1 = max(sx + PAY, bx0 - 400), min(sx + W - PAY, bx1 + 400), max(sy + PAY, by0 - 500), by1   # on sur (avlu alt siniri) arkasi
            gate = d['kapi']['merkez_dunya']
        else:
            poly = None; c = d['meydan_merkez_dunya']; mx0, mx1, my0, my1 = max(sx + PAY, c[0] - 600), min(sx + W - PAY, c[0] + 600), max(sy + PAY, c[1] - 450), min(sy + H - PAY, c[1] + 350); gate = None
        ys = yasak_maske(yol, sp, sx, sy, W, H); av = poli_maske([poly], sx, sy, W, H) if poly else np.zeros(ys.shape, bool)
        if poly:   # avlu +- 80 birim (sol/sag/yukari; on sur alt sinirini asmaz): guvenli yaklasik meydan
            import cv2
            kk_ = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(80 / RES) + 1,) * 2); dm = cv2.dilate(av.astype(np.uint8), kk_) > 0; dm[int((by1 - sy) / RES) + 1:, :] = False
            cs_, _ = cv2.findContours((dm & ~av).astype(np.uint8), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); cs_ = sorted(cs_, key=cv2.contourArea, reverse=True)[:1]
            meydan = [[round(sx + float(q[0][0]) * RES), round(sy + float(q[0][1]) * RES)] for c_ in cs_ for q in cv2.approxPolyDP(c_, 2, True)]; mey = dm & ~av & ~ys
        else:
            meydan = [[mx0, my0], [mx1, my0], [mx1, my1], [mx0, my1]]; mey = poli_maske([meydan], sx, sy, W, H) & ~ys
        top = av | mey
        g_av = None; g_top = None
        for Gs in range(1000, 250, -20):
            if poly and g_av is None and ara_m(Gs, sx, sy, W, H, ayna, av, av, sx, sy, gate) : g_av = (Gs, ara_m(Gs, sx, sy, W, H, ayna, av, av, sx, sy, gate))
            if g_top is None:
                a = ara_m(Gs, sx, sy, W, H, ayna, av, top, sx, sy, gate, kapi_mesafe=bool(poly))
                if a: g_top = (Gs, a)
            if (g_av or not poly) and g_top: break
        fn = None; cak = None
        if g_top:
            import duzeltme3_uret as U
            fn = U.kale_maske_fn(tuple(g_top[1]['anc']), g_top[0]); cak = [i + 1 for i, q in enumerate(sp) if fn(q)]
        ks = dict(aciklama='N277 kale_sinir: kale ankraji (kopru ayagi) dunya koordinati; sprite sol-ust = ankraj - (0.115G, 0.915G). Ayak izi = sprite alfa alt %38 (taban) ve alt %65 (genis); ikisi de >=%60 (avlu ∪ meydan) icinde olmali.',
                  avlu_poligon_ic=poly, ayak_izi_oran_kural=dict(min=0.60, taban_alt_oran=0.62, genis_alt_oran=0.35, foot=list(G.FOOT), taban_genislik_G=round(float(G.tb_w), 2), govde_genislik_G=round(float(G.body_w), 2)),
                  meydan_poligonu=meydan, meydan_poligonu_not='avlu_poligon_ic disinda kalan halka (ic delik yok: avlu_poligon_ic ile birlikte kullan)', meydan_kalite='YAKLASIK GUVENLI: avlu poligonu +80 birim (sol/sag/yukari), on sur alt siniri arkasi, yol ve yuva elipsi cikarilmis; ya da acik meydanda merkez +-600/450 dikdortgen. Gercek acik zemin icin elle poligon gerekir; gozle dogrulanmadi' if k not in ('stage2_tam', 'stage3_tam', 'stage4_tam') else 'YAKLASIK GUVENLI (avlu +80), gozle kontrol edildi: kale_sinir_isaretli.jpg',
                  yasak=dict(yol_koridor_yaricap=R_YOL, yol_polyline=[[[round(x), round(y)] for x, y in c] for c in yol], yuva_elips_yari_eksen=list(ELIPS), yuva_merkezleri_y_artı=22, yuva_listesi=[list(q) for q in sp], G8g_notu='G8g mesafesi oyun-testi kolunun aracinda uygulanir (burada yalniz yol r=60 ve yuva elipsi disarida)'),
                  kenar_pay=dict(resim_kenar_dunya=PAY, E_pay_dunya=[EX, EY], resim_siniri_E_sonrasi=[round(sx), round(sy), round(sx + W), round(sy + H)], hud_ust_alt_px=8),
                  G_max_avlu=g_av[0] if g_av else None, G_max_avlu_ankraj=g_av[1]['anc'] if g_av else None, G_max_avlu_meydan=g_top[0] if g_top else None, G_max_avlu_meydan_sonuc=g_top[1] if g_top else None, G_max_avlu_meydan_cakisan_yuva=cak,
                  kapi_mesafe_kurali='<=0.9G' if poly else 'yok (acik meydan)')
        if k in ('stage2_tam', 'stage3_tam', 'stage4_tam'):
            import cv2
            tb = T['harita_' + k]; I = Image.open(f"{KOK}/assets/{tb['img']}.webp").convert('RGB'); Wi = I.size[0] // 2; kk, Gx, Gy, Gw, s_ = D.geom(tb, Wi); im = cv2.cvtColor(np.asarray(I.resize((Wi, I.size[1] // 2))), cv2.COLOR_RGB2BGR)
            Pp = lambda p: (int((p[0] - Gx) * s_), int((p[1] - Gy) * s_)); ov = im.copy()
            if poly: cv2.fillPoly(ov, [np.array([Pp(p) for p in poly], np.int32)], (0, 200, 0))
            cv2.fillPoly(ov, [np.array([Pp(p) for p in meydan], np.int32)], (200, 120, 0)); im = cv2.addWeighted(ov, 0.3, im, 0.7, 0)
            for c in yol: cv2.polylines(im, [np.array([Pp(p) for p in c], np.int32)], False, (255, 0, 255), 3)
            for q in sp: cv2.ellipse(im, Pp((q[0], q[1] + 22)), (int(115 * s_), int(53 * s_)), 0, 0, 360, (0, 0, 255), 2)
            for g_, col in ((g_av, (0, 255, 0)), (g_top, (0, 165, 255))):
                if g_: a_ = g_[1]['anc']; cv2.rectangle(im, Pp((a_[0] - G.FOOT[0] * g_[0], a_[1] - G.FOOT[1] * g_[0])), Pp((a_[0] + (1 - G.FOOT[0]) * g_[0], a_[1] + (1 - G.FOOT[1]) * g_[0])), col, 3)
            cv2.imwrite(f'{KOK}/notlar/inceleme/n270/{k}/kale_sinir_isaretli.jpg', cv2.resize(im, (1300, int(1300 * im.shape[0] / im.shape[1]))), [cv2.IMWRITE_JPEG_QUALITY, 72])
        # N278: kaleMin/kaleMax, kenar kurali, on sur maske kapsamasi
        ic = d.get('avlu_ic_genislik_dunya'); gmx = (ks['G_max_avlu'] if poly else ks['G_max_avlu_meydan']); ks['G_max_avlu_meydan_bilgi_kullanma'] = ks['G_max_avlu_meydan']; gmn = int(round((0.5 * ic / G.tb_w) / 10.0) * 10) if ic else 440
        gmn = min(gmn, gmx) if gmx else gmn; ks['kaleMin'] = gmn; ks['kaleMax'] = gmx; ks['kaleMax_yalniz_avlu'] = ks['G_max_avlu']
        ks['kaleMin_kural'] = 'avlu: ayak izi genisligi (0.90 G) >= %50 avlu ic genisligi -> G >= 0.5*ic/0.90 (10 adim); acik meydan: 440 (bugunku oyun boyu)'
        ks['kenar_kural'] = dict(sprite_sag_G=round(1 - G.FOOT[0], 3), sprite_sol_G=G.FOOT[0], sprite_ust_G=G.FOOT[1], sprite_alt_G=round(1 - G.FOOT[1], 3), pay_dunya=PAY, aciklama='ankraj + sag*G + pay <= resim_siniri_E_sonrasi.sag; ankraj - sol*G - pay >= .sol; ankraj - ust*G >= .ust (E sonrasi; ustte tasma arka sur icin serbest, HUD siniri arama aracinda); ankraj + alt*G + pay <= .alt. Cok genis ekranlarda (21:9, 2.33:1, katlanir) resim E payiyla yan yana genisler; kale ankraji dunya sabitidir, ek kisit yok.')
        try:
            om = d.get('on_sur_maske'); ms = np.asarray(Image.open(f"{KOK}/{om['dosya']}").convert('RGBA'))[..., 3] > 128 if om else None
        except Exception: ms = None
        if ms is not None and g_top:
            def kap(Gs, a_):
                ys_, xs_ = np.nonzero(G.spr[::6, ::6]); X = a_[0] + (xs_ * 6 / 1200 - G.FOOT[0]) * Gs; Y = a_[1] + (ys_ * 6 / 1200 - G.FOOT[1]) * Gs
                iu = ((X - om['dunya_x']) / om['dunya_w'] * ms.shape[1]).astype(int); iv = ((Y - om['dunya_y']) / om['dunya_h'] * ms.shape[0]).astype(int); v = (iu >= 0) & (iv >= 0) & (iu < ms.shape[1]) & (iv < ms.shape[0]); return round(float(ms[iv[v], iu[v]].sum() / len(xs_)), 3)
            ks['on_sur_maske_kapsama'] = dict(G_max=kap(g_top[0], g_top[1]['anc']), G_min=kap(gmn, g_top[1]['anc']), aciklama='kale alfa piksellerinin on sur maskesiyle (opak) orani; maske kalenin ustune cizilir, kapsama >0 kalenin alt kismi sur arkasinda kalir (beklenen); buyuk deger = kale alt kismi gomulu')
        d['kale_sinir'] = ks; json.dump(d, open(f, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        rows[k]['kaleMin'] = ks['kaleMin']; rows[k]['kaleMax'] = ks['kaleMax']; rows[k]['G_max_avlu_meydan'] = ks['G_max_avlu_meydan']; rows[k]['G_max_avlu_E'] = ks['G_max_avlu']; rows[k]['avlu_meydan_sonuc'] = ks['G_max_avlu_meydan_sonuc']; rows[k]['avlu_meydan_cakisan_yuva'] = cak
        print(k, 'avlu', ks['G_max_avlu'], 'avlu+meydan', ks['G_max_avlu_meydan'], ks['G_max_avlu_meydan_sonuc'] and ks['G_max_avlu_meydan_sonuc']['taban_avluda'], 'cak', cak, flush=True)
    json.dump(rows, open(f'{KOK}/notlar/inceleme/n270/g10c.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__': main(sys.argv[1:] or None)
