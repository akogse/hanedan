# E paketi donus kontrolu: gelen genisletilmis resmin ORTASI onayli resimle piksel karsilastirilir.
# Kullanim: python -X utf8 -E araclar/e_orta_kontrol.py <gelen.png> <onayli.png> <yan_px> [--esik=2.0] [--max=40] [--cikti=rapor.json]
#   gelen: yeni tuval (onayli genislik + 2*yan_px) x onayli yukseklik; farkli boyutta gelirse tuvale olceklenir (olcek raporlanir).
#   olcum: orta alan farki (ort. |fark| 0-255, % >esik piksel), faz korelasyonu ile kayma (px; 0 olmali), yan seritlerin dolu olmasi (seffaf/duz renk yok), sol-sag dikis farki.
#   cikis 0 = KABUL (kayma |dx|,|dy| <= 0,5 px, ort. fark <= esik), 1 = RED.
import sys, json, numpy as np, cv2
from PIL import Image
def arg(ad, v): return next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--' + ad + '=')), v)
def main():
    g_, o_, yan = sys.argv[1], sys.argv[2], int(sys.argv[3]); esik = float(arg('esik', 2.0)); mx = float(arg('max', 40))
    O = np.asarray(Image.open(o_).convert('RGB')).astype(np.float32); Hi, Wi = O.shape[:2]; TW = Wi + 2 * yan
    Gim = Image.open(g_); alfa = np.asarray(Gim.convert('RGBA'))[:, :, 3]; orj_boy = Gim.size
    G = np.asarray(Gim.convert('RGB').resize((TW, Hi), Image.LANCZOS)).astype(np.float32) if Gim.size != (TW, Hi) else np.asarray(Gim.convert('RGB')).astype(np.float32)
    olcek = (orj_boy[0] / TW, orj_boy[1] / Hi); orta = G[:, yan:yan + Wi]
    fark = np.abs(orta - O); ort = float(fark.mean()); yuz = float((fark.max(axis=2) > mx).mean() * 100)
    a = cv2.cvtColor(O.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32); b = cv2.cvtColor(orta.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    w = cv2.createHanningWindow((Wi, Hi), cv2.CV_32F); (dx, dy), resp = cv2.phaseCorrelate(a, b, w)
    # yan seritler: bos mu (seffaf, tek renk), orta ile dikis farki
    sol, sag = G[:, :yan], G[:, yan + Wi:]
    std = lambda x: float(x.reshape(-1, 3).std(axis=0).mean())
    dik_sol = float(np.abs(G[:, yan - 1] - G[:, yan]).mean()); dik_sag = float(np.abs(G[:, yan + Wi - 1] - G[:, yan + Wi]).mean())
    sef = float((alfa[:, :yan] < 250).mean() * 100) if alfa.shape[1] == TW else 0.0
    r = dict(tuval=[TW, Hi], gelen_boyut=list(orj_boy), olcek_gelen_tuval=[round(olcek[0], 4), round(olcek[1], 4)], orta_ort_fark=round(ort, 3), orta_fark_yuzde_pikseli_esik_ustu=round(yuz, 3), kayma_px=[round(float(dx), 3), round(float(dy), 3)], faz_guveni=round(float(resp), 3),
             yan_doku_std=dict(sol=round(std(sol), 1), sag=round(std(sag), 1)), dikis_farki=dict(sol=round(dik_sol, 2), sag=round(dik_sag, 2)), yan_seffaf_yuzde=round(sef, 2))
    ok = abs(dx) <= 0.5 and abs(dy) <= 0.5 and ort <= esik and std(sol) > 8 and std(sag) > 8 and sef < 1
    r['sonuc'] = 'KABUL' if ok else 'RED'; r['neden'] = [n for n, c in [('kayma > 0,5 px', abs(dx) > 0.5 or abs(dy) > 0.5), ('orta fark esik ustu', ort > esik), ('yan serit bos/duz renk', std(sol) <= 8 or std(sag) <= 8), ('yan serit seffaf', sef >= 1)] if c]
    print(json.dumps(r, ensure_ascii=False, indent=1))
    c = arg('cikti', None)
    if c: json.dump(r, open(c, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(0 if ok else 1)
main()
