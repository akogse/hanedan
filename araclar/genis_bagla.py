# E v2 baglama: birlesik tuval -> assets/tablo_stage<N>_tam_e.webp (2x doku, orta alan onayli orijinalin gercek pikselleri) + kaynak/oyun.js TABLO (genis_resim/genis_resim_y, ex/ey) + TABLO_VIDEO.
# Kullanim: python -X utf8 -E araclar/genis_bagla.py <N> [<N>...]    (girdi: notlar/inceleme/e_paketi_v2/birlestirme/harita0N/stage<N>_tam_birlesik.png)
import os, sys, re, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_birlestir as B
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(KOK, 'kaynak', 'oyun.js'); s = open(p, encoding='utf-8').read()
for n in sys.argv[1:]:
    key = 'stage%s_tam' % n; js = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8'))
    out1 = np.array(Image.open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'birlestirme', 'harita%02d' % int(n), key + '_birlesik.png')).convert('RGB'))
    O2 = np.array(Image.open(os.path.join(KOK, 'assets', js['img'] + '.webp')).convert('RGB'))
    out, sc = B.tam_cozunurluk(O2, out1, js['yan_px'], js['ust_alt_px'])
    yeni = 'tablo_stage%s_tam_e' % n; Image.fromarray(out).save(os.path.join(KOK, 'assets', yeni + '.webp'), 'WEBP', quality=88, method=4); print(yeni, out.shape[1], 'x', out.shape[0], 'olcek', round(sc, 3))
    eski = js['img']
    # kayit satiri
    satir = '    %s: "assets/%s.webp",' % (eski, eski); assert satir in s, satir
    if ('    %s: "assets/%s.webp",' % (yeni, yeni)) not in s: s = s.replace(satir, satir + '\n    %s: "assets/%s.webp",' % (yeni, yeni), 1)
    # TABLO girdisi
    i = s.index('  harita_%s: {' % key); j = s.index('\n  },', i); t = s[i:j]; t0 = t
    t = re.sub(r'img: "[^"]+",', 'img: "%s",' % yeni, t, 1)
    o = js['TABLO_oneri']
    t = re.sub(r'\n    ex: [\d.]+,', '', t, 1); t = re.sub(r'\n    ey: [\d.]+,', '', t, 1)
    t = t.replace('\n    sh: 1024,', '\n    sh: 1024,\n    // N268 E v2: genisletilmis (3:2) tuval, orta alan ONAYLI ORIJINAL; ex/ey = genislesme.json TABLO_oneri; genis_resim/_y = her yana/ust-alta eklenen dunya birimi (kapi + video pad)\n    ex: %s,\n    ey: %s,\n    genis_resim: %s,\n    genis_resim_y: %s,' % (o['ex'], o['ey'], js['yan_dunya'], js['dikey_dunya']), 1)
    s = s[:i] + t + s[j:]
    # video
    for ek in (eski.replace('tablo_', '', 1),):
        m = re.search(r'\n  %s: (\[[^\]]+\]),' % re.escape(ek), s)
        if m and ('\n  %s_e: ' % key) not in s: s = s.replace(m.group(0), m.group(0) + '\n  %s_e: %s, // N268: E v2 (video+maske eski orta alanda, pad kadar iceri)' % (key, m.group(1).replace(ek, key + '_e') if False else m.group(1)), 1)
        print(key, 'video', bool(m))
open(p, 'w', encoding='utf-8').write(s)
