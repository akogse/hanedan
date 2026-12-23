# N312 (n311_h04d genellemesi) kullanim: n312_birlestir.py <GEL png> <anahtar stageN_tam|donus> <hNNx>
# N311 h04d: duzeltilmis+genis ChatGPT resmi -> E birlesik (duzeltilmis merkez korunur) -> tam cozunurluk tuval.
# 1) DONEN'i onayli orijinale hizala (SIFT), 2) fark bolgeleri (plaka degisiklikleri) -> ORJ' (onayli orijinal + duzeltilmis plaka yamalari), 3) e_birlestir (kenar ChatGPT) 4) 2x tam cozunurluk
import os, sys, json
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_birlestir as B
from resim_genislet_hizala import esle
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GEL = sys.argv[1]; key = sys.argv[2]; hk = sys.argv[3]; OUT = os.path.join(KOK, 'notlar', 'inceleme', 'n312', hk); os.makedirs(OUT, exist_ok=True)
js = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); yan, ust = js['yan_px'], js['ust_alt_px']
O2 = np.array(Image.open(os.path.join(KOK, 'assets', js['img'] + '.webp')).convert('RGB')); O = cv2.resize(O2, (1536, 1024), interpolation=cv2.INTER_AREA)
N = np.array(Image.open(GEL).convert('RGB'))
M, nes, inl = esle(O, N, 'sift'); print('esleme', nes, inl, 'olcek', float(np.hypot(M[0, 0], M[1, 0])), 'kayma', M[0, 2], M[1, 2])
# NOT: N 'genis tuval' 1536x1024; orijinal onun icinde 1202x802 @ (167,111). M: N->O koordinati
Nw = cv2.warpAffine(N, M, (1536, 1024), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE)
fark = np.abs(Nw.astype(np.float32) - O.astype(np.float32)).mean(2); fark = cv2.GaussianBlur(fark, (0, 0), 3)
m = (fark > 28).astype(np.uint8); m[:40] = 0; m[-40:] = 0; m[:, :40] = 0; m[:, -40:] = 0
m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((15, 15), np.uint8)); m = cv2.dilate(m, np.ones((9, 9), np.uint8))
n, lab, st, cen = cv2.connectedComponentsWithStats(m); bol = [(int(st[i, 0]), int(st[i, 1]), int(st[i, 2]), int(st[i, 3]), int(st[i, 4])) for i in range(1, n) if st[i, 4] > 900]
print('degisen bolge', len(bol), bol)
mk = np.zeros((1536, 1024), np.uint8).T.copy()
HARIC = [tuple(map(int, q.split(','))) for q in os.environ.get('HARIC', '').split(';') if q]   # istenmeyen degisiklik bolgeleri (x,y noktasi bbox icindeyse YAMANMAZ: onayli orijinal kalir)
har = []
for i in range(1, n):
    if st[i, 4] > 900:
        bx, by, bw, bh = st[i, :4]
        if any(bx <= q[0] <= bx + bw and by <= q[1] <= by + bh for q in HARIC): har.append((int(bx), int(by), int(bw), int(bh))); continue
        mk[lab == i] = 1
print('haric (onayli orijinal korundu)', har)
cv2.imwrite(os.path.join(OUT, 'degisen_maske.png'), mk * 255)
mf = cv2.GaussianBlur(mk.astype(np.float32), (0, 0), 4); mf = np.clip(mf * 1.0, 0, 1)
Op = O.astype(np.float32) * (1 - mf[..., None]) + Nw.astype(np.float32) * mf[..., None]
# tam cozunurluk: maske ve Nw 2x
f = O2.shape[1] / 1536.0; mf2 = cv2.resize(mf, (O2.shape[1], O2.shape[0]), interpolation=cv2.INTER_LINEAR); Nw2 = cv2.resize(Nw, (O2.shape[1], O2.shape[0]), interpolation=cv2.INTER_LANCZOS4).astype(np.float32)
O2p = np.clip(O2.astype(np.float32) * (1 - mf2[..., None]) + Nw2 * mf2[..., None] + 0.5, 0, 255).astype(np.uint8)
Image.fromarray(O2p).save(os.path.join(OUT, 'orj_duzeltilmis_merkez.png'))
Op1 = cv2.resize(O2p, (1536, 1024), interpolation=cv2.INTER_AREA)
out1, rap = B.birlestir(Op1, N, yan, ust); print(json.dumps(rap, ensure_ascii=False))
Image.fromarray(out1).save(os.path.join(OUT, key + '_birlesik.png')); json.dump(rap, open(os.path.join(OUT, 'birlesik_rapor.json'), 'w'), ensure_ascii=False, indent=1)
out, sc = B.tam_cozunurluk(O2p, out1, yan, ust, azami=10 ** 6); H, W = out.shape[:2]; print('tam cozunurluk', W, H)
Image.fromarray(out).save(os.path.join(OUT, 'tablo_' + key + '_e_tam.png'))
B.goz_karesi(out1, yan, ust, 1024, 1536, os.path.join(OUT, 'dikis_goz.jpg'))
