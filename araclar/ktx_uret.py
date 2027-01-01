"""N38: animasyon sayfalarını (assets/anim_* ve assets/kl/anim_*) KTX2'ye kodlar. Actions'ta çalışır (BASISU ortam değişkeni).
kullanım: python araclar/ktx_uret.py kule=1,dusman=1,boss=1,kahraman=1,diger=1
çıktı: cikti/assets/ktx/...  Ardından depoya kopyalanıp araclar/ktx_tablo.py çalıştırılır."""
import glob, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from basis_deneme import hazirla, kirp_tablosu

# tek görsellerden webp KALACAKLAR: pikseli/boyutu kodla okunanlar, tileSprite ile döşenenler (sıkıştırılmış doku döşenemez),
# haritalar (sonraki tur) ve açılış seti
TEKIL_HARIC = re.compile(r'^(anim_|harita_|tablo_|vaka|dunya_|ana_|logo_|acilis|yuk_ipucu|yukleme_|panel_kucuk$|konusma_kutusu|'
                         r'bulut_golgesi|sis_seridi|z_xp_dolgu|sv_boss_dolgu|.*_maske$|'
                         # camlı görseller (araclar/cam_uret.py): webp kalır
                         r'dugme_|ui_dugme_yuvarlak$|brf_dugme_savas$|ipucu_balonu$|ui_bilgi_karti$|ui_ipucu_seridi$|hud_kaynak_plakasi$|z_fiyat_plakasi$|paket_karti|menu_ad_plakasi$|kimlik_metin_plakasi$|z_odul_karti$|ganimet_cerceve_|kh_kart$)')

def tekiller(kok):
    return sorted(f.replace(os.sep, '/') for d in ('assets/*.webp', 'assets/k/*.webp', 'assets/kl/*.webp') for f in glob.glob(d, root_dir=kok)
                  if not TEKIL_HARIC.match(os.path.splitext(os.path.basename(f))[0]))

def tur(ad):
    for t in ('kule', 'dusman', 'boss', 'kahraman'):
        if ad.startswith('anim_' + t + '_'): return t
    return 'diger'

if __name__ == '__main__':
    rdo = dict(p.split('=') for p in sys.argv[1].split(','))
    seviye = sys.argv[2] if len(sys.argv) > 2 and sys.argv[2] else '4'
    tablo = kirp_tablosu()
    # asıl sayfalar yayınlanmayan kaynak-gorseller dalında (KAYNAK: o dalın çalışma dizini)
    kok = os.environ.get('KAYNAK', '.')
    tekil = len(sys.argv) > 3 and sys.argv[3] == 'tekil'
    liste = tekiller(kok) if tekil else sorted(f.replace(os.sep, '/') for d in ('assets/anim_*.webp', 'assets/kl/anim_*.webp') for f in glob.glob(d, root_dir=kok))
    if os.environ.get('LISTE'):
        sec = re.compile('^(' + os.environ['LISTE'] + ')$')
        liste = sorted(f.replace(os.sep, '/') for d in ('assets/*.webp', 'assets/kl/*.webp') for f in glob.glob(d, root_dir=kok) if sec.match(os.path.splitext(os.path.basename(f))[0]))
        print(len(liste), 'seçili')
    assert liste, 'kaynak sayfa yok: ' + kok
    parca = os.environ.get('PARCA', '')
    if parca:
        assert parca in ('1', '2', '3', '4'), 'PARCA 1..4 olmalı'
        liste = liste[int(parca) - 1::4]
    def kodla(yol):
        dosya = os.path.join(kok, yol)
        ad = os.path.splitext(os.path.basename(yol))[0]
        alt = os.path.dirname(yol)[len('assets/'):]
        alt = alt + '/' if alt else ''
        png = 'hazir/%s%s.png' % (alt, ad); cik = 'cikti/assets/ktx/' + alt
        os.makedirs('hazir/' + alt, exist_ok=True); os.makedirs(cik, exist_ok=True)
        hazirla(dosya, tablo, yol).save(png)
        r = rdo.get(tur(ad), rdo['diger'])
        subprocess.run([os.environ['BASISU'], '-ktx2', '-uastc', '-uastc_level', seviye, *([] if float(r) == 0 else ['-uastc_rdo_l', r]),
                        '-no_multithreading', png, '-output_path', cik], check=True, stdout=subprocess.DEVNULL)
        return os.path.getsize(dosya), os.path.getsize(cik + ad + '.ktx2')
    with ThreadPoolExecutor(os.cpu_count()) as h:
        boy = list(h.map(kodla, liste))
    ozet = '%d görsel, webp %.0f MB -> ktx2 %.0f MB' % (len(boy), sum(a for a, _ in boy) / 1048576, sum(b for _, b in boy) / 1048576)
    open('cikti/boyutlar.txt', 'w', encoding='utf-8').write(ozet + '\n'); print(ozet)
