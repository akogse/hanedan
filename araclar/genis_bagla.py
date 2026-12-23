# E v2 baglama: birlesik tuval -> assets/tablo_stage<N>_tam_e.webp (2x doku, orta alan onayli orijinalin gercek pikselleri) + kaynak/oyun.js TABLO (genis_resim/genis_resim_y, ex/ey) + TABLO_VIDEO.
# Kullanim: python -X utf8 -E araclar/genis_bagla.py <N> [<N>...]    (girdi: notlar/inceleme/e_paketi_v2/birlestirme/harita0N/stage<N>_tam_birlesik.png)
import os, sys, re, json
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import e_birlestir as B
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
p = os.path.join(KOK, 'kaynak', 'oyun.js'); s = open(p, encoding='utf-8').read()
YEN = '--yenile' in sys.argv   # N282: yalniz doku+json yeniden yaz (TABLO'ya dokunma)
for n in [x for x in sys.argv[1:] if not x.startswith('--')]:
    n, sfx = (n[:-1], 'donus') if n.endswith('d') else (n, 'tam')   # N279: '1d' -> stage1_donus
    key = 'stage%s_%s' % (n, sfx); js = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8'))
    out1 = np.array(Image.open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'birlestirme', 'harita%02d' % int(n) + ('' if sfx == 'tam' else '_donus') if (sfx == 'donus' or not os.path.isdir(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', 'birlestirme', 'harita%02d_tam' % int(n)))) else 'harita%02d_tam' % int(n), key + '_birlesik.png')).convert('RGB'))
    O2 = np.array(Image.open(os.path.join(KOK, 'assets', js['img'] + '.webp')).convert('RGB'))
    kt = B.kirpik_tam(js, key)   # N282: 21:9 kirpik harita: ortada TAM onayli orijinal, serit gelen/ orijinalinden
    ust_ = js['ust_alt_px']
    if kt: O2, ust_ = kt[1], kt[2]
    out, sc = B.tam_cozunurluk(O2, out1, js['yan_px'], ust_, azami=10 ** 6)   # N269: kucultme YOK; genislik >4096 ise yan yana parcalanir
    yeni = 'tablo_stage%s_%s_e' % (n, sfx); H, W = out.shape[:2]; LIM = 4096; F = O2.shape[1] / js['onayli_resim_px'][0]   # F: doku px / mantiksal px (2.0)
    assert H <= LIM, 'yukseklik >4096: satir bolme gerekir'
    nx = -(-W // LIM); q32 = int(2 * F * 8)   # sinirlar 32 px (webp blok ve mantiksal tam sayi) hizali
    bx = [0] + [(W * i // nx) // q32 * q32 for i in range(1, nx)] + [W]
    parcalar = []
    for c in range(nx):
        x0, x1 = bx[c], bx[c + 1]; ad = yeni if nx == 1 else yeni + '_' + 'abcdefgh'[c]
        Image.fromarray(out[:, x0:x1]).save(os.path.join(KOK, 'assets', ad + '.webp'), 'WEBP', quality=88, method=4); parcalar.append(dict(img=ad, x0=x0, px_w=x1 - x0, px_h=H, w=round((x1 - x0) / F, 2)))
    rec = np.zeros_like(out)
    for q in parcalar:
        a = np.array(Image.open(os.path.join(KOK, 'assets', q['img'] + '.webp')).convert('RGB')); assert a.shape[:2] == (H, q['px_w']) and max(a.shape[:2]) <= LIM; rec[:, q['x0']:q['x0'] + q['px_w']] = a
    d = np.abs(rec.astype(int) - out.astype(int)); tek = np.array(Image.open(os.path.join(KOK, 'assets', parcalar[0]['img'] + '.webp'))) if False else None
    sinir = []   # sinir sutunlarinda (komsu iki sutun) kodlama farki: parcali dikis ile kaynagin ayni noktasi
    for c in range(1, nx):
        x = bx[c]; sinir.append(round(float(np.abs(rec[:, x - 1].astype(int) - out[:, x - 1].astype(int)).mean() + np.abs(rec[:, x].astype(int) - out[:, x].astype(int)).mean()) / 2, 3))
    sonuc = dict(parca_sayisi=nx, tuval_px=[W, H], parcalar=parcalar, kaynakla_ort_fark=round(float(d.mean()), 3), kaynakla_maks_fark=int(d.max()), sinir_sutunu_ort_fark=sinir, not_='parcalar tam bolum (ortusmesiz); oyun kodu cizimde 1 dunya px ortusme ekler; fark = kayipli webp kodlama gurultusu')
    js['parcalar'] = [dict(img=q['img'], px_w=q['px_w'], px_h=q['px_h'], w=q['w']) for q in parcalar] if nx > 1 else None; js['genis_parcalar_test'] = sonuc if nx > 1 else None
    json.dump(js, open(os.path.join(KOK, 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(yeni, W, 'x', H, 'parca', nx, 'kaynak fark ort/maks', sonuc['kaynakla_ort_fark'], sonuc['kaynakla_maks_fark'], 'sinir', sinir)
    if YEN: continue
    eski = js['img']
    # kayit satiri
    satir = '    %s: "assets/%s.webp",' % (eski, eski); assert satir in s, satir
    for q in parcalar:
        if ('    %s: "assets/%s.webp",' % (q['img'], q['img'])) not in s: s = s.replace(satir, satir + '\n    %s: "assets/%s.webp",' % (q['img'], q['img']), 1)
    # TABLO girdisi
    i = s.index('  harita_%s: {' % key); j = s.index('\n  },', i); t = s[i:j]; t0 = t
    t = re.sub(r'img: "[^"]+",', 'img: "%s",' % yeni, t, 1)
    o = js['TABLO_oneri']
    t = re.sub(r'\n    ex: [\d.]+,', '', t, 1); t = re.sub(r'\n    ey: [\d.]+,', '', t, 1)
    t = t.replace('\n    sh: 1024,', '\n    sh: 1024,\n    // N268 E v2: genisletilmis (3:2) tuval, orta alan ONAYLI ORIJINAL; ex/ey = genislesme.json TABLO_oneri; genis_resim/_y = her yana/ust-alta eklenen dunya birimi (kapi + video pad)\n    ex: %s,\n    ey: %s,\n    genis_resim: %s,\n    genis_resim_y: %s,' % (o['ex'], o['ey'], js['yan_dunya'], js['dikey_dunya']), 1)
    if nx > 1: t = t.replace('\n    genis_resim_y:', '\n    genis_parcalar: [%s], // N269: soldan saga, w = mantiksal tuval genisligi (resim px); dokular <=4096 px; img = yalniz mantiksal ad/video anahtari (dokusu yok)\n    genis_resim_y:' % ', '.join('{ img: "%s", w: %s }' % (q['img'], q['w']) for q in parcalar), 1)
    s = s[:i] + t + s[j:]
    # video
    for ek in (eski.replace('tablo_', '', 1),):
        m = re.search(r'\n  %s: (\[[^\]]+\]),' % re.escape(ek), s)
        if m and ('\n  %s_e: ' % key) not in s: s = s.replace(m.group(0), m.group(0) + '\n  %s_e: %s, // N268: E v2 (video+maske eski orta alanda, pad kadar iceri)' % (key, m.group(1).replace(ek, key + '_e') if False else m.group(1)), 1)
        print(key, 'video', bool(m))
if not YEN: open(p, 'w', encoding='utf-8').write(s)
