"""N176: en buyuk KTX2 dosyalarini (araclar/etc1s_liste.txt) farkli kodlayici ayarlariyla yeniden kodlar, ktx_olcum karsi olcusuyle (PSNR/SSIM/blok/bant) ve boyutla karsilastirir.
Actions'ta calisir (etc1s_olcum.yml): BASISU = basisu yolu, KAYNAK = kaynak-gorseller dali. Cikti: cikti/rapor.md + cikti/kirpik/*.jpg
Ayarlar: mevcut UASTC (baz), ETC1S q128/c2, q192/c4, q255/c5, UASTC seviye 4 + rdo 1 (RDO onceki turlarda esigi gecmemisti; yine olculur)."""
import os, subprocess, sys, tempfile, json
import numpy as np
sys.argv = ['x']
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ktx_olcum as K
from basis_deneme import hazirla, kirp_tablosu
AYAR = {
    'etc1s_q128': ['-ktx2', '-q', '128', '-comp_level', '2'],
    'etc1s_q192': ['-ktx2', '-q', '192', '-comp_level', '4'],
    'etc1s_q255': ['-ktx2', '-q', '255', '-comp_level', '5'],
    'uastc_rdo1': ['-ktx2', '-uastc', '-uastc_level', '4', '-uastc_rdo_l', '1'],
}
def main():
    bas = os.environ['BASISU']; liste = [l.split() for l in open('araclar/etc1s_liste.txt') if l.strip()][:int(os.environ.get('SINIR', '30'))]
    tab = kirp_tablosu(); p = K.coz_acik(); os.makedirs('cikti/kirpik', exist_ok=True)
    gec = tempfile.mkdtemp(); sat = []; toplam = {a: [0, 0] for a in ['uastc_baz'] + list(AYAR)}
    for asil, ktx in liste:
        yol = K.asil_yol(asil)
        if not yol: print('kaynak yok', asil); continue
        ad = os.path.splitext(os.path.basename(asil))[0]
        png = os.path.join(gec, ad + '.png'); hazirla(yol, tab, asil if ad.startswith('anim_') else None).save(png)
        satir = {'ad': ad}
        var = {'uastc_baz': ktx}
        for a, arg in AYAR.items():
            od = os.path.join(gec, a); os.makedirs(od, exist_ok=True)
            subprocess.run([bas, *arg, png, '-output_path', od], check=True, stdout=subprocess.DEVNULL)
            var[a] = os.path.join(od, ad + '.ktx2')
        for a, k in var.items():
            r = K.olc(asil, os.path.abspath(k), tab, p); sz = os.path.getsize(k)
            satir[a] = (sz, r['psnr'], r['ssim'], r['blok'], r['bant']); toplam[a][0] += sz
            toplam[a][1] += 1 if (r['psnr'] >= K.E_PSNR and r['ssim'] >= K.E_SSIM and r['bant'] <= K.E_BANT and not (r['blok'] > K.E_BLOK and r['blok'] - r['blok0'] > 0.08)) else 0
            if a == 'etc1s_q192': K.kirpik(r, 'cikti/kirpik/%s_etc1s_q192.jpg' % ad)
        sat.append(satir); print(ad, {a: (round(v[0] / 1024), round(v[1], 1), round(v[2], 3)) for a, v in satir.items() if a != 'ad'}, flush=True)
    o = ['# ETC1S / UASTC ayar olcumu (en buyuk %d KTX2)' % len(sat), '', 'Esik: PSNR>=32, SSIM>=0,975, blok/bant esikleri (ktx_olcum). Hucre: KB / PSNR / SSIM', '',
         '| dosya | ' + ' | '.join(['uastc_baz'] + list(AYAR)) + ' |', '|---|' + '---|' * (1 + len(AYAR))]
    for s in sat: o.append('| %s | ' % s['ad'] + ' | '.join('%d / %.1f / %.3f' % (s[a][0] / 1024, s[a][1], s[a][2]) for a in ['uastc_baz'] + list(AYAR)) + ' |')
    o += ['', '| ayar | toplam MB | baza oran | esigi gecen dosya |', '|---|---|---|---|']
    b = toplam['uastc_baz'][0]
    for a, (sz, g) in toplam.items(): o.append('| %s | %.1f | %.2f | %d / %d |' % (a, sz / 1048576, sz / b, g, len(sat)))
    open('cikti/rapor.md', 'w', encoding='utf-8').write('\n'.join(o) + '\n'); print('\n'.join(o[-8:]))
main()
