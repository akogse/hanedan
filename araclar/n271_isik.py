# N271: resmin KENDI pikselinden harita basina isik ornegi + kale sprite'i ile uyumsuzluk skoru (elle degil).
# Kullanim: python -X utf8 -E araclar/n271_isik.py <harita> ... | --hepsi        Cikti: notlar/inceleme/n270/<harita>/isik.json ; liste_isik.md
import os, sys, json, re, math
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_paketi_uret as E
KOK = E.KOK
HAVA = {1: 'gece', 2: 'firtina', 3: 'kis', 4: 'gece', 5: 'firtina', 6: 'kis', 7: 'gece', 8: 'firtina', 9: 'gece', 10: 'kis', 11: 'firtina', 12: 'kis', 13: 'gece', 14: 'firtina', 15: 'gece', 16: 'firtina'}
C0 = {'gece': 9478336, 'kis': 14214384, 'firtina': 10135712}   # oyun.js kaleTint(): hava sprite'inda yoksa carpan
def hexrgb(h): return np.array([(h >> 16) & 255, (h >> 8) & 255, h & 255], float)
def lab(rgb):   # rgb (N,3) 0-255 -> Lab (cv2, L 0-100)
    a = (np.asarray(rgb, np.float32).reshape(-1, 1, 3) / 255.0); return cv2.cvtColor(a, cv2.COLOR_RGB2LAB).reshape(-1, 3)
def stats(rgb):
    rgb = np.asarray(rgb, np.float32).reshape(-1, 3); L = lab(rgb); hsv = cv2.cvtColor((rgb.reshape(-1, 1, 3) / 255.0).astype(np.float32), cv2.COLOR_RGB2HSV).reshape(-1, 3)
    m = rgb.mean(0); ml = L.mean(0)
    return dict(rgb=[round(float(v), 1) for v in m], lab=[round(float(v), 1) for v in ml], L=round(float(ml[0]), 1), kontrast_Lstd=round(float(L[:, 0].std()), 1), doygunluk=round(float(hsv[:, 1].mean()), 3),
                sicak_soguk_b=round(float(ml[2]), 1), RB_orani=round(float(m[0] / max(m[2], 1)), 2))
def dE(a, b): return float(np.linalg.norm(np.array(a) - np.array(b)))
def dagilim(rgb):
    L = lab(np.asarray(rgb, np.float32).reshape(-1, 3)); return dict(p05=float(np.percentile(L[:, 0], 5)), p95=float(np.percentile(L[:, 0], 95)), soguk=float((L[:, 2] < -3).mean()), sicak=float((L[:, 2] > 12).mean()))
def skor(ks, yerel_lab, kd, yd):
    # birlesik: ortalama Lab farki + parlak uc (p95) farki + soguk (mavi) piksel orani farki: ortalama tek basina 'ayni gri' diyebilir
    return float(math.sqrt(dE(ks['lab'], yerel_lab) ** 2 + (kd['p95'] - yd['p95']) ** 2 + (60 * (kd['soguk'] - yd['soguk'])) ** 2))
def kale_varyantlari():
    out = {}
    for f in sorted(os.listdir(os.path.join(KOK, 'assets'))):
        if re.match(r'kale_buyuk(_\w+)?\.webp$', f) and 'hasar' not in f:
            im = np.array(Image.open(os.path.join(KOK, 'assets', f)).convert('RGBA')); a = im[..., 3] > 200; out[f[:-5]] = im[..., :3][a]
    return out
def uret(k, KV):
    d = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'n270', k, 'avlu.json'), encoding='utf-8'))
    I = np.array(Image.open(os.path.join(KOK, 'assets', d['resim'] + '.webp')).convert('RGB')); sc = I.shape[1] / 1536; H, W = I.shape[:2]
    mask = np.zeros((H, W), np.uint8)
    if d['avlu_var']: cv2.fillPoly(mask, [np.array([[p[0] * sc, p[1] * sc] for p in d['avlu_poligon_px']], np.int32)], 1); merkez = np.mean(d['avlu_poligon_px'], 0)
    else: m = d['meydan_merkez_px']; cv2.ellipse(mask, (int(m[0] * sc), int(m[1] * sc)), (int(130 * sc), int(80 * sc)), 0, 0, 360, 1, -1); merkez = np.array(m)
    kk = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (int(120 * sc) | 1, int(120 * sc) | 1)); cevre = (cv2.dilate(mask, kk) > 0) & (mask == 0)
    reg_avlu = I[mask > 0]; reg_cevre = I[cevre]; sahne = stats(I.reshape(-1, 3)[::7])
    yerel = np.concatenate([reg_avlu, reg_cevre]); st_yerel = stats(yerel[::3]); st_avlu = stats(reg_avlu[::3]); st_cevre = stats(reg_cevre[::3])
    # ates / isik kaynaklari: parlak turuncu-sari odaklar
    hsv = cv2.cvtColor(I, cv2.COLOR_RGB2HSV); h, s, v = hsv[..., 0], hsv[..., 1], hsv[..., 2]
    fm = (((h >= 3) & (h <= 20)) & (s > 140) & (v > 225)).astype(np.uint8); fm = cv2.morphologyEx(fm, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8)); n, lab_, stt, cen = cv2.connectedComponentsWithStats(fm)
    src = []
    for i in range(1, n):
        a = stt[i, cv2.CC_STAT_AREA]
        if a < 25 * sc * sc: continue
        cm = lab_ == i; col = I[cm].mean(0); cx, cy = cen[i] / sc; dist = math.hypot(cx - merkez[0], cy - merkez[1])
        src.append(dict(px=[round(float(cx)), round(float(cy))], yaricap_px=round(float(math.sqrt(a / math.pi) / sc), 1), alan=int(a / (sc * sc)), renk=[int(c) for c in col], avluya_mesafe_px=round(dist), agirlik=float(a / (sc * sc) / max(dist, 40) ** 2)))
    src.sort(key=lambda z: -z['alan']); src = src[:10]
    # isik yonu: avlu+cevre parlakligina duzlem uydur (parlak tarafa dogru)
    ys, xs = np.nonzero(mask | cevre.astype(np.uint8)); sel = slice(None, None, max(1, len(xs) // 4000)); xs, ys = xs[sel] / sc, ys[sel] / sc; Lc = lab(I[(mask | cevre.astype(np.uint8)) > 0][sel])[:, 0]
    A = np.c_[xs - xs.mean(), ys - ys.mean(), np.ones_like(xs)]; coef, *_ = np.linalg.lstsq(A, Lc, rcond=None); g = np.array(coef[:2]); gn = float(np.linalg.norm(g)); vec = (g / gn) if gn > 1e-6 else np.array([0, 0.0])
    ang = round(float(math.degrees(math.atan2(-vec[1], vec[0]))), 0)   # 0 = sag, 90 = yukari (ekran)
    # ates cekimi
    pull = np.zeros(2); tot = 0.0
    for z in src:
        dv = np.array(z['px']) - merkez; dn = np.linalg.norm(dv) + 1e-6; pull += z['agirlik'] * dv / dn; tot += z['agirlik']
    ates_vec = (pull / (np.linalg.norm(pull) + 1e-9)) if tot > 0 else np.zeros(2); ates_gucu = float(min(1.0, tot * 4000))
    # kale
    hv = HAVA.get(int(re.match(r'stage(\d+)_donus', k).group(1))) if k.endswith('donus') else None
    kt = re.findall(r'kaleTint: (0x[0-9a-fA-F]+)', E.tablo()['harita_' + k]['t']); kt = int(kt[-1], 16) if kt else 16777215
    vname = 'kale_buyuk_' + hv if hv and ('kale_buyuk_' + hv) in KV else 'kale_buyuk'
    base = hexrgb(C0[hv]) / 255 if (hv and vname == 'kale_buyuk') else np.ones(3)   # hava sprite'i yoksa carpan
    eff = base * hexrgb(kt) / 255
    kale = {}
    for nm, px in KV.items():
        ks = stats(px[::5]); kale[nm] = ks
    cur = KV[vname] * eff; kc = stats(cur[::5]); hedef = np.array(st_yerel['rgb']); yd = dagilim(yerel[::3]); kd = dagilim(cur[::5])
    skor_simdi = skor(kc, st_yerel['lab'], kd, yd); skor_sahne = dE(kc['lab'], sahne['lab'])
    # oneri: en iyi varyant (efektif tint haric) ve ona gore tint
    best = None
    for nm, px in KV.items():
        m = hedef / np.maximum(px.mean(0), 1); mt = np.clip(m, 0, 1); ap = (px * mt).astype(np.float32); sa = stats(ap[::5]); sk = skor(sa, st_yerel['lab'], dagilim(ap[::5]), yd)
        if best is None or sk < best[1]: best = (nm, sk, mt, float(m.max()))
    nm, sk, mt, mmax = best; hexc = '0x%02x%02x%02x' % tuple(int(round(c * 255)) for c in mt)
    sat_r = st_yerel['doygunluk'] / max(kale[nm]['doygunluk'], 1e-3); con_r = st_yerel['kontrast_Lstd'] / max(kale[nm]['kontrast_Lstd'], 1e-3)
    ates_renk = src[0]['renk'] if src else None
    # --- ISIK SINIFI (N272): gece / kis / firtina / gun; resim istatistigi + HAVA (donus) capraz kontrol
    Ls = lab(I.reshape(-1, 3)[::11]); hsv_s = cv2.cvtColor(I[::3, ::3], cv2.COLOR_RGB2HSV).reshape(-1, 3)
    beyaz = float(((Ls[:, 0] > 62) & (np.hypot(Ls[:, 1], Ls[:, 2]) < 14) & (Ls[:, 2] < 3)).mean())   # kar/buz: parlak, notr-soguk
    mavi = float((Ls[:, 2] < -4).mean()); ates_oran = float((fm > 0).mean()); l_ort = sahne['L']; sat_ort = sahne['doygunluk']; gri_bulut = float(((hsv_s[:, 1] < 70) & (hsv_s[:, 2] > 60) & (hsv_s[:, 2] < 170)).mean())
    ozellik = dict(L_ortalama=l_ort, beyaz_kar_orani=round(beyaz, 3), mavi_orani=round(mavi, 3), ates_orani=round(ates_oran, 4), doygunluk=sat_ort, gri_orta_ton_orani=round(gri_bulut, 3), b_ortalama=sahne['sicak_soguk_b'])
    if beyaz > 0.12 and sahne['sicak_soguk_b'] < 1: sinif = 'kis'
    elif l_ort < 27: sinif = 'gece'
    elif l_ort < 40 and sat_ort < 0.33 and gri_bulut > 0.3: sinif = 'firtina'
    else: sinif = 'gun'
    hv0 = HAVA.get(int(re.match(r'stage(\d+)_donus', k).group(1))) if k.endswith('donus') and re.match(r'stage(\d+)_donus', k) else None
    resim_tahmin = sinif
    if hv0: sinif = hv0   # donus haritalarinda oyunun HAVA tablosu kesin; resim tahmini yalniz capraz kontrol
    tt = E.tablo()['harita_' + k]['t']; ortam = [a for a in ('canli:', 'isik:', 'ates:', 'kar', 'yagmur', 'sis') if a in tt]
    isik_sinifi = dict(sinif=sinif, resim_tahmini=resim_tahmin, ozellikler=ozellik, donus_HAVA=hv0, capraz_kontrol=('uyumlu' if hv0 is None or hv0 == resim_tahmin else 'resim ortalamasi %s gibi, HAVA=%s (HAVA kullanildi; kale varyanti HAVA ile; resim farkliysa kaleTint ile ince ayar)' % (resim_tahmin, hv0)), TABLO_ortam_alanlari=ortam,
                       kale_varyanti_onerisi={'gece': 'kale_buyuk_gece', 'kis': 'kale_buyuk_kis', 'firtina': 'kale_buyuk_firtina', 'gun': 'kale_buyuk'}[sinif], not_='sinif resim ortalamasindan; yaygin ince ayar kaleTint ile (oneri alani). Ates/sicak ortam gece sinifinda turuncu yuz ile birlikte.')
    cv = isik_sinifi['kale_varyanti_onerisi']; cv = cv if cv in KV else 'kale_buyuk'; m2 = np.clip(hedef / np.maximum(KV[cv].mean(0), 1), 0, 1); ap2 = (KV[cv] * m2).astype(np.float32)
    sinif_oneri = dict(varyant=cv, kaleTint='0x%02x%02x%02x' % tuple(int(round(c * 255)) for c in m2), sonra_skor=round(skor(stats(ap2[::5]), st_yerel['lab'], dagilim(ap2[::5]), yd), 1), not_='SINIF VARYANTI icin tint (oyun-testi bunu kullan); alttaki oneri tum varyantlar arasinda en iyi')
    out = dict(harita=k, oneri_sinif_varyanti=sinif_oneri, isik_sinifi=isik_sinifi, sahne_okumasi=SAHNE.get(k, ''), sahne=sahne, avlu=st_avlu, cevre=st_cevre, yerel=st_yerel, ates_kaynaklari=src, ates_gucu_avluda_0_1=round(ates_gucu, 2),
               isik_yonu=dict(parlak_tarafa_vektor_ekran=[round(float(vec[0]), 2), round(float(vec[1]), 2)], aci_derece_0sag_90yukari=ang, gradyan_L_per_px=round(gn, 4), net=bool(gn * 200 > 6)),
               ates_yonu_vektor=[round(float(ates_vec[0]), 2), round(float(ates_vec[1]), 2)], golge_yonu_vektor=[round(float(-vec[0]), 2), round(float(-vec[1]), 2)], golge_uzunlugu='olculmedi (sur/kule golgesi resimde ince bant: ayri olcum gerekir)',
               kale_hava=hv, kale_varyanti=vname, kale_mevcut_tint=hex(kt), kale_efektif_carpan=[round(float(c), 3) for c in eff], kale_sprite_varyantlari=kale, kale_simdi_gorunen=kc,
               uyumsuzluk=dict(ayrintilar=dict(kale_p95_L=round(kd['p95'], 1), yerel_p95_L=round(yd['p95'], 1), kale_soguk_piksel=round(kd['soguk'], 2), yerel_soguk_piksel=round(yd['soguk'], 2), kale_p05_L=round(kd['p05'], 1), yerel_p05_L=round(yd['p05'], 1)), skor_dE_kale_vs_avlu_cevresi=round(skor_simdi, 1), skor_dE_kale_vs_tum_sahne=round(skor_sahne, 1), L_farki=round(kc['L'] - st_yerel['L'], 1), yorum='yuksek = yapistirilmis gorunur (dE>20 belirgin, >35 cok belirgin)'),
               oneri=dict(varyant=nm, kaleTint=hexc, kaleTint_carpan=[round(float(c), 3) for c in mt], yetmeyen_parlaklik_carpani=round(mmax, 2) if mmax > 1 else 1.0, doygunluk_carpani=round(sat_r, 2), kontrast_carpani=round(con_r, 2),
                          sicak_yuz=dict(yon_vektor=[round(float(ates_vec[0]), 2), round(float(ates_vec[1]), 2)], renk=ates_renk, siddet_0_1=round(min(0.35, ates_gucu * 0.35), 2), not_='kalenin ates tarafindaki yuzune additive/rim; siddet 0=gerekmez'),
                          sonra_dE=round(sk, 1), not_='tint yalniz karartir (<=1): yetmeyen_parlaklik_carpani>1 ise sprite sahneden KOYU, parlaklik kodla artirilmali'))
    json.dump(out, open(os.path.join(KOK, 'notlar', 'inceleme', 'n270', k, 'isik.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(k, sinif, hv0, ozellik['L_ortalama'], ozellik['beyaz_kar_orani'], ozellik['gri_orta_ton_orani'], 'dE simdi', round(skor_simdi, 1), 'onerilen', nm, hexc, 'sonra', round(sk, 1), 'ates', len(src), 'isik', ang)
    return out
SAHNE = {}
try:
    from n271_sahne import SAHNE
except Exception: pass
if __name__ == '__main__':
    KV = kale_varyantlari(); ks = [x for x in sys.argv[1:] if not x.startswith('--')]
    if '--hepsi' in sys.argv: ks = [os.path.basename(os.path.dirname(f)) for f in sorted(__import__('glob').glob(os.path.join(KOK, 'notlar', 'inceleme', 'n270', '*', 'avlu.json')))]
    R = [uret(k, KV) for k in ks]
