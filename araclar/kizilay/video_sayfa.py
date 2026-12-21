"""hale/isabet mp4 -> kare izgarasi webp + json; tac_giyme -> webm (cv2/VP9, 1280x720) ; python -E -P video_sayfa.py HAM CIKTI"""
import sys, os, json, cv2, numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from vid import kareler
HAM, CIKTI = sys.argv[1:3]
def izgara(kar, fw, cols):
    rows = -(-len(kar) // cols)
    S = np.zeros((rows * fw, cols * fw, 3), np.uint8)
    for i, f in enumerate(kar):
        r, c = divmod(i, cols)
        S[r * fw:(r + 1) * fw, c * fw:(c + 1) * fw] = cv2.resize(f, (fw, fw), interpolation=cv2.INTER_AREA)
    return S
def yaz(ad, S, info, q=82):
    Image.fromarray(cv2.cvtColor(S, cv2.COLOR_BGR2RGB)).save(os.path.join(CIKTI, ad + '.webp'), quality=q, method=6)
    json.dump(info, open(os.path.join(CIKTI, ad + '.json'), 'w'))
    print(ad, S.shape, os.path.getsize(os.path.join(CIKTI, ad + '.webp')), info)
# HALE: 90 kare -> her 3. + son kare (ilk ile ayni): 31 kare, dongu 30 degil: 0..29 oynar, 30. = ilk
L = kareler(os.path.join(HAM, 'kizilay_hale.mp4'))
sec = list(range(0, len(L) - 1, 3)) + [len(L) - 1]
kar = [L[i] for i in sec]
fark = int(np.abs(kar[0].astype(int) - kar[-1].astype(int)).sum())
print('hale kare', len(kar), 'sayfa ilk-son fark (tam cozunurluk)', fark)
S = izgara(kar, 256, 6)
# izgaradan geri oku: ilk ve son hucre farki (olcum kesin)
fw = 256
h0 = S[0:fw, 0:fw]; r, c = divmod(len(kar) - 1, 6); h1 = S[r * fw:(r + 1) * fw, c * fw:(c + 1) * fw]
print('hale izgara ilk-son fark', int(np.abs(h0.astype(int) - h1.astype(int)).sum()))
yaz('kizilay_hale', S, dict(frameWidth=256, frameHeight=256, frames=len(kar), dongu=len(kar) - 1, ax=0.5, ay=0.5, sure=3000), q=88)
# ISABET: 0 (siyah), 1-3 (duz beyaz daire) ve 28-29 (siyah) atilir; ilk kalan kare sicak tona cekilir
L = kareler(os.path.join(HAM, 'kizilay_isabet.mp4'))
kar = [f.copy() for f in L[4:28]]
# beyaz patlamayi setin turuncu diline esle: ilk iki kalan karede acik (neredeyse beyaz) pikseller sicak sarisina cekilir
for k, w in ((0, 0.75), (1, 0.45)):
    f = kar[k].astype(np.float32)
    mn = f.min(2, keepdims=True) / 255.0
    sicak = f * np.array([0.38, 0.78, 1.0], np.float32)   # BGR: B kisilir, G hafif
    kar[k] = np.clip(f * (1 - w * mn) + sicak * (w * mn), 0, 255).astype(np.uint8)
S = izgara(kar, 256, 6)
yaz('kizilay_isabet', S, dict(frameWidth=256, frameHeight=256, frames=len(kar), ax=0.5, ay=0.5, sure=800), q=88)
# TAC GIYME: webm (VP9) 1280x720 30 fps; mp4 aynen (H.264, ffmpeg yok -> yeniden kodlanamaz)
c = cv2.VideoCapture(os.path.join(HAM, 'kizilay_tac_giyme.mp4'))
w = cv2.VideoWriter(os.path.join(CIKTI, 'kizilay_tac_giyme.webm'), cv2.VideoWriter_fourcc(*'VP90'), 30, (1280, 720))
n = 0
while True:
    ok, f = c.read()
    if not ok: break
    w.write(cv2.resize(f, (1280, 720), interpolation=cv2.INTER_AREA)); n += 1
w.release(); print('webm kare', n, os.path.getsize(os.path.join(CIKTI, 'kizilay_tac_giyme.webm')))
