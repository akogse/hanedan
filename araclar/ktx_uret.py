"""N38: animasyon sayfalarını (assets/anim_* ve assets/kl/anim_*) KTX2'ye kodlar. Actions'ta çalışır (BASISU ortam değişkeni).
kullanım: python araclar/ktx_uret.py kule=0.25,dusman=0.25,boss=0.25,kahraman=0.25,diger=0.25
çıktı: cikti/assets/ktx/...  Ardından depoya kopyalanıp araclar/ktx_tablo.py çalıştırılır."""
import glob, os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(__file__))
from basis_deneme import hazirla, kirp_tablosu

def tur(ad):
    for t in ('kule', 'dusman', 'boss', 'kahraman'):
        if ad.startswith('anim_' + t + '_'): return t
    return 'diger'

if __name__ == '__main__':
    rdo = dict(p.split('=') for p in sys.argv[1].split(','))
    tablo = kirp_tablosu()
    liste = sorted(glob.glob('assets/anim_*.webp') + glob.glob('assets/kl/anim_*.webp'))
    def kodla(yol):
        yol = yol.replace(os.sep, '/')
        ad = os.path.splitext(os.path.basename(yol))[0]
        alt = 'kl/' if yol.startswith('assets/kl/') else ''
        png = 'hazir/%s%s.png' % (alt, ad); cik = 'cikti/assets/ktx/' + alt
        os.makedirs('hazir/' + alt, exist_ok=True); os.makedirs(cik, exist_ok=True)
        hazirla(yol, tablo).save(png)
        subprocess.run([os.environ['BASISU'], '-ktx2', '-uastc', '-uastc_rdo_l', rdo.get(tur(ad), rdo['diger']), '-no_multithreading',
                        png, '-output_path', cik], check=True, stdout=subprocess.DEVNULL)
        return os.path.getsize(yol), os.path.getsize(cik + ad + '.ktx2')
    with ThreadPoolExecutor(os.cpu_count()) as h:
        boy = list(h.map(kodla, liste))
    ozet = '%d sayfa, webp %.0f MB -> ktx2 %.0f MB' % (len(boy), sum(a for a, _ in boy) / 1048576, sum(b for _, b in boy) / 1048576)
    open('cikti/boyutlar.txt', 'w', encoding='utf-8').write(ozet + '\n'); print(ozet)
