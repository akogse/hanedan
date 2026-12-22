import json, zipfile, io, os, sys, cv2, numpy as np
from PIL import Image
OUT = '../ko6/teslim'
BAS = (1536, 1024); S = 1.0
AVLU = {'01': (1260, 520, 150, 80), '02': (1300, 360, 190, 110), '03': (1380, 545, 220, 125), '10': (1290, 445, 160, 100), '13': (1275, 385, 125, 95)}
H = {
 '01': dict(ad='s1d', baslik='Harita 1 dönüş (Gözcü Tepesi, gece)', ne='Yalnızca boyalı alevler (yıkık sur, yanık çit, meşaleler), bunlardan yükselen duman ve yerdeki alçak sis hareket eder; ağaç, kaya, yapı, yol, plaka ve kale avlusu kımıldamaz.',
   en='the flames on the burnt ruin and on the scorched palisade flicker as painted flames, embers glow, and thin smoke rises from them; the flames of the torch line along the forest edge flicker; low ground mist and the painted moonlit haze drift slowly',
   mood='a dark moonlit night, scorched and tense, the second more organised raid', kare=['Ay ışığı yumuşakça parlıyor, bulutlar yavaş kayıyor.', 'Köz ve duman hafif; meşaleler titriyor.'] ),
 '02': dict(ad='s2d', baslik='Harita 2 dönüş (Sel Basmış Değirmen, fırtına)', ne='Yalnızca yağmur çizgileri akar (yağmur hareketlenir); başka hiçbir şey kımıldamaz: yol, 12 plaka, kale avlusu, su, değirmen, bitki ve ışıklar sabit.',
   en='ONLY the falling rain moves: the thin slanted rain streaks painted across the whole picture fall steadily and continuously, as a loop. Nothing else moves at all: no lightning, no flicker of the torches, no water ripples, no wheel turning, no swaying reeds, no smoke, no mist, no cloud movement',
   mood='a heavy, relentless storm', kare=['Yalnız yağmur çizgileri düşüyor; başka hareket YOK.', 'Su, değirmen çarkı, ışıklar, bitkiler hareketsiz.']),
 '03': dict(ad='s3d', baslik='Harita 3 dönüş (Buz Şelalesi Geçidi, kar fırtınası)', ne='Hafif kar yağışı, yıkık mancınıktan yükselen ince duman, yuvalarının çevresinde süzülen 2-3 kuzgun ve boyalı kar sisi hareket eder; kaya, dağ, buz, yapı, yol, plaka ve kale avlusu kımıldamaz.',
   en='light snow falls gently; a thin wisp of smoke rises from the wrecked siege engine; two or three ravens glide slowly in the air around their nests; the painted snow mist drifts slowly',
   mood='a freezing, windy snowstorm, calm and cold', kare=['Hafif kar yağıyor, şelalede soğuk parıltı var.', 'Sancaklar yavaş dalgalanıyor.']),
 '10': dict(ad='s10d', baslik='Harita 10 dönüş (Devlerin Vadisi, kar)', ne='Hafif kar, iki kamp ateşinin boyalı alevleri ve dumanı ile boyalı kar sisi hareket eder; heykel, kaya, çadır, sancak, yol, plaka ve kale avlusu kımıldamaz.',
   en='light snow falls gently; the flames of the two camp fires flicker as painted flames and thin smoke rises from them; the painted snow mist drifts slowly',
   mood='a cold, quiet winter dusk, tense before the second attack', kare=['Kar hafif yağıyor, huzme yumuşakça parlıyor.', 'Kamp ateşleri titriyor, sancaklar dalgalanıyor.']),
 '13': dict(ad='s13d', baslik='Harita 13 dönüş (Demirci Köyü, buzlu gece)', ne='Demirhane ocağının boyalı alevleri ve kıvılcımlar, bacalardan duman, kazan buharı, küçük şelalenin suyu ve boyalı don sisi hareket eder; ev, çatı, pencere, ağaç, kaya, sancak, yol, plaka ve kale avlusu kımıldamaz.',
   en='the flames of the forge fire flicker as painted flames and sparks rise; smoke drifts up from the chimneys and steam rises from the tub; the water of the small waterfall flows; the painted frost mist drifts slowly',
   mood='a frozen night around a busy smithy village', kare=['Ocak ve kıvılcımlar canlı, bacalardan duman çıkıyor.', 'Pencere ışıkları hafif titriyor; şelale parlıyor.']),
}
def maske(n, r, boyut):
    W, Hh = boyut; m = np.full((Hh, W), 255, np.uint8)       # 255 = hareket edebilir, 0 = durağan
    s = W / 1536.0
    for k, v in r['kollar_px'].items():
        p = (np.array(v) * s).astype(np.int32); cv2.polylines(m, [p], False, 0, int(round(78 * s)))   # yol ~ 52 px + pay
    for x, y, w, h, _ in r['plakalar_px']:
        cv2.ellipse(m, (int(x * s), int(y * s)), (int(78 * s), int(42 * s)), 0, 0, 360, 0, -1)
    ax, ay, rx, ry = AVLU[n]; cv2.ellipse(m, (int(ax * s), int(ay * s)), (int(rx * s), int(ry * s)), 0, 0, 360, 0, -1)   # kale avlusu (kale yerleşimi)
    cv2.line(m, tuple(int(v) for v in np.array(r['ankraj_px'])), (int(ax), int(ay)), 0, int(70 * s))
    m[:int(102 * s)] = 0; m[int(921 * s):] = 0; m[:, :int(154 * s)] = 0; m[:, int(1382 * s):] = 0   # oyun alanı dışı (yan şeritler + üst/alt) durağan
    hareket = (m > 0).astype(np.uint8)
    hareket = cv2.erode(hareket, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    yumusak = cv2.GaussianBlur(hareket.astype(np.float32) * 255, (0, 0), 22)
    yumusak[(m == 0) & (cv2.erode((m == 0).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)] = 0   # durağan çekirdek tam siyah
    return np.clip(yumusak, 0, 255).astype(np.uint8)
for n in sys.argv[1:]:
    h = H[n]; r = json.load(open('recete_%s.json' % n)); src = Image.open('harita%s_donus.png' % n).convert('RGB').resize(BAS, Image.LANCZOS)
    m = maske(n, r, BAS); b1 = io.BytesIO(); src.save(b1, 'PNG'); b2 = io.BytesIO(); Image.fromarray(m, 'L').save(b2, 'PNG')
    mp4 = 'harita%s_donus.mp4' % n
    en = ('Animate this exact wide painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan, no parallax. Do NOT add any new object, creature, person or text; do not change the layout or the framing. The dirt road, all twelve round stone tower plates and the courtyard of the castle stay perfectly still: nothing slides, drifts, pulses or flickers on them. The extreme left and right edges and the top and bottom borders of the picture stay completely still as well. '
          + ('Only this motion: ' if n == '02' else 'Only these gentle motions: ') + h['en'] + '. Warp/distortion is applied ONLY inside areas that already contain painted fog/smoke/water; never to bare rock, trees, ground, walls or structures (they stay perfectly still). Everything else stays still: trees, rocks, buildings, the road and the plates do not bend or move. Fire and flames flicker as painted flames only (no round orange blobs, no dark halo around torches or fires). Moving areas have soft irregular edges (no hard ellipse or rectangle regions, no blocky or banded artifacts). The first and last frame must match so the loop is seamless. Mood: ' + h['mood'] + '.')
    oku = ('VIDEO: %s\n\nNe hareket eder: %s\n\nADIMLAR\n1. ChatGPT\'de YENİ bir sohbet aç (video üretimi).\n2. 1_baslangic_karesi.png dosyasını yükle (başlangıç karesi bu). 2_maske.png dosyasını da yükle (siyah = durağan, beyaz = hareket edebilir); maske kabul edilmezse yalnız kareyle devam et.\n3. Aşağıdaki istemi olduğu gibi yapıştır ve gönder.\n4. Videoyu şu adla kaydet: %s\n\nKURALLAR\nBoyalı sis/duman/su olmayan alana bükme (warp/distortion) uygulanmaz: çıplak kaya, ağaç, zemin, duvar ve yapılar tamamen sabit kalır. Hareket yalnız sis, duman, su, alev, kar/yağmur ve kuş (nesne hareketi) olarak listelenir. meşale ve ateş çevresinde koyu hale YOK; alev BOYALI alev şeklinde titrer (yuvarlak turuncu leke YOK); hareket bölgesi yumuşak ve düzensiz (kenarı en az 60 px yumuşak; sert elips veya dikdörtgen YOK); blok veya bantlanma YOK; ağaç, kaya, yapı, yol ve plakalar SABİT (bükülme yok); su çarkı ya rijit döner ya sabit kalır; kamera sabit.\nTeknik: 8 sn, 30 fps, 1536x1024, dikişsiz döngü (ilk kare = son kare), durağan bölge başlangıç karesiyle birebir.\n\nKONTROL (video gelince bak)\n[ ] Kamera sabit mi: yakınlaşma, kayma, sallanma yok.\n[ ] Yol, plakalar (12 adet) ve kale avlusu yerinde duruyor, üstlerinde kayma yok.\n[ ] Yeni nesne, kişi, yazı yok; sol ve sağ kenarlar hareketsiz.\n[ ] Süre 8 sn, 30 fps, 1536x1024; ilk ve son kare aynı, döngü sıçramıyor.\n[ ] Meşale/ateş çevresinde koyu halka, yuvarlak leke, sert elips/dikdörtgen sis bölgesi, bükülen ağaç YOK.\n\nİSTEM (EN)\n%s\n') % (h['baslik'], h['ne'], mp4, en)
    zp = '%s/video_%s.zip' % (OUT, h['ad']); os.makedirs(OUT, exist_ok=True)
    with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('1_baslangic_karesi.png', b1.getvalue()); z.writestr('2_maske.png', b2.getvalue()); z.writestr('OKU_video_%s.txt' % h['ad'], '\ufeff' + oku)
    cv2.imwrite('maske_%s.png' % n, m); print(zp, os.path.getsize(zp), 'tam siyah %.2f' % (m == 0).mean())
