"""Büyük dokuları GPU sıkıştırmalı KTX'e çevirir (GitHub Actions'ta çalışır, bkz .github/workflows/gpu_doku.yml).
Girdi: assets/**/*.webp (ve .png) içinde megapikseli --mp'den büyük olanlar (assets/_tam, assets/gpu hariç).
Çıktı: assets/gpu/astc/<yol>.ktx (iOS) ve assets/gpu/etc2/<yol>.pvr (Android) + araclar/gpu_doku_rapor.json
(her dosya için boyut, webp ve sıkıştırılmış bayt ile çözülmüş RGBA bayt: oyundaki bellek bütçesi bunlarla hesaplanır).
Oyun: cihazın WEBGL_compressed_texture_astc / _etc destek denetimi ile uygun KTX'i yükler, yoksa webp'ye düşer.
Ortam: ASTCENC, ETCPAK = ikili yolları. Yerelde çalıştırmak için ikisi kurulu olmalı; iş bilgisayarına kurulum YAPILMAZ."""
import os, sys, json, subprocess, argparse, shutil, tempfile
from PIL import Image
ap = argparse.ArgumentParser()
ap.add_argument('--mp', type=float, default=0.9)
ap.add_argument('--astc-blok', default='4x4')
ap.add_argument('--liste', help='yalnız bu dosyalar (satır satır yol); yoksa hepsi')
a = ap.parse_args()
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(KOK)
ASTC, ETC = os.environ.get('ASTCENC'), os.environ.get('ETCPAK')
if not ASTC: sys.exit('ASTCENC ortam değişkeni gerekli (Actions kurar)')
if not ETC: print('UYARI: ETCPAK yok, yalnız ASTC üretilecek')
if a.liste: aday = [l.strip() for l in open(a.liste) if l.strip()]
else:
    aday = []
    for kok, ds, fs in os.walk('assets'):
        if kok.startswith(('assets/gpu', 'assets/_tam')): continue
        aday += [os.path.join(kok, f).replace('\\', '/') for f in fs if f.endswith(('.webp', '.png'))]
rapor = {}
for yol in sorted(aday):
    im = Image.open(yol)
    W, H = im.size
    if W * H / 1e6 < a.mp: continue
    # ASTC/ETC2 blok hizası: genişlik/yükseklik 4'ün katı olmalı; değilse kenar saydam doldurulur, kırpma boyutu rapora yazılır
    W4, H4 = (W + 3) // 4 * 4, (H + 3) // 4 * 4
    t = tempfile.mkdtemp()
    kaynak = os.path.join(t, 'k.png')
    tuval = Image.new('RGBA', (W4, H4), (0, 0, 0, 0)); tuval.paste(im.convert('RGBA'), (0, 0)); tuval.save(kaynak)
    rel = yol[len('assets/'):].rsplit('.', 1)[0] + '.ktx'
    govde = yol[len('assets/'):].rsplit('.', 1)[0]
    cikti = {'astc': f'assets/gpu/astc/{govde}.ktx'}
    os.makedirs(os.path.dirname(cikti['astc']), exist_ok=True)
    subprocess.run([ASTC, '-cl', kaynak, cikti['astc'], a.astc_blok, '-medium'], check=True)
    if ETC:
        # etcpak yalnız PVR/DDS kabı yazar (KTX yok); Phaser 3.90 PVR okur
        cikti['etc2'] = f'assets/gpu/etc2/{govde}.pvr'
        os.makedirs(os.path.dirname(cikti['etc2']), exist_ok=True)
        subprocess.run([ETC, '-c', 'etc2_rgba', kaynak, cikti['etc2']], check=True)
    rapor[yol] = {'w': W, 'h': H, 'w4': W4, 'h4': H4, 'webp_bayt': os.path.getsize(yol), 'rgba_bayt': W4 * H4 * 4,
                  **{ad + '_bayt': os.path.getsize(f) for ad, f in cikti.items()}}
    shutil.rmtree(t)
json.dump(rapor, open('araclar/gpu_doku_rapor.json', 'w'), indent=1)
top = lambda k: sum(v.get(k, 0) for v in rapor.values()) / 2**20
print(f"{len(rapor)} doku: RGBA {top('rgba_bayt'):.0f} MB -> ASTC {top('astc_bayt'):.0f} MB, ETC2 {top('etc2_bayt'):.0f} MB")
