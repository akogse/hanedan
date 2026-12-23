# N236: boyali tam harita icin video ZIP (1_baslangic_karesi.png + 2_maske.png + OKU) uretir; maske RESIMDEN cikan plaka merkezleri ve yol cizgisiyle (recete_tam.json).
# Kullanim: python -X utf8 -E araclar/video_zip_yap.py <s14|s16|...> [--yalniz-maske]   (--yalniz-maske: var olan teslim/video_<ad>.zip icindeki 2_maske.png yenilenir, baska dosya degismez)
import json, zipfile, io, os, sys, cv2, numpy as np
from PIL import Image
KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); BAS = (1536, 1024)
# kale avlusu (resimde boyali avlu/sur) poligonu, 1536x1024 piksel
AVLU = {
 's14': [(1035, 655), (1085, 545), (1150, 485), (1300, 455), (1470, 405), (1525, 440), (1530, 625), (1400, 705), (1250, 765), (1150, 745), (1095, 705)],
 's3': [(1075, 760), (1085, 640), (1140, 540), (1175, 500), (1330, 420), (1536, 330), (1536, 800), (1400, 790), (1250, 800), (1180, 790)],
 's4': [(1140, 490), (1195, 420), (1210, 360), (1300, 340), (1330, 300), (1536, 260), (1536, 600), (1400, 625), (1250, 610), (1245, 560), (1160, 520)],
 's10': [(1115, 525), (1160, 440), (1160, 380), (1200, 330), (1290, 310), (1380, 330), (1415, 400), (1410, 500), (1340, 540), (1260, 570), (1200, 585), (1130, 560)],
 's13': [(1130, 460), (1160, 390), (1175, 330), (1200, 285), (1290, 265), (1360, 300), (1385, 370), (1370, 420), (1300, 450), (1250, 490), (1180, 495)],
 's5': [(560, 700), (640, 650), (690, 590), (800, 560), (900, 570), (1010, 580), (1015, 640), (950, 690), (850, 715), (760, 722), (640, 765), (570, 748)],
 's6': [(1260, 520), (1300, 420), (1330, 380), (1450, 340), (1536, 330), (1536, 560), (1420, 590), (1330, 600), (1270, 590)],
 's7': [(130, 410), (150, 330), (120, 260), (160, 190), (250, 160), (380, 170), (500, 200), (570, 240), (570, 330), (450, 350), (350, 420), (250, 450), (170, 440)],
 's15': [(1190, 640), (1230, 540), (1290, 480), (1330, 420), (1430, 380), (1536, 360), (1536, 640), (1420, 650), (1300, 650)],
 's9': [(0, 295), (236, 284), (390, 266), (455, 313), (455, 402), (354, 496), (343, 555), (284, 591), (213, 656), (118, 644), (0, 579)],
 's11': [(1134, 414), (1300, 402), (1536, 390), (1536, 591), (1359, 626), (1205, 650), (1134, 614)],
 's6d': [(1288, 390), (1536, 378), (1536, 591), (1394, 579), (1312, 555), (1276, 473)],
 's7d': [(130, 201), (473, 177), (532, 236), (520, 331), (390, 390), (295, 414), (177, 425), (130, 354)],
 's15d': [(1276, 390), (1536, 354), (1536, 520), (1347, 496), (1288, 461)],
 's4d': [(1140, 500), (1200, 400), (1230, 330), (1330, 300), (1400, 290), (1536, 300), (1536, 610), (1400, 600), (1300, 590), (1250, 570), (1150, 520)],
 's16': [(1100, 430), (1250, 385), (1450, 392), (1525, 470), (1505, 600), (1350, 648), (1220, 625), (1100, 545)],
}
H = {
 's15': dict(baslik='Harita 15 (Kuzey Kalesi’ni Geri Al, gün batımı)', mp4='harita15_tam.mp4', n=('twelve', 12),
   ne='Yanan mancınık yığınından boyalı alev ve duman yükselir, uzak ormandaki yangınlardan duman kayar, gün batımı sisi yavaşça akar, çeşmenin suyu çok hafif dalgalanır, kale sancağının kumaşı dalgalanır (direk sabit); sur, çit labirenti, ağaç, kaya, yol, plaka ve kale avlusu kımıldamaz.',
   en='the painted flames of the burning siege engine wreck flicker and thin smoke rises from it; the smoke columns from the distant forest fires drift slowly; the painted sunset haze drifts slowly low over the valley; the water of the small fountain ripples very softly; the cloth of the blue-and-gold banner on the ruined wall ripples gently (cloth only, the pole stays rigid)',
   mood='a warm sunset over a ruined northern fortress, the counter-attack begins'),
 's4d': dict(baslik='Harita 4 dönüş (Yıkık Su Kemeri, mehtaplı gece)', mp4='harita04_donus.mp4', n=('twelve', 12),
   ne='Nehir suyu ve köpükleri akar, maden bacalarından duman çıkar, maden kandilleri titrer, uzak bulutta hafif şimşek parıltısı ve ay ışığı sisi yavaşça kayar; kızıl pençe ve mavi-altın sancakların kumaşı hafifçe dalgalanır (direk sabit); köprü, su kemeri, ağaç, kaya, yol, plaka ve kale avlusu kımıldamaz.',
   en='the river water flows downstream with softly moving white foam; smoke rises and bends from the chimneys of the three mines; the lanterns in the mine entrances flicker warmly; the painted moonlit haze drifts slowly above the valley; the cloth of the red clawed banners and of the blue-and-gold banners on the courtyard wall ripples gently (cloth only, poles stay rigid)',
   mood='a dark moonlit night by the river, the second, more organised raid'),
 's5': dict(baslik='Harita 5 (Fırtına Tepesi, fırtına)', mp4='harita05_tam.mp4', n=('nine', 9),
   ne='Fırtına bulutları ve boyalı sis akar, işaret kulesinin boyalı alevi ve ışık huzmesi titrer, kuzgun girdabı dönerken kuşlar uçar; sancağın kumaşı dalgalanır (direk sabit); kule, kaya, yuva, ağaç, yol, plaka ve kale avlusu kımıldamaz.',
   en='the dark storm clouds and the painted mist drift slowly across the sky and the hills; the flame in the beacon tower brazier flickers as a painted flame and its golden light shaft shimmers softly; the flock of ravens circles slowly in the swirl above the tower; the cloth of the blue-and-gold banner ripples gently (cloth only, the pole stays rigid)',
   mood='a wild storm over a windswept moor at dusk'),
 's6': dict(baslik='Harita 6 (Sisli Bataklık, sis)', mp4='harita06_tam.mp4', n=('ten', 10),
   ne='Bataklık sisi yavaşça kayar, bataklık suyu çok hafif dalgalanır, şifa kampının boyalı ateşleri titrer ve kazandan yeşil buhar yükselir, kandiller hafifçe parlar; ahşap geçit, kulübe, tekne, sazlık, yol, plaka ve kale avlusu kımıldamaz.',
   en='the painted swamp fog drifts slowly; the dark swamp water ripples very softly; the flames of the healer camp fires flicker as painted flames and green steam rises from the cauldron; the lantern lights glow gently. The wooden walkway, the boats, the huts, the reeds and the trees stay perfectly still',
   mood='a calm, misty swamp at dusk'),
 's7': dict(baslik='Harita 7 (Yanık Orman, yağma kampı)', mp4='harita07_tam.mp4', n=('eleven', 11),
   ne='Yeşil balçık çukurlarından buhar ve kabarcık yükselir, kamp ateşi ve çadır önündeki ateş titreyip duman salar, yanık ormanın uzak közleri parlar ve dumanı kayar, mavi rün taşlarının parıltısı nefes alır; çadır, sandık, araba, ağaç, kaya, yol, plaka ve kale avlusu kımıldamaz.',
   en='thin steam and a few slow bubbles rise from the three green slime pits; the camp fire flickers as a painted flame with thin smoke rising; the smoke from the wrecked camp at the bottom drifts; the distant embers of the burnt forest glow and their smoke drifts slowly; the blue glow of the rune stones pulses softly',
   mood='a smouldering battlefield camp at sunset'),
 's9': dict(baslik='Harita 9 (Mezarlık Ovası, kül yağışı)', mp4='harita09_tam.mp4', n=('eleven', 11),
   ne='Ortadaki yarıktan boyalı kül sütunu yükselir ve eğilir, yarığın altın ışığı nefes alır, boyalı kül ve kar tanesi yağışı yavaşça süzülür, uzak sis kayar; ortadaki yırtık sancağın kumaşı dalgalanır (direk sabit; kenardaki sancaklar sabit kalır); mezar taşı, lahit, kaya, ağaç, yıkık şapel, yol, plaka ve kale avlusu kımıldamaz.',
   en='a thin column of painted ash and smoke rises from the glowing crack in the middle of the graveyard and bends slowly in the wind; the golden light inside the crack pulses softly; fine painted ash flakes fall slowly and diagonally over the graveyard and the distant mist drifts; the cloth of the large torn grey banner on the tall pole in the middle ripples gently (cloth only, the pole stays rigid; the banners along the picture borders stay still)',
   mood='a bleak, ash-covered graveyard under a grey sky before the siege'),
 's11': dict(baslik='Harita 11 (Ay Işıklı Mezarlık, sis)', mp4='harita11_tam.mp4', n=('eleven', 11),
   ne='Mezarlık sisi zeminde yavaşça kayar, mezar odasının kapısındaki turkuaz ışık ve fenerler titrer, uzak ormanın sisi hafifçe akar; kapı, çit, mezar taşı, ağaç, kaya, kürek, yol, plaka ve kale avlusu kımıldamaz.',
   en='the painted ground fog drifts slowly between the graves; the turquoise glow at the mausoleum door pulses softly and the turquoise lanterns flicker gently; the mist in the far forest drifts (fog and light only; the moon and sky stay still; gates, fences, trees, rocks, graves and banners stay rigid)',
   mood='a cold moonlit graveyard under drifting fog'),
 's6d': dict(baslik='Harita 6 dönüş (Donmuş Bataklık, buzlu sis)', mp4='harita06_donus.mp4', n=('ten', 10),
   ne='Buzlu bataklık sisi yavaşça kayar, şifa kazanından yeşil buhar yükselir, mavi fenerler ve kule penceresi hafifçe titrer, hafif kar tanesi süzülür; iskele, tekne, kulübe, sazlık, buzlu su, yol, plaka ve kale avlusu kımıldamaz.',
   en='the painted frozen-swamp mist drifts slowly; green steam rises from the healer cauldron; the blue lanterns and the lit tower window flicker softly; a few light snowflakes drift down (mist, steam, light and snow only; boardwalk, boat, hut, reeds, ice and banners stay rigid)',
   mood='a frozen, misty swamp at night on the return march'),
 's7d': dict(baslik='Harita 7 dönüş (Yanık Orman, yağma kampı, ay ışığı)', mp4='harita07_donus.mp4', n=('ten', 10),
   ne='Yeşil balçık çukurlarından buhar yükselir, kamp ateşi titreyip duman salar, yanık ormanın uzak közleri parlar ve dumanı kayar, mavi rün taşlarının parıltısı nefes alır, fenerler hafifçe titrer; çadır, sandık, araba, ağaç, kaya, yol, plaka ve kale avlusu kımıldamaz.',
   en='thin steam rises from the three green slime pits; the camp fire flickers as a painted flame with thin smoke rising; the distant embers of the burnt forest glow and their smoke drifts slowly; the blue glow of the rune stones pulses softly; the two small lanterns by the top road flicker gently (steam, fire, smoke and light only; tent, crates, carts, trees and rocks stay rigid)',
   mood='a smouldering battlefield camp under the moon on the return march'),
 's15d': dict(baslik='Harita 15 dönüş (Kuzey Kalesi, mehtaplı bahçe)', mp4='harita15_donus.mp4', n=('nine', 9),
   ne='Çeşmenin suyu çok hafif dalgalanır, demirci ocağının alevi titreyip duman salar, turkuaz meşalelerin alevi titrer, uzaktaki yangınların dumanı kayar, mavi-altın sancağın kumaşı dalgalanır (direk sabit), birkaç gül yaprağı süzülür; sur, çit labirenti, ağaç, kaya, yol, plaka ve kale avlusu kımıldamaz.',
   en='the water of the fountain ripples very softly; the flame of the forge fire flickers as a painted flame with thin smoke rising; the turquoise torch flames flicker; the smoke of the distant fires drifts slowly; the cloth of the blue-and-gold banner on the ruined tower ripples gently (cloth only, the pole stays rigid); a few rose petals drift down',
   mood='a moonlit ruined northern fortress garden before the counter-attack'),
 's14': dict(baslik='Harita 14 (Element Mabedi, karlı fırtına)', mp4='harita14_tam.mp4',
   ne='Mabet sunağının boyalı alevi, kıvılcımlar ve dumanı, buz havuzunun suyu, kıyıdaki dalgalar ve buz kırıntıları, süzülen kar ve boyalı kar sisi hareket eder; taş, rün, sancak, gemi, ağaç, kaya, yapı, yol, plaka ve kale avlusu kımıldamaz.',
   en='the flame of the altar fire flickers as a painted flame with a few rising sparks and thin smoke; the water of the small ice basin ripples softly; the waves at the icy shore rock gently and the painted floating ice chips drift slowly; light snow falls and the painted snow mist drifts slowly across the cliffs',
   mood='a freezing, windy dusk at an ancient elemental shrine'),
 's16': dict(baslik='Harita 16 (Kemik Taht, mor sis)', mp4='harita16_tam.mp4',
   ne='Tahtın iki yanındaki mor alevli kaselerin boyalı alevi, yerdeki mor sis ve boyalı duman hareket eder; kemik sancakların kumaşı hafifçe dalgalanır (yalnız kumaş, direk sabit); kemik, taş, yapı, yol, plaka ve kale avlusu kımıldamaz.',
   en='the purple flames in the two braziers beside the bone throne flicker as painted flames with a few rising embers; the painted purple ground fog and thin smoke drift slowly; the cloth of the blue-and-gold banners on the bone arches and poles ripples gently (cloth only, the poles and bones stay rigid)',
   mood='an eerie, silent purple twilight before the final battle'),
}
def maske(r, ad, boyut=BAS):
    W, Hh = boyut; m = np.full((Hh, W), 255, np.uint8); s = W / 1536.0     # 255 = hareket edebilir, 0 = duragan
    for k, v in r['kollar_px'].items():
        p = (np.array(v) * s).astype(np.int32); cv2.polylines(m, [p], False, 0, int(round(78 * s)))
    for x, y, w, h, _ in r['plakalar_px']:
        cv2.ellipse(m, (int(x * s), int(y * s)), (int(round(w * 0.65 * s)), int(round(h * 0.75 * s))), 0, 0, 360, 0, -1)   # plaka + golge/pay (plaka elipsi w x h)
    cv2.fillPoly(m, [(np.array(AVLU[ad]) * s).astype(np.int32)], 0)
    cv2.line(m, tuple(int(v * s) for v in r['ankraj_px']), tuple(int(v * s) for v in r['kollar_px']['ust'][-1]), 0, int(70 * s))
    m[:int(102 * s)] = 0; m[int(921 * s):] = 0; m[:, :int(154 * s)] = 0; m[:, int(1382 * s):] = 0       # oyun alani disi (yan seritler + ust/alt) duragan
    hareket = (m > 0).astype(np.uint8); hareket = cv2.erode(hareket, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (61, 61)))
    yumusak = cv2.GaussianBlur(hareket.astype(np.float32) * 255, (0, 0), 22)
    yumusak[(m == 0) & (cv2.erode((m == 0).astype(np.uint8), np.ones((9, 9), np.uint8)) > 0)] = 0
    return np.clip(yumusak, 0, 255).astype(np.uint8)
def oku_yaz(ad, h):
    en = ('Animate this exact wide painting as a seamless 8-second loop. FIXED CAMERA, no zoom, no pan, no parallax. Do NOT add any new object, creature, person or text; do not change the layout or the framing. The dirt road, all ' + (h.get('n', ('twelve', 12))[0]) + ' round stone tower plates and the courtyard of the castle stay perfectly still: nothing slides, drifts, pulses or flickers on them. The extreme left and right edges and the top and bottom borders of the picture stay completely still as well. Only these gentle motions: ' + h['en'] + '. Warp/distortion is applied ONLY inside areas that already contain painted fog/smoke/water; never to bare rock, trees, ground, walls or structures (they stay perfectly still). Everything else stays still: trees, rocks, buildings, the road and the plates do not bend or move. Fire and flames flicker as painted flames only (no round orange blobs, no dark halo around torches or fires). Moving areas have soft irregular edges (no hard ellipse or rectangle regions, no blocky or banded artifacts). The first and last frame must match so the loop is seamless. Mood: ' + h['mood'] + '.')
    return ('VIDEO: %s\n\nNe hareket eder: %s\n\nADIMLAR\n1. ChatGPT\'de YENİ bir sohbet aç (video üretimi).\n2. 1_baslangic_karesi.png dosyasını yükle (başlangıç karesi bu). 2_maske.png dosyasını da yükle (siyah = durağan, beyaz = hareket edebilir); maske kabul edilmezse yalnız kareyle devam et.\n3. Aşağıdaki istemi olduğu gibi yapıştır ve gönder.\n4. Videoyu şu adla kaydet: %s\n\nKURALLAR\nBoyalı sis/duman/su olmayan alana bükme (warp/distortion) uygulanmaz: çıplak kaya, ağaç, zemin, duvar ve yapılar tamamen sabit kalır. Hareket yalnız sis, duman, su, alev, kar ve boyalı kumaş (sancak) olarak listelenir. Meşale ve ateş çevresinde koyu hale YOK; alev BOYALI alev şeklinde titrer (yuvarlak turuncu leke YOK); hareket bölgesi yumuşak ve düzensiz (kenarı en az 60 px yumuşak; sert elips veya dikdörtgen YOK); blok veya bantlanma YOK; ağaç, kaya, yapı, yol ve plakalar SABİT (bükülme yok); kamera sabit.\nTeknik: 8 sn, 30 fps, 1536x1024 (geniş değil), dikişsiz döngü (ilk kare = son kare), durağan bölge başlangıç karesiyle birebir.\n\nKONTROL (video gelince bak)\n[ ] Kamera sabit mi: yakınlaşma, kayma, sallanma yok.\n[ ] Yol, plakalar (%d adet) ve kale avlusu yerinde duruyor, üstlerinde kayma yok.\n[ ] Yeni nesne, kişi, yazı yok; kenarlar hareketsiz.\n[ ] Süre 8 sn, 30 fps, 1536x1024; ilk ve son kare aynı, döngü sıçramıyor; alevde koyu halka, yuvarlak leke, sert elips/dikdörtgen sis bölgesi, bükülen ağaç/kaya YOK.\n\nİSTEM (EN)\n%s\n') % (h['baslik'], h['ne'], h['mp4'], h.get('n', ('', 12))[1], en)
DIZIN = {'s15': 's15_tam', 's4d': 's4_donus', 's6d': 's6d_donus', 's7d': 's7d_donus', 's15d': 's15d_donus'}; RES = {'s15': 'harita_s15_tam.png', 's4d': 'harita_s4_donus.png', 's6d': 'harita06_donus.png', 's7d': 'harita07_donus.png', 's15d': 'harita15_donus.png'}
def main():
    a = sys.argv[1:]; ad = a[0]; n = ad[1:]
    r = json.load(open(os.path.join(KOK, 'notlar', 'inceleme', 'paket11', DIZIN.get(ad, 's%s_tam' % n), 'recete_tam.json'))); m = maske(r, ad)
    zp = os.path.join(KOK, 'teslim', 'video_%s.zip' % (ad if ad.endswith('d') else ad + 't')); out = os.path.join(KOK, 'notlar', 'inceleme', 'paket11', DIZIN.get(ad, 's%s_tam' % n), 'video_maske.png'); cv2.imwrite(out, m)
    b2 = io.BytesIO(); Image.fromarray(m, 'L').save(b2, 'PNG')
    if '--yalniz-maske' in a:
        z = zipfile.ZipFile(zp); tum = {i.filename: z.read(i.filename) for i in z.infolist()}; z.close(); tum['2_maske.png'] = b2.getvalue()
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            for k, v in tum.items(): z.writestr(k, v)
    else:
        h = H[ad]; src = Image.open(os.path.join(KOK, 'notlar', 'inceleme', 'paket11', DIZIN.get(ad, 's%s_tam' % n), RES.get(ad, 'harita%s_tam.png' % n))).convert('RGB').resize(BAS, Image.LANCZOS)
        b1 = io.BytesIO(); src.save(b1, 'PNG')
        with zipfile.ZipFile(zp, 'w', zipfile.ZIP_DEFLATED) as z:
            z.writestr('1_baslangic_karesi.png', b1.getvalue()); z.writestr('2_maske.png', b2.getvalue()); z.writestr('OKU_video_%s.txt' % (ad if ad.endswith('d') else ad + 't'), '\ufeff' + oku_yaz(ad, h))
    # kaplama kontrol karesi
    bas = Image.open(io.BytesIO(zipfile.ZipFile(zp).read('1_baslangic_karesi.png'))).convert('RGB').resize(BAS); k = np.array(bas).astype(np.float32); mk = m[..., None] / 255.0
    k = k * (0.35 + 0.65 * mk) + np.array([0, 0, 90], np.float32) * (1 - mk) * 0.5   # duragan = mavi ton
    Image.fromarray(np.clip(k, 0, 255).astype(np.uint8)).save(os.path.join(KOK, 'notlar', 'inceleme', 'paket11', DIZIN.get(ad, 's%s_tam' % n), 'video_maske_kaplama.jpg'), quality=85)
    print(zp, os.path.getsize(zp), 'duragan(tam siyah) oran %.2f' % (m == 0).mean())
main()
