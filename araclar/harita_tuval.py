# N184 / Paket 11c-1: yeniden boyama için GİRDİ TUVALLERİ (görsel çizmez; yalnız düzen/kılavuz/maske üretir). SADECE python + PIL + numpy.
# Kullanım: python -E araclar/harita_tuval.py [harita_anahtari=harita_stage12_donus] [cikti_klasoru=notlar/inceleme/paket11/11c1] [--oneki s12d]
# Üretir (3072x2048, 3:2 = oyundaki tablo boyu; ChatGPT için 1536x1024 JPG kopyaları da):
#   <p>_ref_duzen.jpg      şimdiki sahne + yol hattı (camgöbeği) + numaralı plaka yerleri (eflatun) + kale kutusu (sarı) + 4 ekran oranının görüş bandı
#   <p>_duzen_temiz.png    SADECE düzen: nötr zemin + yol şeridi + plaka elipsleri + kale düzlüğü kutusu (yazı yok)
#   <p>_oyun_alani.jpg     şimdiki sahne, 16:9 ve 19,5:9 görüş bandı dışı karartılmış (oyun alanı ortada)
#   <p>_simdiki.jpg        şimdiki sahne (kıyas)
#   (plaka stil referansı: araclar/harita_stil.py -> s8t_stil_plaka_yol.jpg)
#   <p>_yol_maske.png / <p>_plaka_maske.png  ikili maskeler (bağlama ölçümü için); <p>_duzen.json  koordinatlar (piksel + dünya)
import json, math, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import harita_denetim as HD
import harita_genislet as HG
import tablo_yerlesim as TY

KOK = HD.KOK
W_PX, H_PX = 3072, 2048
F = W_PX / 2304.0            # dünya birimi -> doku pikseli (1,3333)
GY = HD.GY
PLAKA = (230, 106)           # plaka elipsi (dünya birimi; kule_zemin görüntüsü 230x106, merkez y+24)
YOL_GEN = 76                 # boyalı yolun doku pikseli cinsinden genişliği (s12 dönüşte ölçüldü: ~70-80 px)
KALE_KOP = (0.115, 0.915)    # kale görselinde köprü ayağı (kesir; yuvalar.json kale_buyuk[2:4])
SIN = (('4:3', '4x3_1024x768', (255, 120, 0)), ('16:9', '16x9_960x540', (0, 220, 0)), ('19,5:9', '844x390', (255, 160, 0)), ('21:9', '21x9_1000x430', (255, 0, 0)))

def px(x, y): return x * F, (y - GY) * F

def yol_noktalari(d):
    """Catmull yoğunlaştırılmış yol hatları (doku pikseli)"""
    return [[px(*q) for q in (TY.catmull(p) if len(p) > 3 else p)] for p in d['paths']]

def gorus_bandi(d, sinif):
    """setupCamera aynası: açılış görüş dikdörtgeni, DOKU pikseli (x0, y0, x1, y1); harita kenarına kırpılmış"""
    r = HG.sinif_hesap(sinif, d['alan'], d['ex']); z0, W, H = r['z0'], r['W'], r['H']
    y0, y1 = d['alan']; av = H - 110 - 150
    cy = y0 + (H / 2 - 110) / z0 if (y1 - y0) * z0 > av + 1 else (y0 + y1) / 2 + (150 - 110) / 2 / z0
    gx, gy = W / z0 / 2, H / z0 / 2
    cy = min(max(cy, GY + gy), GY + 1536 - gy) if gy < 768 else GY + 768
    x0, x1 = 1152 - gx, 1152 + gx
    return (max(0, x0) * F, (cy - gy - GY) * F if cy - gy > GY else 0, min(2304, x1) * F, (cy + gy - GY) * F if cy + gy < GY + 1536 else H_PX), (x0 * F, (cy - gy - GY) * F, x1 * F, (cy + gy - GY) * F)

def kale_kutusu(d, pay=0):
    """oyundaki kale görselinin kapladığı kutu (ankraj = köprü ayağı; yol soldan geldiği için ayna yok): (x0,y0,x1,y1) doku pikseli"""
    G = d['kale']; ax, ay = d['ankraj'] or d['castle']
    return px(ax - KALE_KOP[0] * G - pay, ay - KALE_KOP[1] * G - pay) + px(ax + (1 - KALE_KOP[0]) * G + pay, ay + (1 - KALE_KOP[1]) * G + pay)

def serit(dr, c, genislik, renk):
    """kalın yol şeridi: yoğun noktalara daire basılır (PIL çizgi birleşimi dişli kalıyordu)"""
    r = genislik / 2.0
    for (x, y) in c: dr.ellipse((x - r, y - r, x + r, y + r), fill=renk)

def yazi(dr, xy, t, boy=40, renk=(255, 255, 255)):
    try: f = ImageFont.truetype('arial.ttf', boy)
    except Exception: f = ImageFont.load_default()
    dr.text(xy, t, fill=renk, font=f, stroke_width=3, stroke_fill=(0, 0, 0))

def plaka_elips(x, y, k=1.0):
    cx, cy = px(x, y + 24); return (cx - PLAKA[0] * F / 2 * k, cy - PLAKA[1] * F / 2 * k, cx + PLAKA[0] * F / 2 * k, cy + PLAKA[1] * F / 2 * k)

def uret(anahtar, klasor, onek, alan=None, ex=None, spots=None, kale_pay=0, sahne_yol=None, isaret=()):
    V = HD.veri(); d = V[anahtar]; os.makedirs(klasor, exist_ok=True)
    if alan: d = dict(d, alan=list(alan))
    if ex is not None: d = dict(d, ex=ex)
    if spots is not None: d = dict(d, spots=[tuple(q) for q in spots])
    sahne = Image.open(sahne_yol or os.path.join(KOK, 'assets', d['img'] + '.webp')).convert('RGB')
    if sahne.size != (W_PX, H_PX): sahne = sahne.resize((W_PX, H_PX), Image.LANCZOS)
    yol = yol_noktalari(d); kk = kale_kutusu(d, kale_pay)
    bandlar = {ad: gorus_bandi(d, sn) for ad, sn, _ in SIN}
    # 1) referans düzen
    im = sahne.copy().convert('RGBA'); ov = Image.new('RGBA', im.size, (0, 0, 0, 0)); dr = ImageDraw.Draw(ov)
    for c in yol: dr.line([tuple(q) for q in c], fill=(0, 255, 255, 190), width=10, joint='curve')
    for i, (x, y) in enumerate(d['spots'], 1):
        e = plaka_elips(x, y); uz = i in isaret; dr.ellipse(e, outline=(255, 140, 0, 255) if uz else (255, 0, 255, 255), width=12 if uz else 8); yazi(dr, ((e[0] + e[2]) / 2 - 20, (e[1] + e[3]) / 2 - 24), str(i), 48, (255, 140, 0) if uz else (255, 255, 255))
    dr.rectangle(kk, outline=(255, 230, 0, 255), width=10); yazi(dr, (kk[0] + 12, kk[1] + 8), 'KALE KUTUSU (oyunda kale cizilir: bu kutu duz yol sonu avlusu)', 34, (255, 230, 0))
    for ad, sn, ren in SIN:
        b = bandlar[ad][1]; dr.rectangle(b, outline=ren + (255,), width=6); yazi(dr, (max(10, b[0]) + 10, max(10, b[1]) + 6 + 44 * [s[0] for s in SIN].index(ad)), ad + ' gorus', 38, ren)
    ax, ay = d['ankraj'] or d['castle']; cx, cy = px(ax, ay); dr.ellipse((cx - 20, cy - 20, cx + 20, cy + 20), outline=(255, 230, 0, 255), width=8)
    ref = Image.alpha_composite(im, ov).convert('RGB'); ref.resize((1536, 1024), Image.LANCZOS).save(os.path.join(klasor, onek + '_ref_duzen_1536.jpg'), quality=90)
    # 2) sadece düzen
    t = Image.new('RGB', (W_PX, H_PX), (58, 62, 66)); dt = ImageDraw.Draw(t)
    for c in yol: serit(dt, c, YOL_GEN, (176, 142, 100))
    dt.rounded_rectangle(kk, radius=60, fill=(120, 100, 78))
    for i, (x, y) in enumerate(d['spots']):
        e = plaka_elips(x, y); dt.ellipse(e, fill=(150, 150, 150), outline=(35, 35, 35), width=14)
    t.save(os.path.join(klasor, onek + '_duzen_temiz.png'))
    # 3) oyun alanı: 16:9 ve 19,5:9 görüşün dışı karartılır
    ia = np.asarray(sahne).astype(np.float32); m = np.full((H_PX, W_PX), 0.35, np.float32)
    for ad in ('16:9', '19,5:9'):
        b = bandlar[ad][0]; m[int(b[1]):int(b[3]), int(b[0]):int(b[2])] = 1.0
    oa = Image.fromarray((ia * m[..., None]).astype(np.uint8)); oa.resize((1536, 1024), Image.LANCZOS).save(os.path.join(klasor, onek + '_oyun_alani_1536.jpg'), quality=90)
    # 4) şimdiki sahne ve ChatGPT için 1536x1024 kopyalar
    sahne.save(os.path.join(klasor, onek + '_simdiki.jpg'), quality=88)
    Image.open(os.path.join(klasor, f'{onek}_duzen_temiz.png')).resize((1536, 1024), Image.LANCZOS).save(os.path.join(klasor, f'{onek}_duzen_temiz_1536.jpg'), quality=90)
    # 5) stil referansı: tam harita üzerinde oyundaki plaka sprite'ı
    # N186: stil referansı artık harita_stil.py (s8 tam oyun içi kesiti); düz-disk bileşimi (stil_plaka) kullanılmaz
    # 6) maskeler + json
    ym = Image.new('L', (W_PX, H_PX), 0); dm = ImageDraw.Draw(ym)
    for c in yol: serit(dm, c, YOL_GEN, 255)
    ym.save(os.path.join(klasor, onek + '_yol_maske.png'))
    pm = Image.new('L', (W_PX, H_PX), 0); dp = ImageDraw.Draw(pm)
    for (x, y) in d['spots']: dp.ellipse(plaka_elips(x, y), fill=255)
    pm.save(os.path.join(klasor, onek + '_plaka_maske.png'))
    json.dump(dict(anahtar=anahtar, boyut=[W_PX, H_PX], dunya_px='px = (x*4/3, (y+240)*4/3)', yol=[[[round(a, 1), round(b, 1)] for a, b in c[::6]] for c in yol],
                   yol_dunya=[[list(map(int, q)) for q in p] for p in d['paths']], plaka_dunya=[[int(x), int(y + 24)] for x, y in d['spots']], plaka_px=[[round(v, 1) for v in px(x, y + 24)] for x, y in d['spots']],
                   plaka_boyut_px=[round(PLAKA[0] * F), round(PLAKA[1] * F)], kale_kutusu_px=[round(v) for v in kk], ankraj_dunya=list(d['ankraj'] or d['castle']),
                   yol_genislik_px=YOL_GEN, bandlar={a: [round(v) for v in b[1]] for a, b in bandlar.items()}),
              open(os.path.join(klasor, onek + '_duzen.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return bandlar

def stil_plaka(V, klasor, onek, harita='harita_stage7_tam'):
    d = V[harita]; im = Image.open(os.path.join(KOK, 'assets', d['img'] + '.webp')).convert('RGBA').resize((W_PX, H_PX), Image.LANCZOS)
    pl = Image.open(os.path.join(KOK, 'assets', 'kule_zemin.webp')).convert('RGBA')
    for (x, y) in d['spots']:
        e = plaka_elips(x, y); w, h = int(e[2] - e[0]), int(e[3] - e[1]); im.alpha_composite(pl.resize((w, h), Image.LANCZOS), (int(e[0]), int(e[1])))
    # kırpık: yuvaların yoğun olduğu bölge, 1536x1024
    im.convert('RGB').resize((1536, 1024), Image.LANCZOS).save(os.path.join(klasor, onek + '_stil_plaka.jpg'), quality=90)
    pl.save(os.path.join(klasor, onek + '_stil_plaka_sprite.png'))

if __name__ == '__main__':
    a = [x for i, x in enumerate(sys.argv[1:]) if not x.startswith('--') and sys.argv[i] not in ('--oneki', '--alan')]
    anahtar = a[0] if a else 'harita_stage12_donus'; klasor = a[1] if len(a) > 1 else os.path.join(KOK, 'notlar', 'inceleme', 'paket11', '11c1')
    onek = sys.argv[sys.argv.index('--oneki') + 1] if '--oneki' in sys.argv else 's12d'
    al = [int(x) for x in sys.argv[sys.argv.index('--alan') + 1].split(',')] if '--alan' in sys.argv else None
    b = uret(anahtar, klasor, onek, al); print({k: [round(v) for v in x[1]] for k, x in b.items()})
