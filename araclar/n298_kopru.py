# N298: KOPRU AYAGI GECISI maddesi + 3_duzeltme_isaretli.png'ye TURUNCU cerceve (F = yol ucu). Henuz kullaniciya verilmemis ZIP'lere: avlu-4 (51-54) ve birlesik-2 (45-49). Idempotent. Python -X utf8 -E araclar/n298_kopru.py
import os, sys, json, re, glob, zipfile
import cv2, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); KO = os.path.dirname(HERE); SP = os.path.dirname(KO); KUL = os.path.join(KO, 'teslim', 'e_paketi_v2', 'kullanici')
MARK = 'BRIDGE FOOT TRANSITION'
def F_avlu4(d):
    k = re.match(r'\d+_harita(\d+)_(tam|donus)_avlu', os.path.basename(d)); key = 'stage%d_%s' % (int(k.group(1)), k.group(2))
    sys.path.insert(0, os.path.join(SP, 'gb2', 'araclar')); import e_paketi_uret as E, duzeltme2_genel as D
    tb = E.tablo()['harita_' + key]; gj = json.load(open(os.path.join(SP, 'gb2', 'notlar', 'inceleme', 'e_paketi_v2', key, 'genislesme.json'), encoding='utf-8')); cw, ch = gj['yeni_tuval_px']
    kt, Gx, Gy, Gw, s = D.geom(tb, cw); ys = json.load(open(os.path.join(SP, 't270', 'notlar', 'inceleme', 'n295', key + '_olcum.json'), encoding='utf-8'))['B_isik']['yolSon']
    return ((ys[0] - Gx) * s * 1536.0 / cw, (ys[1] - Gy) * s * 1024.0 / ch)
def F_bir(d):
    k = re.match(r'\d+_harita(\d+)_(tam|donus)_birlesik', os.path.basename(d)); key = 'stage%d_%s' % (int(k.group(1)), k.group(2))
    a = json.load(open(os.path.join(KO, 'notlar', 'inceleme', 'n270', key, 'avlu.json'), encoding='utf-8')); p = a['kapi']['dis_nokta_px']; h = a['resim_mantiksal_px'][1]
    return (p[0], p[1] * 1024.0 / h)
def yap(d, F, n3):
    x, y = F; r = (int(x - 140), int(y - 8), int(x + 20), int(y + 72)); r = (max(r[0], 0), max(r[1], 0), min(r[2], 1535), min(r[3], 1023))
    p = os.path.join(d, '3_duzeltme_isaretli.png'); im = cv2.imread(p)
    if im.shape[:2] != (1024, 1536): raise SystemExit('boyut ' + d)
    if not os.path.exists(p + '.oncesi'): cv2.imwrite(p + '.oncesi.png', im); os.replace(p + '.oncesi.png', p + '.oncesi')
    else: im = cv2.imread(p + '.oncesi', cv2.IMREAD_COLOR) if False else cv2.imdecode(np.fromfile(p + '.oncesi', np.uint8), 1)
    cv2.rectangle(im, r[:2], r[2:], (0, 140, 255), 4, cv2.LINE_AA); cv2.putText(im, 'F', (r[0] + 4, r[1] - 8), cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 140, 255), 3, cv2.LINE_AA)
    cv2.imwrite(p, im)
    t = open(os.path.join(d, 'istem.txt'), encoding='utf-8').read()
    madde = (f"{MARK}: at the road end F (about Image {n3} ({round(x)},{round(y)}), inside the ORANGE rectangle in Image {n3} from ({r[0]},{r[1]}) to ({r[2]},{r[3]})) the castle bridge or stairs will meet the ground. Paint the last 60-100 px of the dirt road before F as worn, eroded flagstone paving: soil mixed with stone, ragged scattered edges, the same stone colour and texture as the castle bridge and gate stones; the dirt road must blend softly into this stone (no hard seam, no two different textures meeting along a straight line); the bridge foot will stand ON this paving, so it must look grounded, not stuck on top of the road. Paint ONLY this road-end ground. Do NOT draw any castle, bridge, stairs or gate sprite, and do not move or reshape the road. The orange rectangle is a marking only and must not appear in the result.\n\n")
    if MARK in t:
        t = re.sub(re.escape(MARK) + r': at the road end F.*?result\.\n\n', lambda m: madde, t, flags=re.S)
    else:
        i = t.index('FORBIDDEN'); t = t[:i] + madde + t[i:]
    assert t.index('FORBIDDEN') > t.index(MARK); open(os.path.join(d, 'istem.txt'), 'w', encoding='utf-8').write(t)
    print(os.path.basename(d), 'F', round(x), round(y), r)
def zip_(ad, pat):
    zp = os.path.join(KO, 'teslim', 'e_paketi_v2', ad); z = zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED); n = 0
    for d in sorted(glob.glob(os.path.join(KUL, pat))):
        for f in sorted(os.listdir(d)):
            if f.endswith('.oncesi'): continue
            z.write(os.path.join(d, f), os.path.basename(d) + '/' + f); n += 1
    z.close(); print(ad, n)
if __name__ == '__main__':
    for d in sorted(glob.glob(os.path.join(KUL, '5[1-4]_*_avlu'))): yap(d, F_avlu4(d), 3)
    for d in sorted(glob.glob(os.path.join(KUL, '4[5-9]_*_birlesik'))): yap(d, F_bir(d), 3)
    zip_('E_avlu-4.zip', '5[1-4]_*_avlu'); 
    z = zipfile.ZipFile(os.path.join(KO, 'teslim', 'e_paketi_v2', 'E_birlesik-2.zip'), 'w', zipfile.ZIP_DEFLATED)
    for d in sorted(glob.glob(os.path.join(KUL, '4[5-9]_*_birlesik'))):
        for f in sorted(os.listdir(d)):
            if not f.endswith('.oncesi'): z.write(os.path.join(d, f), os.path.basename(d) + '/' + f)
    z.close(); print('birlesik-2', len(zipfile.ZipFile(os.path.join(KO, 'teslim', 'e_paketi_v2', 'E_birlesik-2.zip')).namelist()))
