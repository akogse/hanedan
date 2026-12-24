# N270: boyali resimde AVLU + KAPI + ON SUR olcumu. Girdi: araclar/n270_spec.py (SPEC, goz/kutu ile olculen poligonlar; px = onayli ORIJINAL resmin MANTIKSAL pikseli, genislik 1536).
# Cikti: notlar/inceleme/n270/<harita>/avlu.json + avlu_isaretli.jpg; assets/tablo_<harita>_onsur.webp (alfa'li, yalniz resmin kendi pikselleri; kenar 2.5 px yumusak); liste.md satirlari.
# Kullanim: python -X utf8 -E araclar/n270_avlu.py <harita> ...   (ornek: stage2_tam)   |  --hepsi
import os, sys, json, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E
from n270_spec_a import SPEC
KOK = E.KOK; K = 1.5
JSO = {}   # N311: {key: dict(img=..., donusum=(x0,y0,wx,wy))} genislesme.json yerine
def dunya_donusum(T, key, imgw, imgh, js=None):
    if js and 'donusum' in js: return tuple(js['donusum']) + (T['harita_' + key],)
    tb = T['harita_' + key]
    h = E.hesap(T, 'harita_' + key)
    if js: h = dict(h); h['G_w'], h['G_h'] = js['eski_G']   # genisletme oncesi G (dunya koordinati degismez)
    # ESKI (genisletmesiz) G: dunya koordinati degismez; x0,y0 = resim sol-ust dunya konumu
    gw, gh = h['G_w'], h['G_h']; k = h['k']; y0 = tb.get('y0', 160)
    x0 = -(gw - 2304) / 2; yy0 = -y0 * k - (gh - tb['sh'] * k) / 2
    return x0, yy0, gw / imgw, gh / imgh, tb
def sinir_inceltme(Irgb, M0, sc, sp, kutu, od):
    """Elle cizilen poligonu GrabCut ile resim piksellerine oturtur (belirsiz bant +-14 mantiksal px), kapi agzi/rampa (bg_poly) kesin arka plan; kenar-hatasi proxy'si: maske siniri ile en yakin Canny kenari arasi medyan mesafe (mantiksal px). Kontrol: onsur_kontrol.jpg (1:1 kirpma, cyan = yeni kenar, kirmizi = elle poligon)."""
    import cv2
    x0, y0, x1, y1 = [int(v * sc) for v in kutu]; x0 = max(0, x0 - int(20 * sc)); y0 = max(0, y0 - int(20 * sc)); x1 = min(Irgb.shape[1], x1 + int(20 * sc)); y1 = min(Irgb.shape[0], y1 + int(20 * sc))
    img = cv2.cvtColor(Irgb[y0:y1, x0:x1], cv2.COLOR_RGB2BGR); m = (M0[y0:y1, x0:x1] > 127).astype(np.uint8)
    r = int(round(sp.get('band', 8) * sc)); k = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * r + 1, 2 * r + 1))
    fg = cv2.erode(m, k); bg = 1 - cv2.dilate(m, k)
    bgp = np.zeros_like(m)
    for P in sp.get('bg_poly', []) + sp.get('kapi_agzi_cikar', []):
        tmp = Image.new('L', (x1 - x0, y1 - y0), 0); ImageDraw.Draw(tmp).polygon([(q[0] * sc - x0, q[1] * sc - y0) for q in P], fill=255); bgp |= (np.array(tmp) > 0).astype(np.uint8)
    gc = np.full(m.shape, cv2.GC_PR_BGD, np.uint8); gc[m > 0] = cv2.GC_PR_FGD; gc[fg > 0] = cv2.GC_FGD; gc[bg > 0] = cv2.GC_BGD; gc[bgp > 0] = cv2.GC_BGD
    sm = cv2.resize(img, None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA); gs = cv2.resize(gc, (sm.shape[1], sm.shape[0]), interpolation=cv2.INTER_NEAREST)
    bgd = np.zeros((1, 65)); fgd = np.zeros((1, 65)); cv2.grabCut(sm, gs, None, bgd, fgd, 6, cv2.GC_INIT_WITH_MASK)
    res = cv2.resize(((gs == 1) | (gs == 3)).astype(np.uint8), (m.shape[1], m.shape[0]), interpolation=cv2.INTER_NEAREST)
    res[bgp > 0] = 0; res &= cv2.dilate(m, k)
    ks = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (2 * int(2 * sc) + 1, 2 * int(2 * sc) + 1)); res = cv2.morphologyEx(cv2.morphologyEx(res, cv2.MORPH_CLOSE, ks), cv2.MORPH_OPEN, ks)
    n, lab, st, _ = cv2.connectedComponentsWithStats(res); keep = np.zeros_like(res)
    for i in range(1, n):
        if st[i, cv2.CC_STAT_AREA] > 0.04 * max(1, st[1:, cv2.CC_STAT_AREA].max()): keep[lab == i] = 1
    res = keep
    out = np.zeros_like(M0); out[y0:y1, x0:x1] = res * 255
    # kenar hatasi proxy
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); e = cv2.Canny(cv2.GaussianBlur(g, (0, 0), 1.2 * sc / 2), 40, 110); dt = cv2.distanceTransform((e == 0).astype(np.uint8), cv2.DIST_L2, 3)
    bd = (cv2.morphologyEx(res, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0); kenar = float(np.median(dt[bd]) / sc) if bd.any() else -1.0
    eski = (m > 0).astype(np.uint8); bd0 = (cv2.morphologyEx(eski, cv2.MORPH_GRADIENT, np.ones((3, 3), np.uint8)) > 0); kenar0 = float(np.median(dt[bd0]) / sc) if bd0.any() else -1.0
    # kontrol karesi
    vis = img.copy(); c1, _ = cv2.findContours(res, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE); c0, _ = cv2.findContours(eski, cv2.RETR_LIST, cv2.CHAIN_APPROX_NONE)
    cv2.drawContours(vis, c0, -1, (0, 0, 255), 1); cv2.drawContours(vis, c1, -1, (255, 255, 0), 1)
    sp['_kenar_px'] = round(kenar, 2); sp['_kenar_px_elle'] = round(kenar0, 2)
    cv2.imwrite(os.path.join(od, 'onsur_kontrol.jpg'), vis, [cv2.IMWRITE_JPEG_QUALITY, 80])
    return out, dict(kenar=kenar, kenar_elle=kenar0)
def poligon_alan(P): return abs(sum(P[i][0] * P[(i + 1) % len(P)][1] - P[(i + 1) % len(P)][0] * P[i][1] for i in range(len(P)))) / 2
def uret(T, key):
    sp = SPEC[key]; js = JSO.get(key) or json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')) if os.path.exists(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json')) else None
    tb = T['harita_' + key]; imgname = js['img'] if js else tb['img']
    I = Image.open(os.path.join(KOK, 'assets', imgname + '.webp')).convert('RGB'); lw = 1536; sc = I.width / lw; lh = round(I.height / sc)
    gx0, gy0, wx, wy, tb = dunya_donusum(T, key, lw, lh, js)
    w = lambda p: [round(gx0 + p[0] * wx, 1), round(gy0 + p[1] * wy, 1)]
    od = os.path.join(KOK, 'notlar', 'inceleme', 'n270', key); os.makedirs(od, exist_ok=True)
    out = dict(harita=key, resim=imgname, resim_mantiksal_px=[lw, lh], px_dunya_olcek=[round(wx, 4), round(wy, 4)], resim_dunya_sol_ust=[round(gx0, 1), round(gy0, 1)], avlu_var=bool(sp.get('avlu_var', True)))
    t = tb['t']; mm = (re.findall(r'ankraj: b\((-?\d+), (-?\d+)\)', t) or re.findall(r'castle: b\((-?\d+), (-?\d+)\)', t) or [None])[-1]
    out['mevcut_kale_dunya'] = [int(mm[0]), int(mm[1])] if mm else None; mk = re.findall(r'\n    kale: (\d+)', t); out['mevcut_kale_G'] = int(mk[-1]) if mk else 440
    pm = re.findall(r'paths: \[\[(.*?)\]\],', t, re.S); subs = [[(int(a), int(b_)) for a, b_ in re.findall(r'b\((-?\d+), (-?\d+)\)', x)] for x in re.split(r'\],\s*\[', pm[-1])] if pm else []
    import math as _m; pts = min(subs, key=lambda L: _m.hypot(L[-1][0] - out['mevcut_kale_dunya'][0], L[-1][1] - out['mevcut_kale_dunya'][1])) if subs and out['mevcut_kale_dunya'] else []   # kaleye en yakin biten yol   # JS'te tekrarlanan anahtarda SON gecerli
    if not out['avlu_var']:
        out['kale_oneri'] = 'mevcut kale yeri uygun (avlu/kapi yok)'
        out['meydan_merkez_px'] = sp['meydan']; out['meydan_merkez_dunya'] = w(sp['meydan']); out['aciklama'] = sp.get('aciklama', '')
    else:
        av = sp['avlu']; kp = sp['kapi']
        out['avlu_poligon_px'] = av; out['avlu_poligon_dunya'] = [w(p) for p in av]; out['avlu_ic_genislik_px'] = sp['ic_gen']; out['avlu_ic_genislik_dunya'] = round(sp['ic_gen'] * wx)
        out['avlu_kesik'] = sp.get('kesik', '')
        out['kapi'] = dict(merkez_px=kp['c'], merkez_dunya=w(kp['c']), genislik_px=kp['w'], genislik_dunya=round(kp['w'] * wx), yon_disari=kp['yon'], dis_nokta_px=kp['dis'], dis_nokta_dunya=w(kp['dis']))
        out['on_sur_cizgi_px'] = sp['sur_cizgi']; out['on_sur_cizgi_dunya'] = [[w(p) for p in c] for c in sp['sur_cizgi']]
        # kale onerisi: kopru ayagi = kapi ic yuzu; G = ic genisligin %70'i (<=mevcut kale)
        ao = sp['ankraj']; G = int(round(min(out['mevcut_kale_G'], 0.70 * out['avlu_ic_genislik_dunya']) / 10) * 10)
        out['oneri'] = dict(ankraj_px=ao, ankraj_dunya=w(ao), kale_G_dunya=G, ayak_izi_orani_ic_genislik=round(G / out['avlu_ic_genislik_dunya'], 2), kopru_kapiya_bakiyor=sp.get('kopru', 'evet'), ayna=sp.get('ayna', False), not_=sp.get('oneri_not', ''))
        # yol ucu -> kapi
        if pts:
            pe = pts[-1]; dis = w(kp['dis']); out['yol_son_waypoint_mevcut'] = list(pe); out['yol_son_waypoint_oneri'] = dis
            import math; out['yol_uzunluk_degisimi_dunya'] = round(math.hypot(dis[0] - pe[0], dis[1] - pe[1]), 1); out['yol_not'] = 'son waypoint kapi dis noktasina tasinir/eklenir; kale yeri degisince yol uzunlugu degisir -> bot kanitu gerekir'
        # on sur maskesi
        polys = sp['on_sur']; x0 = max(0, int(min(p[0] for P in polys for p in P)) - 6); y0 = max(0, int(min(p[1] for P in polys for p in P)) - 6); x1 = min(lw, int(max(p[0] for P in polys for p in P)) + 6); y1 = min(lh, int(max(p[1] for P in polys for p in P)) + 6)
        M = Image.new('L', (I.width, I.height), 0); d = ImageDraw.Draw(M)
        for P in polys: d.polygon([(p[0] * sc, p[1] * sc) for p in P], fill=255)
        for kk in sp.get('kapi_agzi_cikar', []): d.polygon([(p[0] * sc, p[1] * sc) for p in kk], fill=0)
        M0 = np.array(M)
        if sp.get('hassas', True): M0, kontrol = sinir_inceltme(np.array(I), M0, sc, sp, (x0, y0, x1, y1), od)
        else: kontrol = None
        M = Image.fromarray(M0).filter(ImageFilter.GaussianBlur(1.3 * sc))
        box = (int(x0 * sc), int(y0 * sc), int(x1 * sc), int(y1 * sc)); R = I.crop(box).convert('RGBA'); R.putalpha(M.crop(box))
        on = 'tablo_%s_onsur' % key; R.save(os.path.join(KOK, 'assets', on + '.webp'), 'WEBP', quality=90, method=4)
        out['on_sur_maske'] = dict(kenar_hatasi_px=sp.get('_kenar_px'), kenar_hatasi_px_elle_poligon=sp.get('_kenar_px_elle'), dosya='assets/%s.webp' % on, px_kutu=[x0, y0, x1 - x0, y1 - y0], dunya_x=w((x0, y0))[0], dunya_y=w((x0, y0))[1], dunya_w=round((x1 - x0) * wx, 1), dunya_h=round((y1 - y0) * wy, 1), doku_px=list(R.size), derinlik_not='kale ve dusmanin USTUNE (depth > kale), video maskesinin ALTINA/USTUNE gore arka planla ayni konum', kapi_agzi='maskeden cikarilmis (kapi acik)')
    json.dump(out, open(os.path.join(od, 'avlu.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    # isaretli kare
    S = I.resize((lw, lh)); X = ImageDraw.Draw(S, 'RGBA')
    if out['avlu_var']:
        X.polygon([tuple(p) for p in sp['avlu']], fill=(0, 255, 0, 40), outline=(0, 255, 0, 255))
        for P in sp['on_sur']: X.polygon([tuple(p) for p in P], fill=(255, 0, 0, 70), outline=(255, 0, 0, 255))
        c = sp['kapi']['c']; X.ellipse([c[0] - 12, c[1] - 12, c[0] + 12, c[1] + 12], outline=(255, 255, 0, 255), width=3); dd = sp['kapi']['dis']; X.line([tuple(c), tuple(dd)], fill=(255, 255, 0, 255), width=3)
        a = sp['ankraj']; X.line([(a[0] - 10, a[1]), (a[0] + 10, a[1])], fill=(0, 200, 255, 255), width=3); X.line([(a[0], a[1] - 10), (a[0], a[1] + 10)], fill=(0, 200, 255, 255), width=3)
        for c2 in sp['sur_cizgi']: X.line([tuple(p) for p in c2], fill=(255, 128, 0, 255), width=3)
    else:
        m = sp['meydan']; X.ellipse([m[0] - 40, m[1] - 40, m[0] + 40, m[1] + 40], outline=(0, 255, 255, 255), width=4)
    C = S.crop((sp.get('kirp') or (0, 0, lw, lh))); C = C.resize((1100, round(C.height * 1100 / C.width))) if C.width < 900 else C; C.save(os.path.join(od, 'avlu_isaretli.jpg'), quality=75)
    print(key, 'avlu_var', out['avlu_var'], out.get('oneri', {}).get('kale_G_dunya'), out.get('yol_uzunluk_degisimi_dunya'))
    return out
if __name__ == '__main__':
    T = E.tablo(); ks = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--hepsi' in sys.argv: ks = list(SPEC)
    for k in ks: uret(T, k)
