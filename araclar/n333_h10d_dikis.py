# N333: h10d takim resminin sol dikisi. KAYNAK: onayli HAM resmin (gelen/harita10_donus.png) ilk ~12 sutunu yatay surulmus; genis resim de onu kopyalamis: birlestirmeyi yinelemek kaldirmaz.
# Cozum: yalniz dikis bandi, ayni kompozisyonun ChatGPT duzeltmesinden (gelen/tek/harita10_donus_avlu_duzeltilmis.png: serit orada cizilmis) SIFT hizasiyla, genis gecisle alinir. Bant disi piksel degismez (webp kaybi haric).
# python -X utf8 -E araclar/n333_h10d_dikis.py <taban.webp> <avlu_duzeltilmis.png> <cikti.webp>
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2; from PIL import Image; from resim_genislet_hizala import esle
T = np.asarray(Image.open(sys.argv[1]).convert('RGB')); D = np.asarray(Image.open(sys.argv[2]).convert('RGB')); H, W = T.shape[:2]; assert (W, H) == (3924, 2618)
M, n, i = esle(cv2.resize(T, (W // 2, H // 2), interpolation=cv2.INTER_AREA), D, 'sift'); assert i > 300, i
M = M.astype(np.float32); M[:, :2] *= 2; M[:, 2] = M[:, 2] * 2 + .5; N = cv2.warpAffine(D, M, (W, H), flags=cv2.INTER_LANCZOS4, borderMode=cv2.BORDER_REPLICATE).astype(np.float32); O = T.astype(np.float32)
X0, X1, FX, Y0, Y1, FY = 412, 466, 40, 560, 2200, 90
# yerel ton: bandin iki yanindaki dar komsuluk (serit haric), dikeyde yumusak
yan = np.r_[X0 - FX:X0, X1:X1 + FX]; fark = cv2.GaussianBlur((O[:, yan] - N[:, yan]).mean(1)[:, None, :], (1, 0), sigmaX=1, sigmaY=60).reshape(H, 1, 3); N = N + fark
s = lambda t: (lambda u: u * u * (3 - 2 * u))(np.clip(t, 0, 1)); x, y = np.arange(W), np.arange(H)
K = (s(np.minimum(x - (X0 - FX), X1 + FX - x) / FX)[None, :] * s(np.minimum(y - Y0, Y1 - y) / FY)[:, None])[..., None]; R = np.clip(O * (1 - K) + N * K + .5, 0, 255).astype(np.uint8)
Image.fromarray(R).save(sys.argv[3], 'WEBP', quality=92, method=6); C = np.asarray(Image.open(sys.argv[3]).convert('RGB')).astype(float)
# olcu: serit = yatay turevi komsulugunun cok altinda kalan sutunlar (surulmus piksel)
def serit(a): g = abs(np.diff(a.astype(float), axis=1)).mean(2)[1400:2150]; return round(float(g[:, 430:446].mean() / np.r_[g[:, 380:415].mean(), g[:, 475:510].mean()].mean()), 2)
dis = K[..., 0] == 0; print('inlier', i, '| yatay doku orani (1 = komsusu gibi) once %.2f sonra %.2f' % (serit(T), serit(C)), '| bant disi PSNR %.1f' % (10 * np.log10(255 ** 2 / ((C[dis] - T[dis].astype(float)) ** 2).mean())))
