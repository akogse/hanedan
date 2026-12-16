"""N36: örnek görselleri kodlamaya hazırlar (kırpıp paketler, alfayı önceden çarpar) ve farklı RDO değerleriyle
KTX2 (UASTC + zstd) üretir. Actions'ta çalışır; BASISU ortam değişkeni basisu yolunu verir.
kullanım: python araclar/basis_deneme.py 1,2,3,4 [seviye 0-4] [ad parçaları]; rdo=0: RDO kapalı   (depo kökünden; çıktı: cikti/)
Aynı hazırlık yerelde `hazirla()` ile yeniden üretilebildiği için başvuru PNG'leri çıktıya konmaz."""
import json, os, re, struct, subprocess, sys
from PIL import Image

LISTE = ['assets/anim_kule_gozcu_1_saldiri_sag.webp', 'assets/anim_kule_gozcu_1_bekle.webp',
         'assets/anim_dusman_ates_iblisi_yuru.webp', 'assets/anim_boss_iskar_yuru.webp',
         'assets/anim_kahraman_aldric_saldiri.webp', 'assets/tablo_stage4_tam.webp', 'assets/harita_cag1.webp']

def kirp_tablosu():
    s = open('kaynak/oyun.js', encoding='utf-8').read()
    return json.loads(re.search(r'// KIRP-BAS[^\n]*\nvar KIRP = (.*?);\n// KIRP-SON', s, re.S).group(1))

def hazirla(yol, tablo, anahtar=None):
    """oyundaki KIRP_YAMA ile aynı paketleme + ön-çarpılmış alfa"""
    im = Image.open(yol).convert('RGBA')
    anahtar = anahtar or yol
    k = tablo.get(anahtar)
    if k:
        fw, fh, gen, W, H, d = k
        n, sutun = len(d) // 4, im.width // fw
        x = y = h = 0
        yer = {}
        for i in sorted(range(n), key=lambda i: -d[i * 4 + 3]):
            w = d[i * 4 + 2]
            if x + w > W:
                y += h + 2; x = 0; h = 0
            yer[i] = (x, y); x += w + 2; h = max(h, d[i * 4 + 3])
        out = Image.new('RGBA', (W, H))
        for i in range(n):
            bx, by, w, hh = d[i * 4:i * 4 + 4]
            sx, sy = i % sutun * fw + bx, i // sutun * fh + by
            out.paste(im.crop((sx, sy, sx + w, sy + hh)), yer[i])
        im = out
    # blok sıkıştırma: boyutlar 4'ün katı
    W4, H4 = (im.width + 3) // 4 * 4, (im.height + 3) // 4 * 4
    if (W4, H4) != im.size:
        b = Image.new('RGBA', (W4, H4)); b.paste(im, (0, 0)); im = b
    return Image.frombytes('RGBA', im.size, im.convert('RGBa').tobytes())

if __name__ == '__main__':
    rdo = [r.strip() for r in (sys.argv[1] if len(sys.argv) > 1 else '1,2,3,4').split(',')]
    seviye = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else '2'
    suzgec = [a for a in (sys.argv[3] if len(sys.argv) > 3 else '').split(',') if a]
    tablo, satir = kirp_tablosu(), []
    os.makedirs('hazir', exist_ok=True)
    for yol in (y for y in LISTE if not suzgec or any(a in y for a in suzgec)):
        ad = os.path.splitext(os.path.basename(yol))[0]
        png = 'hazir/%s.png' % ad
        im = hazirla(yol, tablo); im.save(png)
        for r in rdo:
            cik = 'cikti/rdo%s' % r
            os.makedirs(cik, exist_ok=True)
            rdo_ayar = [] if float(r) == 0 else ['-uastc_rdo_l', r]
            subprocess.run([os.environ['BASISU'], '-ktx2', '-uastc', '-uastc_level', seviye, *rdo_ayar, png, '-output_path', cik], check=True)
            k = '%s/%s.ktx2' % (cik, ad)
            with open(k, 'rb') as f:
                ustsik = struct.unpack('<I', f.read(48)[44:48])[0]   # 2 = zstd
            satir.append('%s rdo=%s %dx%d webp=%d ktx2=%d ustsikistirma=%d' % (
                ad, r, im.width, im.height, os.path.getsize(yol), os.path.getsize(k), ustsik))
    open('cikti/boyutlar.txt', 'w').write('\n'.join(satir) + '\n')
    print('\n'.join(satir))
