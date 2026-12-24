# N315: boyali avlu ZEMINI olcumu (hayalet px sisteminde). Spec = notlar/inceleme/n315/spec.json (E tuval 1536 px, elle izlenen; kirpma ustunde dogrulanmis)
# python -X utf8 -E araclar/n315_zemin.py <harita anahtari>  -> n315/avlu_zemin_<hk>.json + n315/zemin_<hk>.jpg (isaretli kirpma) ; ayak izi/zemin orani yazdirilir
import sys, os, json, cv2, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import n298_kopru as K
KO = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + '/'; SP = 'C:/Users/User/AppData/Local/Temp/claude/s/046920413632/scratchpad/'
key = sys.argv[1]; S = json.load(open(KO + 'notlar/inceleme/n315/spec.json', encoding='utf-8'))[key]; hk = S['hk']
hj = json.load(open(SP + 't270/notlar/inceleme/n299/hayalet/%s.json' % key, encoding='utf-8')); W, H = hj['resim_px']
im0 = np.zeros((1024, 1536, 3), np.uint8); r = K.hayalet_uygula(im0, key); ax, ay = r[3]['a']; ox, oy = r[3]['o']
ayak = np.array(r[2], np.float64)   # ayak izi E tuval px
if key == 'stage4_donus':   # h04d (avlu-4 degil): hayalet 3072 orijinal px; E tuval = px*0.39144 + (166.75, 111.17) (SIFT dogrulandi, n311)
    ax = ay = 0.7829 / 2; ox, oy = 166.75, 111.17; ayak = np.array(hj['ayak_izi_poligon_resim_px'], np.float64) * ax + [ox, oy]; r = ([hj['F_resim_px'][0] * ax + ox, hj['F_resim_px'][1] * ay + oy],)
tohp = lambda P: [[round((x - ox) / ax, 1), round((y - oy) / ay, 1)] for x, y in P]
fl = np.array(S['zemin'], np.float64); sur = np.array(S['on_sur'], np.float64)
mk = lambda P: cv2.fillPoly(np.zeros((1024, 1536), np.uint8), [np.round(np.array(P) * 4).astype(np.int32) // 4], 1) if False else None
def maske(P):
    Q = 4; m = np.zeros((1024 * Q, 1536 * Q), np.uint8); cv2.fillPoly(m, [np.round(np.array(P) * Q).astype(np.int32)], 1); return m
mf = maske(fl); ma = maske(ayak); ms = maske(sur)
ic = (mf & ma).sum() / ma.sum(); sura = (ms & ma).sum() / ma.sum(); dis = 1 - ic - sura
best = (ic, 0, 0)
for dx in range(-80, 161, 4):
    for dy in range(-40, 81, 4):
        a2 = ayak + [dx, dy]; m2 = maske(a2); v = (mf & m2).sum() / m2.sum()
        if v > best[0] + 1e-9 or (abs(v - best[0]) < 1e-9 and abs(dx) + abs(dy) < abs(best[1]) + abs(best[2])): best = (v, dx, dy)
# kapi/kopru ucu yan etkisi: ayak izinin zemin disinda kalan kismi nereye dusuyor
out = dict(harita=key, hk=hk, sistem='hayalet px (hayalet/%s.json resim_px=%s); E tuval px = px*a+o, a=(%.5f,%.5f) o=(%.2f,%.2f); bkz. n299/cerceve/README.md' % (key, [W, H], ax, ay, ox, oy),
           resim_kaynak=S['resim'], zemin_poligon=tohp(fl), zemin_poligon_E_tuval=[[round(x, 1), round(y, 1)] for x, y in fl], kapi_esik=tohp(S['kapi_esik']), kapi_esik_E_tuval=S['kapi_esik'], yol_girisi=tohp([S['yol_girisi']])[0], yol_girisi_E_tuval=S['yol_girisi'],
           on_sur_polygon=tohp(sur), kapi_gecidi=tohp(S.get('kapi_gecidi', [])), kapi_gecidi_E_tuval=S.get('kapi_gecidi', []), on_sur_polygon_E_tuval=S['on_sur'], guven=S['guven'], not_=S.get('not', ''),
           ayak_izi_E_tuval_bbox=[round(float(ayak[:, 0].min()), 1), round(float(ayak[:, 1].min()), 1), round(float(ayak[:, 0].max()), 1), round(float(ayak[:, 1].max()), 1)],
           ayak_izi_zemin_icinde_yuzde=round(100 * ic, 1), ayak_izi_on_sur_uzerinde_yuzde=round(100 * sura, 1), ayak_izi_zemin_disi_yuzde=round(100 * dis, 1), F_E_tuval=[round(v, 1) for v in r[0]], ayak_izi_en_iyi_oteleme_E_tuval=dict(dx=best[1], dy=best[2], zemin_icinde_yuzde=round(100 * best[0], 1), F_yeni_E_tuval=[round(r[0][0] + best[1], 1), round(r[0][1] + best[2], 1)], dunya_birimi_dx_dy_yaklasik=[round(best[1] * 1.875 / 0.7829 * 1, 0), round(best[2] * 1.875 / 0.7829, 0)]))
json.dump(out, open(KO + 'notlar/inceleme/n315/avlu_zemin_%s.json' % hk, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
im = cv2.imread(SP + S['resim']); X = [S['crop'][0], S['crop'][1], S['crop'][2], S['crop'][3]]; sc = S.get('olcek', 3)
c = cv2.resize(im[X[1]:X[3], X[0]:X[2]], None, fx=sc, fy=sc, interpolation=cv2.INTER_CUBIC); T = lambda P: ((np.array(P) - [X[0], X[1]]) * sc).astype(np.int32).reshape(-1, 1, 2)
ov = c.copy(); cv2.fillPoly(ov, [T(fl)], (0, 200, 0)); cv2.fillPoly(ov, [T(sur)], (200, 0, 200)); S.get('kapi_gecidi') and cv2.fillPoly(ov, [T(S['kapi_gecidi'])], (200, 200, 0)); c = cv2.addWeighted(ov, 0.22, c, 0.78, 0)
cv2.polylines(c, [T(fl)], True, (0, 255, 0), 2, cv2.LINE_AA); cv2.polylines(c, [T(sur)], True, (255, 0, 255), 2, cv2.LINE_AA); cv2.polylines(c, [T(ayak)], True, (255, 0, 0), 2, cv2.LINE_AA)
cv2.polylines(c, [T(S['kapi_esik'])], False, (255, 255, 0), 3, cv2.LINE_AA); p = T([S['yol_girisi']])[0][0]; cv2.circle(c, tuple(int(v) for v in p), 9, (0, 0, 255), -1)
Fp = T([r[0]])[0][0]; cv2.drawMarker(c, tuple(int(v) for v in Fp), (0, 165, 255), cv2.MARKER_CROSS, 24, 3)
cv2.imwrite(KO + 'notlar/inceleme/n315/zemin_%s.jpg' % hk, c, [cv2.IMWRITE_JPEG_QUALITY, 88])
print(hk, 'ayak izi: zemin icinde %.0f%%, on sur ustunde %.0f%%, disinda %.0f%%' % (100 * ic, 100 * sura, 100 * dis), 'F E tuval', out['F_E_tuval'], 'en iyi oteleme', out['ayak_izi_en_iyi_oteleme_E_tuval'], 'ayak bbox', out['ayak_izi_E_tuval_bbox'])
