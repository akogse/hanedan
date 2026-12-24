# N337: gelen resim (baslangic karesi) + maske (yol/plaka/kale halkasi durağan) + OKU (TR adimlar, EN istem). python -X utf8 -E araclar/n337_video.py <h> <stage_key> <resim.png> <ad TR> <hareket TR> <hareket EN> <ruh EN> <dosya adi>
import sys, os, json, numpy as np, cv2, shutil
from PIL import Image
SP = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')); KO = os.path.join(SP, 'ko10')
h, key, img, ad, htr, hen, mood, mp4 = sys.argv[1:9]
sys.path.insert(0, SP + '/t270/araclar'); cw = os.getcwd(); os.chdir(SP + '/t270')
import e_paketi_uret as E, duzeltme2_genel as D, n325_tablo as N
tb = E.tablo()['harita_' + key]; k, Gx, Gy, Gw, s = D.geom(tb, 1536); os.chdir(cw)
Gx, Gy, s = -319.5, -453.0, 1 / 1.916  # N337 (kol D SIFT, 4 gelen resim): icerik olcegi 0,7832, kayma (165,9;111,0); 1 px = 1,916 birim; tuval 3924x2616 ex 213 ey 142 (D.geom 3:2 modeli bu resimlere UYMAZ)
P = lambda x, y: ((x - Gx) * s, (y - Gy) * s)
Y = json.load(open(os.path.join(KO, 'notlar/inceleme/n318/yol_duzeni_%s.json' % h))); V = json.load(open(os.path.join(KO, 'notlar/inceleme/n337/yol_%s.json' % h)))
m = np.full((1024, 1536), 255, np.uint8)
for c in V['kolar']:
    pts = np.array(c['px'], np.int32).reshape(-1, 1, 2); cv2.polylines(m, [pts], False, 0, 60)
for x, yy in Y['spots']:
    cx, cy = P(x, yy + 22); cv2.ellipse(m, (int(cx), int(cy)), (60, 34), 0, 0, 360, 0, -1)
hp = np.array([P(a, b) for a, b in N.halka(Y['castle'], 946)], np.int32); cv2.fillPoly(m, [hp], 0); fx, fy = V['F_px']; cv2.circle(m, (int(fx), int(fy)), 40, 0, -1)
m[:10] = 0; m[-10:] = 0; m[:, :10] = 0; m[:, -10:] = 0
d = os.path.join(KO, 'teslim/tek/video_%s_onhazirlik' % h); os.makedirs(d, exist_ok=True)
shutil.copy(img, os.path.join(d, '1_baslangic_karesi.png')); Image.fromarray(m).save(os.path.join(d, '2_maske.png'))
n = len(Y['spots'])
EN = ("Animate this exact wide painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan, no parallax. Do NOT add any new object, creature, person or text; do not change the layout or the framing. The dirt road, all tower spots and the ground of the castle area stay perfectly still: nothing slides, drifts, pulses or flickers on them. The extreme left and right edges and the top and bottom borders of the picture stay completely still as well. "
      "Only these gentle motions: %s. Warp/distortion is applied ONLY inside areas that already contain painted fog/smoke/water/rain/clouds; never to bare rock, trees, ground, walls or structures (they stay perfectly still). Everything else stays still: trees, rocks, standing stones, buildings, the road and the ground do not bend or move. Fire and flames flicker as painted flames only (no round orange blobs, no dark halo around torches or fires). Moving areas have soft irregular edges of at least 60 px (no hard ellipse or rectangle regions, no blocky or banded artifacts). The first and last frame must match so the loop is seamless. Mood: %s.") % (hen, mood)
tx = f"""VIDEO: {ad}

Ne hareket eder: {htr}; yol, kale alanı, ağaç, kaya, yapı ve kenarlar kımıldamaz.

ADIMLAR
1. ChatGPT'de YENİ bir sohbet aç (video üretimi).
2. 1_baslangic_karesi.png dosyasını yükle (başlangıç karesi bu). 2_maske.png dosyasını da yükle (siyah = durağan, beyaz = hareket edebilir); maske kabul edilmezse yalnız kareyle devam et.
3. Aşağıdaki istemi olduğu gibi yapıştır ve gönder.
4. Videoyu şu adla kaydet: {mp4}

KURALLAR
Boyalı sis/duman/su/yağmur/bulut olmayan alana bükme (warp/distortion) uygulanmaz: çıplak kaya, ağaç, zemin ve yapılar tamamen sabit kalır. Hareket yalnız sis, duman, su, alev, yağmur, bulut olarak listelenir. Meşale ve ateş çevresinde koyu hale YOK; alev BOYALI alev şeklinde titrer (yuvarlak turuncu leke YOK); hareket bölgesi yumuşak ve düzensiz (kenarı en az 60 px yumuşak; sert elips veya dikdörtgen YOK); blok veya bantlanma YOK; kamera sabit.
Teknik: 8 sn, 30 fps, 1536x1024, dikişsiz döngü (ilk kare = son kare), durağan bölge başlangıç karesiyle birebir.
Maske notu: durağan bölge = boyalı yol (yeni resimden ölçülen orta çizgi, 60 px şerit) + kale halkası + MEVCUT yuva yerleri ({n} plaka elipsi); kol D yuva/kaide yerleşimini değiştirirse maske `araclar/n337_video.py` ile yeniden üretilir.

KONTROL (video gelince bak)
[ ] Kamera sabit mi: yakınlaşma, kayma, sallanma yok.
[ ] Yol, kale alanı ve kenarlar yerinde duruyor, üstlerinde kayma yok.
[ ] Yeni nesne, kişi, yazı yok.
[ ] Süre 8 sn, 30 fps, 1536x1024; ilk ve son kare aynı, döngü sıçramıyor.
[ ] Ateş çevresinde koyu halka, yuvarlak leke, sert elips/dikdörtgen sis bölgesi, bükülen ağaç YOK.

İSTEM (EN)
{EN}
"""
open(os.path.join(d, 'OKU_video_%s.txt' % h), 'w', encoding='utf-8-sig').write(tx); print(d)
