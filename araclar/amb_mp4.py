"""N167-3: ambiyans videoları -> canli/amb_*.mp4 (H.264, ses yok, 30 kare/sn, her 30 karede anahtar kare, +faststart).
GitHub Actions'ta (amb_uret.yml) çalışır; yerelde ffmpeg varsa da çalışır.
Kullanım: python araclar/amb_mp4.py <ham_klasor (amb_*.mp4 kaynaklar)> <cikti_klasor>
Döngü: kaynakta ilk-son kare özdeş (fark 0); son kare atılır, böylece son->ilk geçişi olağan bir adım olur.
Doğrulama: kodlanmış mp4'ün son->ilk geçişi, kaynağın son->ilk adımından en çok 0,5/255 (8 bit ortalama mutlak fark) fazla olmalı.
Boyutlar (yuvarlak): huzme 960x540, kül ve toz 1280x720, mum 360x360. crf 18: seyrek küçük parçacıklar ve ince derecelenme korunur."""
import os, sys, subprocess, cv2, numpy as np
HAM, CIK = sys.argv[1], sys.argv[2]
AMB = {'amb_altin_huzme': (960, 540), 'amb_kul': (1280, 720), 'amb_mum_isigi': (360, 360), 'amb_toz': (1280, 720), 'amb_koyu_toz_kul': (1280, 720)}
# N182: ADI VERILENLER disinda her sey islenir: komut satirinda 3. arguman olarak virgullu ad listesi (orn. amb_kul,amb_toz,amb_koyu_toz_kul) verilirse yalniz onlar
SEC = sys.argv[3].split(',') if len(sys.argv) > 3 else list(AMB)
FFMPEG = os.environ.get('FFMPEG', 'ffmpeg')
os.makedirs(CIK, exist_ok=True)

class Kareler:
    """Bellek dostu okuma (N182: 1080p/240 kare int64 ile 5 GB tutuyordu): yalniz sayi, ilk, son ve sondan bir onceki kare uint8 tutulur."""
    def __init__(self, yol, w=None, h=None):
        c = cv2.VideoCapture(yol); self.n = 0; self.ilk = self.son = self.once = None
        while True:
            ok, x = c.read()
            if not ok: break
            if w: x = cv2.resize(x, (w, h), interpolation=cv2.INTER_AREA)
            if self.ilk is None: self.ilk = x
            self.once, self.son = self.son, x; self.n += 1
    def __len__(self): return self.n

for ad in SEC:
    w, h = AMB[ad]
    kaynak = os.path.join(HAM, ad + '.mp4'); cikti = os.path.join(CIK, ad + '.mp4')
    n = int(cv2.VideoCapture(kaynak).get(cv2.CAP_PROP_FRAME_COUNT))
    ks = Kareler(kaynak, w, h)
    ozdes = np.abs(ks.ilk.astype(int) - ks.son.astype(int)).mean() == 0
    son = len(ks) - 1 if ozdes else len(ks)
    subprocess.run([FFMPEG, '-v', 'error', '-y', '-i', kaynak, '-an', '-vf', f'trim=end_frame={son},setpts=PTS-STARTPTS,scale={w}:{h}:flags=area,format=yuv420p',
                    '-r', '30', '-c:v', 'libx264', '-preset', 'slow', '-crf', '18', '-g', '30', '-keyint_min', '30', '-sc_threshold', '0', '-profile:v', 'high', '-level', '4.0',
                    '-movflags', '+faststart', cikti], check=True)
    ok = Kareler(cikti)
    kd = float(np.abs((ks.once if ozdes else ks.son).astype(int) - ks.ilk.astype(int)).mean()); cd = float(np.abs(ok.son.astype(int) - ok.ilk.astype(int)).mean())
    print(f'{ad}: kaynak {n} kare, cikti {len(ok)} kare, {os.path.getsize(cikti)} bayt, dongu gecisi {cd:.4f} (kaynak {kd:.4f})', flush=True)
    assert len(ok) == son, 'kare sayisi tutmuyor'
    assert cd <= kd + 0.5, 'dongu dikisi belirgin'
