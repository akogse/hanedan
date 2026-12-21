"""N164 / paket 11a: gelen panel gölgesi ve 4 ambiyans videosu -> oyun dosyaları.
Kullanım: python -E -P araclar/paket11a_isle.py <ham_klasor>   (ham klasör depo dışında, yeni boş klasör olmalı)
Üretir:
  assets/ui/panel_golge.webp      beyaz zemindeki gölge haritası -> siyah renk + alfa = 255 - değer, yarı boyuta indirilmiş (627x627)
  (ambiyans videoları artık araclar/amb_mp4.py + amb_uret.yml ile mp4; bu betik yalnız gölgeyi üretir. Aşağıdaki webm kolu ESKİ, kullanılmaz)
Gölge ölçüsü (ham 1254x1254, kendi 50% noktalarından): gölge dikdörtgeni x 209..1049, y 371..900; kenar profili x 450..850 ve y 520..730
aralığında sabit (köşe yarıçapı büyük). 9 dilim çizgileri bu sabit aralıkta: ham L450 R404 T520 B524 -> yarı boyutta
PANEL_GOLGE (kaynak/arayuz.js) ile AYNI olmalı: boy 627, sol 225, sağ 202, üst 260, alt 262; panel kenarı (50% noktası)
dilim dışı kenardan sol 104.5, sağ 102.5, üst 185.5, alt 177 piksel içeride (yarı boyut).
KTX2 (basis) yalnız GitHub Actions'ta kodlanır; ambiyanslar bu turda webm (VP9). mp4/H.264 sürümü için ffmpeg gerekir (iOS WebView'in
eski sürümleri için): ffmpeg -i canli/amb_X.webm -c:v libx264 -crf 24 -pix_fmt yuv420p -movflags +faststart canli/amb_X.mp4
"""
import os, sys, cv2, numpy as np
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HAM = sys.argv[1]
# ad: (çıktı genişlik, yükseklik)
AMB = {'amb_altin_huzme': (960, 540), 'amb_kul': (1280, 720), 'amb_mum_isigi': (360, 360), 'amb_toz': (1280, 720)}

def golge():
    from PIL import Image
    g = cv2.imread(os.path.join(HAM, 'panel_golge.png'), cv2.IMREAD_UNCHANGED)
    assert g is not None and g.ndim == 2 and g.shape == (1254, 1254), 'beklenen: 1254x1254 gri'
    a = (255 - g).astype(np.uint8)
    a = cv2.resize(a, (627, 627), interpolation=cv2.INTER_AREA)
    im = np.zeros((627, 627, 4), np.uint8)
    im[..., 3] = a  # renk siyah
    os.makedirs(os.path.join(KOK, 'assets', 'ui'), exist_ok=True)
    yol = os.path.join(KOK, 'assets', 'ui', 'panel_golge.webp')
    Image.fromarray(im, 'RGBA').save(yol, 'WEBP', lossless=True, exact=True)
    print('panel_golge', os.path.getsize(yol), 'bayt; alfa en büyük', a.max(), 'köşe', a[0, 0], a[-1, -1])

def video(ad, w, h):
    c = cv2.VideoCapture(os.path.join(HAM, ad + '.mp4')); k = []
    while True:
        ok, x = c.read()
        if not ok: break
        k.append(x)
    ilksonfark = float(np.abs(k[0].astype(int) - k[-1].astype(int)).mean())
    k = [cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA) for x in k[:-1]] if ilksonfark == 0 else [cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA) for x in k]
    yol = os.path.join(KOK, 'canli', ad + '.webm')
    wr = cv2.VideoWriter(yol, cv2.VideoWriter_fourcc(*'VP90'), 30, (w, h))
    for x in k: wr.write(x)
    wr.release()
    # döngü doğrulama: çıktının son->ilk geçişi, kaynağın son->ilk adımından en çok 0.5 (8 bit ortalama mutlak fark; VP9 anahtar kare gürültüsü) fazla olmalı
    c = cv2.VideoCapture(yol); o = []
    while True:
        ok, x = c.read()
        if not ok: break
        o.append(x.astype(int))
    ard = np.mean([np.abs(o[i + 1] - o[i]).mean() for i in range(0, len(o) - 1, 7)])
    dik = np.abs(o[0] - o[-1]).mean()
    print(f'{ad}: {len(o)} kare, ham ilk-son fark {ilksonfark:.3f}, döngü geçişi {dik:.4f} (olağan ardışık {ard:.4f}), {os.path.getsize(yol)} bayt, enerji oranı {np.sum(o) / np.sum(k[:len(o)]):.3f}')
    kaynak_dikis = float(np.abs(k[-1].astype(int) - k[0].astype(int)).mean())
    print(f'  kaynakta son->ilk adım {kaynak_dikis:.4f}')
    assert dik <= kaynak_dikis + 0.5, 'döngü dikişi belirgin (kodlama gürültüsünü aşıyor)'

if __name__ == '__main__':
    golge()
    if '--webm' in sys.argv:  # eski yol (N167-3 ile bırakıldı): yalnız yerel deneme
        for ad, (w, h) in AMB.items(): video(ad, w, h)
