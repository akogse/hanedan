# N337: n303 video istem kontrolu (N327 kurali video paketlerine). Esik gevsetme yok.
# python -X utf8 -E araclar/n303_video_kontrol.py <teslim/tek klasoru>   (video_*_onhazirlik + <h>_onhazirlik/yuva.json)
# python -X utf8 -E araclar/n303_video_kontrol.py --test [teslim/tek]     kirmizi birim testi + (varsa) gercek paketler
# v1 'YOUR ARTISTIC JUDGEMENT' var ve OUTPUT'tan HEMEN once (arada baska bolum basligi yok)
# v2 haritaya ozel LOCKED: yuva sayisi, road, 1536x1024, dosya adi (.mp4 ya da "file name")
# v3 After the image/video: <=5 Turkce satir (bolum satirlari ya da 'in Turkish, in at most N short lines' cumlesi, N<=5)
# v4 istem kenar/cerceve sabit diyorsa maskede 40 px sol/sag/ust/alt seritler >=%95 siyah
# v5 yuva elipsleri: px=(X+319.5)/1.916, py=(Y+22+453)/1.916 (n337_video.py), r=40 icinde >=%50 siyah; yuva sayisi yuva.json ile ayni (LOCKED'daki sayi)
# v6 beyaz (hareket) orani: bilgi
import os, re, sys, json, glob
import numpy as np
from PIL import Image
TR = re.compile(r'[çğıöşüÇĞİÖŞÜ]|\b(bu|ve|için|ile|neden|önerisi|uygula|yaz|bir|sis|ben)\b', re.I)
SERIT = 40


def px(X, Y):
    return (X + 319.5) / 1.916, (Y + 22 + 453.0) / 1.916


def kontrol(klasor, yuva_json=None):
    out = []
    oku = glob.glob(os.path.join(klasor, 'OKU_video_*.txt'))
    if not oku:
        return [('v0', False, 'OKU_video_*.txt yok')]
    s = open(oku[0], encoding='utf-8-sig').read()
    i0 = s.find('İSTEM (EN)')
    ist = s[i0:] if i0 >= 0 else s
    up = ist.upper()
    ij = up.find('YOUR ARTISTIC JUDGEMENT')
    mo = re.search(r'(?m)^\s*OUTPUT\b', up[ij:]) if ij >= 0 else None
    io = ij + mo.start() if mo else -1
    if ij < 0:
        out.append(('v1', False, "'YOUR ARTISTIC JUDGEMENT' bolumu yok"))
    elif io < 0:
        out.append(('v1', False, 'OUTPUT maddesi yok'))
    else:
        bas = [l for l in ist[ij + 24:io].splitlines() if re.match(r'^\s*(KURALLAR|ADIMLAR|KONTROL|İSTEM|FORBIDDEN)\b', l)]
        out.append(('v1', not bas, "JUDGEMENT OUTPUT'tan hemen once" if not bas else 'JUDGEMENT-OUTPUT arasinda baska bolum: ' + bas[0][:40]))
    yp = json.load(open(yuva_json, encoding='utf-8')) if yuva_json and os.path.exists(yuva_json) else None
    n = len(yp['yuva_dunya']) if yp else None
    il = up.find('LOCKED')
    if il < 0 or (ij >= 0 and il < ij):
        out.append(('v2', False, 'LOCKED listesi yok (JUDGEMENT bolumunden sonra)'))
    else:
        blok = ist[il:io if io > il else il + 2500].lower()
        eks = [k for k, ok in (('yuva sayisi', n is None or re.search(r'\b%d\b' % n, blok) is not None), ('road', 'road' in blok),
                                ('1536x1024', '1536x1024' in blok), ('dosya adi (.mp4 ya da file name)', '.mp4' in blok or 'file name' in blok)) if not ok]
        out.append(('v2', not eks, 'LOCKED haritaya ozel' if not eks else 'LOCKED eksik: ' + ', '.join(eks)))
    ia = max(up.find('AFTER THE IMAGE'), up.find('AFTER THE VIDEO'))
    if ia < 0:
        out.append(('v3', False, "'After the image/video' bolumu yok"))
    else:
        parca = ist[ia:]
        c = re.search(r'in Turkish,? in at most (\d+) short lines', parca, re.I)
        if c:
            out.append(('v3', int(c.group(1)) <= 5, "istem 'Turkish, at most %s lines' diyor" % c.group(1)))
        else:
            sat = []
            for l in parca.splitlines()[1:]:
                if not l.strip():
                    if sat:
                        break
                    continue
                sat.append(l.strip())
            ok = 1 <= len(sat) <= 5 and all(TR.search(l) for l in sat)
            out.append(('v3', ok, '%d satir, Turkce=%s' % (len(sat), bool(sat) and all(TR.search(l) for l in sat))))
    mp = os.path.join(klasor, '2_maske.png')
    if not os.path.exists(mp):
        out.append(('v4', False, '2_maske.png yok'))
        return out
    m = np.array(Image.open(mp).convert('L')) < 128
    H, W = m.shape
    out.append(('v6', True, 'beyaz (hareket) orani %%%.1f (bilgi)' % (100 * (1 - m.mean()))))
    ister = re.search(r'edges|borders|frame', ist, re.I) and re.search(r'still', ist, re.I)
    ser = {'sol': m[:, :SERIT], 'sag': m[:, -SERIT:], 'ust': m[:SERIT], 'alt': m[-SERIT:]}
    kotu = {k: round(100 * float(v.mean())) for k, v in ser.items() if v.mean() < 0.95}
    out.append(('v4', not (ister and kotu), ('kenar seritleri siyah' if not kotu else 'istem kenar sabit diyor, seritte siyah %%: %s (>=95)' % kotu) if ister else 'istem kenar sabit demiyor'))
    if yp:
        yy, xx = np.mgrid[:H, :W]
        kot = []
        for i, (X, Y) in enumerate(yp['yuva_dunya']):
            a, b = px(X, Y)
            d = (xx - a) ** 2 + (yy - b) ** 2 <= 40 ** 2
            f = float(m[d].mean()) if d.any() else 0.0
            if f < 0.5:
                kot.append((i + 1, round(100 * f)))
        out.append(('v5', not kot, 'yuva %d elips siyah' % n if not kot else 'yuva elipsi siyah degil (no, siyah%%): %s' % kot))
    else:
        out.append(('v5', False, 'yuva.json yok'))
    return out


def paketler(kok):
    r = []
    for d in sorted(glob.glob(os.path.join(kok, 'video_*_onhazirlik'))):
        h = os.path.basename(d).split('_')[1]
        r.append((h, d, os.path.join(kok, '%s_onhazirlik' % h, 'yuva.json')))
    return r


def calistir(kok):
    kot = 0
    for h, d, yj in paketler(kok):
        r = kontrol(d, yj)
        k = [x for x in r if not x[1]]
        kot += bool(k)
        print('%s: %s' % (h, 'KIRMIZI' if k else 'YESIL'))
        for kural, ok, msg in r:
            print('   %s %s %s' % (kural, 'ok ' if ok else 'KIRMIZI', msg))
    return kot


def test(kok=None):
    import tempfile, shutil
    from PIL import ImageDraw
    t = tempfile.mkdtemp()
    yd = [[230.0, 520.0], [380.0, 630.0], [950.0, 900.0]]
    jj = os.path.join(t, 'yuva.json')
    json.dump({'yuva_dunya': yd}, open(jj, 'w'))
    im = Image.new('L', (1536, 1024), 255)
    d = ImageDraw.Draw(im)
    for r_ in ([0, 0, 1535, 39], [0, 984, 1535, 1023], [0, 0, 39, 1023], [1496, 0, 1535, 1023]):
        d.rectangle(r_, fill=0)
    for X, Y in yd:
        a, b = px(X, Y)
        d.ellipse([a - 60, b - 34, a + 60, b + 34], fill=0)
    ok_metin = ("VIDEO: x\n\nİSTEM (EN)\nAnimate this wide painting. The extreme left and right edges and top and bottom borders stay completely still.\n"
                "YOUR ARTISTIC JUDGEMENT (important)\nThink like an art director.\nLOCKED: the road, the 3 tower spots, 1536x1024, file harita12_tam.mp4.\n"
                "After the video, write in Turkish, in at most 5 short lines: what you improved.\nOUTPUT: one MP4, file harita12_tam.mp4.\n")
    dosya = os.path.join(t, 'OKU_video_x.txt')
    mk = os.path.join(t, '2_maske.png')

    def yaz(metin, maske=im):
        open(dosya, 'w', encoding='utf-8').write(metin)
        maske.save(mk)
        return kontrol(t, jj)
    yesil = all(x[1] for x in yaz(ok_metin))
    kir = []

    def dene(ad, metin=ok_metin, maske=im):
        kir.append((ad, any(not x[1] for x in yaz(metin, maske))))
    dene('judgement yok', ok_metin.replace('YOUR ARTISTIC JUDGEMENT', 'NOTE'))
    dene('judgement-output arasi baska bolum', ok_metin.replace('OUTPUT:', 'KURALLAR\nOUTPUT:'))
    dene('LOCKED yok', ok_metin.replace('LOCKED', 'NOTE'))
    dene('LOCKED yuva sayisi yok', ok_metin.replace('the 3 tower spots', 'the tower spots'))
    dene('After yok', ok_metin.replace('After the video', 'Done'))
    dene('After 6 satir', ok_metin.replace('at most 5', 'at most 6'))
    a1 = im.copy()
    ImageDraw.Draw(a1).rectangle([0, 0, 39, 1023], fill=255)
    dene('sol serit beyaz', maske=a1)
    a2 = im.copy()
    a, b = px(230.0, 520.0)
    ImageDraw.Draw(a2).ellipse([a - 70, b - 50, a + 70, b + 50], fill=255)
    dene('yuva elipsi beyaz', maske=a2)
    shutil.rmtree(t, ignore_errors=True)
    print('sentetik duzeltilmis ornek: %s' % ('YESIL' if yesil else 'KIRMIZI (HATA)'))
    for ad, k in kir:
        print('bozuk %-36s %s' % (ad, 'KIRMIZI (dogru)' if k else 'YESIL (HATA)'))
    if kok:
        for h, dd, yj in paketler(kok):
            print('gercek %s: %s' % (h, 'KIRMIZI' if any(not x[1] for x in kontrol(dd, yj)) else 'YESIL'))
    hata = (not yesil) or any(not k for _, k in kir)
    print('n303 video kontrol testi: %s' % ('HATA' if hata else 'temiz'))
    return 1 if hata else 0


if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('-')]
    if '--test' in sys.argv:
        sys.exit(test(a[0] if a else None))
    if not a:
        print('kullanim: n303_video_kontrol.py <teslim/tek klasoru>')
        sys.exit(2)
    sys.exit(1 if calistir(a[0]) else 0)
