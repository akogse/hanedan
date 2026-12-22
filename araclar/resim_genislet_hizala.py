# N208: "zoom out" ile genisletilmis resmi ONAYLI orijinale hizalar; orta alan ORIJINAL piksellerle kalir, yalniz yanlar (ust/alt) yeni resimden gelir.
# Kullanim: python -X utf8 -E araclar/resim_genislet_hizala.py <orijinal.png> <genislemis.png> <cikti.png> [--oran=2.333] [--feather=24] [--renk=1] [--yontem=sift|orb] [--ust=PX] [--alt=PX]
#   --ust/--alt: orijinalin ustunde/altinda tutulacak en cok px (O olcegi). Verilmezse (ve --oran yoksa) yeni resmin tum kapsami; --oran verilip --ust/--alt yoksa dikey = orijinal yukseklik (yalniz yan genisleme = oyundaki 'ex' kipi).
#   1) ozellik eslemesi (SIFT, yoksa ORB) + RANSAC benzerlik donusumu (olcek, kucuk donme, oteleme): yeni resim -> orijinal koordinati
#   2) yeni resim orijinal olcegine (1:1) buyutulerek tuvale yerlesir; tuval = yeni resmin kapsadigi alan (--oran verilirse o en/boy oranina kirpilir, orijinal merkezli)
#   3) orijinal, tuval ortasina AYNEN yapistirilir; kenarinda feather px'lik (varsayilan 24) yumusak gecis (orijinalin icinde, ic kenar); yeni resim renk kaymasi (kanal basina kazanc/oteleme, orijinal kenar bandindan) giderilir
#   4) rapor: olcek (yeni resim px / orijinal birimi), orta alan cozunurluk kaybi %, dikis farki (ortalama |fark| 0-255, once/sonra renk esleme), ozellik eslesme sayisi, donme, tuval boyutu, orijinalin ofseti
# Cikti yaninda <cikti>.json (ofset, boyut, olcek): oyunda ex = ofset_x * (re/TB.sw) bicimi icin (notlar/inceleme/paket11/zoomout_istemi_s12d_s1t.md).
import json, os, sys
import numpy as np, cv2
from PIL import Image

def arg(ad, v):
    return next((a.split('=', 1)[1] for a in sys.argv if a.startswith('--' + ad + '=')), v)

def yukle(p):
    return np.asarray(Image.open(p).convert('RGB'))

def esle(O, N, yontem='sift'):
    """N -> O benzerlik donusumu (2x3), eslesme sayisi, inlier sayisi. Eslesme icin ikisi de ~1536 genislige indirilir."""
    g0 = cv2.cvtColor(O, cv2.COLOR_RGB2GRAY); g1 = cv2.cvtColor(N, cv2.COLOR_RGB2GRAY)
    if yontem == 'sift' and hasattr(cv2, 'SIFT_create'):
        det = cv2.SIFT_create(6000); norm = cv2.NORM_L2
    else:
        det = cv2.ORB_create(8000); norm = cv2.NORM_HAMMING
    k0, d0 = det.detectAndCompute(g0, None); k1, d1 = det.detectAndCompute(g1, None)
    if d0 is None or d1 is None or len(k0) < 8 or len(k1) < 8: raise SystemExit('ozellik bulunamadi')
    m = cv2.BFMatcher(norm).knnMatch(d1, d0, k=2)
    iyi = [a for a, b in (x for x in m if len(x) == 2) if a.distance < 0.75 * b.distance]
    if len(iyi) < 8: raise SystemExit(f'yeterli eslesme yok ({len(iyi)})')
    p1 = np.float32([k1[a.queryIdx].pt for a in iyi]); p0 = np.float32([k0[a.trainIdx].pt for a in iyi])
    M, inl = cv2.estimateAffinePartial2D(p1, p0, method=cv2.RANSAC, ransacReprojThreshold=2.5, maxIters=5000, confidence=0.999)
    if M is None: raise SystemExit('donusum kestirilemedi')
    return M, len(iyi), int(inl.sum())

def hizala(O, N, oran=None, feather=24, renk=True, yontem='sift', ust=None, alt=None):
    h, w = O.shape[:2]
    M, nes, inl = esle(O, N, yontem)
    s_inv = float(np.hypot(M[0, 0], M[1, 0]))            # N birimi -> O birimi buyutme (>1)
    s = 1.0 / s_inv                                       # yeni resim px / orijinal birimi (<1 = zoom out)
    ang = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
    # N'nin O koordinatindaki dortgeni
    hn, wn = N.shape[:2]
    kose = np.float32([[0, 0], [wn, 0], [wn, hn], [0, hn]])
    kk = cv2.transform(kose[None], M)[0]
    x0, x1, y0, y1 = kk[:, 0].min(), kk[:, 0].max(), kk[:, 1].min(), kk[:, 1].max()
    if abs(ang) > 0.05:   # donme varsa dortgenin icine cizilen en buyuk eksen hizali dikdortgen (kabaca): koseler arasi ic kenarlar
        x0 = max(kk[0, 0], kk[3, 0]); x1 = min(kk[1, 0], kk[2, 0]); y0 = max(kk[0, 1], kk[1, 1]); y1 = min(kk[2, 1], kk[3, 1])
    x0, y0 = int(np.ceil(x0)) + 1, int(np.ceil(y0)) + 1; x1, y1 = int(np.floor(x1)) - 1, int(np.floor(y1)) - 1
    x0 = min(x0, 0); y0 = min(y0, 0); x1 = max(x1, w); y1 = max(y1, h)    # orijinal her zaman tuvalin icinde
    # dikey/yatay sinirlama: --ust/--alt (orijinalin ustunde/altinda tutulacak en cok px; varsayilan 0 = orijinal yuksekligi), --oran verilirse genislik = oran * yukseklik (orijinal merkezli kirpma)
    if oran or ust is not None or alt is not None:
        y0 = max(y0, -(ust or 0)); y1 = min(y1, h + (alt or 0)); y0 = min(y0, 0); y1 = max(y1, h)
    if oran:
        yeni = int(round((y1 - y0) * oran)); toplam = x1 - x0
        if yeni < toplam:
            sol = min(max(0, (-x0) - (yeni - w) // 2), toplam - yeni); x0 += sol; x1 = x0 + yeni
        x0 = min(x0, 0); x1 = max(x1, w)
    W, H = x1 - x0, y1 - y0
    # N'yi tuvale (O olcegi) bindir: tuval koordinati = O - (x0,y0)
    T = M.copy(); T[0, 2] -= x0; T[1, 2] -= y0
    Nw = cv2.warpAffine(N, T, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
    ox, oy = -x0, -y0
    # renk eslemesi: orijinalin kenar bandinda (24..96 px iceride) kanal basina kazanc/oteleme
    Of = O.astype(np.float32); Nf = Nw.astype(np.float32)
    band = np.zeros((h, w), bool); band[:] = True; band[96:h - 96, 96:w - 96] = False; band[:12, :] = False; band[-12:, :] = False; band[:, :12] = False; band[:, -12:] = False
    ncrop = Nf[oy:oy + h, ox:ox + w]
    fark0 = float(np.abs(ncrop[band] - Of[band]).mean())
    if renk:
        for c in range(3):
            a, b = np.polyfit(ncrop[..., c][band], Of[..., c][band], 1)
            a = float(np.clip(a, 0.8, 1.25)); b = float(np.mean(Of[..., c][band]) - a * np.mean(ncrop[..., c][band]))
            Nf[..., c] = np.clip(Nf[..., c] * a + b, 0, 255)
        ncrop = Nf[oy:oy + h, ox:ox + w]
    fark1 = float(np.abs(ncrop[band] - Of[band]).mean())
    # orijinal alfa: ic bolge 1, kenara feather px'de 0'a iner (kenar piksel tamamen yeni resim; ic kenar karisim)
    ay = np.minimum(np.arange(h), np.arange(h)[::-1]).astype(np.float32); ax = np.minimum(np.arange(w), np.arange(w)[::-1]).astype(np.float32)
    d = np.minimum(ay[:, None], ax[None, :])
    alfa = np.clip((d - 0.0) / max(1, feather), 0, 1)
    alfa = alfa * alfa * (3 - 2 * alfa)
    # tuvalin ORIJINAL disindaki yeni yarim: kenar komsulugu icin orijinal yalniz ic dikdortgende tam
    out = Nf.copy()
    out[oy:oy + h, ox:ox + w] = Of * alfa[..., None] + Nf[oy:oy + h, ox:ox + w] * (1 - alfa[..., None])
    out = np.clip(out + 0.5, 0, 255).astype(np.uint8)
    # orta alan ORIJINAL pikseller kaniti: feather icindeki ic dikdortgende birebir esit mi
    f = feather
    ic = out[oy + f:oy + h - f, ox + f:ox + w - f]; ic0 = O[f:h - f, f:w - f]
    birebir = bool(np.array_equal(ic, ic0))
    # dikis farki: feather bandinda (orijinal kenari - yeni resim) ortalama mutlak fark (renk eslesmeli)
    rap = dict(olcek_yeni_px_per_birim=round(s, 4), yeniden_buyutme=round(s_inv, 3), donme_derece=round(ang, 3), eslesme=nes, inlier=inl,
               orta_alan_cozunurluk_kaybi_dogrusal_yuzde=round((1 - s) * 100, 1), orta_alan_piksel_kaybi_alan_yuzde=round((1 - s * s) * 100, 1),
               tuval=[int(W), int(H)], oran=round(W / H, 3), orijinal_ofset=[int(ox), int(oy)], yan_serit_genislik_px=[int(ox), int(W - ox - w)], ust_alt_px=[int(oy), int(H - oy - h)],
               yan_serit_cozunurluk_kaybi_yuzde=round((1 - s) * 100, 1), dikis_fark_once=round(fark0, 2), dikis_fark_sonra=round(fark1, 2), orta_alan_birebir=birebir, feather=feather)
    return out, rap

def main():
    a = [x for x in sys.argv[1:] if not x.startswith('--')]
    if len(a) < 3: raise SystemExit(__doc__)
    O, N = yukle(a[0]), yukle(a[1])
    oran = float(arg('oran', '0')) or None
    out, rap = hizala(O, N, oran, int(arg('feather', '24')), arg('renk', '1') == '1', arg('yontem', 'sift'), int(arg('ust', '-1')) if arg('ust', None) is not None else None, int(arg('alt', '-1')) if arg('alt', None) is not None else None)
    Image.fromarray(out).save(a[2]); json.dump(rap, open(a[2] + '.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(json.dumps(rap, ensure_ascii=False, indent=1))

if __name__ == '__main__': main()
