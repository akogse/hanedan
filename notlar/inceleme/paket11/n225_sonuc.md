# N225 SONUC (kol-metin, DENEME; canliya DEGIL)
Araclar: araclar/plaka_resimden.py (elips-halka sablonu, tum resimde arama, olcek tutarliligi, macar eslesmesi; 12/12 plaka her haritada, en zayif secilen / ilk secilmeyen skor orani 1,20-1,74, kontrol kareleri `<harita>/plaka_kontrol.png`), araclar/yol_resimden.py (yol rengi a/b maskesi + dijkstra orta cizgi; `<harita>/yol_kontrol.png`; elle ornek nokta: s3 `700,290;170,600`, s4 `140,300`, s13 `250,275`), araclar/tablo_deneme_bagla.py (TABLO + assets/tablo_stage<N>_tam_boyali.webp, TUM 21:9 tuval 3072x2048, ex 192 / ey 128), araclar/goz_testi_kare.py, araclar/secimli_calistir.py. s4 duzen.json: kol-harita dalindan geri getirildi (notlar/inceleme/paket11/s4_tam/duzen.json, 12 yuva, tek yol; onceki s4 olcumu yanlis kilavuzla (17 yuva TABLO) yapilmisti, gecersiz).
Onemli bulgu: boyali resim krokiyi izlemiyor; kilavuza gore yol sapmasi (px, 1536): s2 15/30/101 (medyan/p90/azami), s3 54/194/251, s4 31/86/98, s10 19/58/114, s13 31/68/109. Plaka-yuva kilavuz sapmasi medyan 31-89 px. Yani G8/yuva/guvenli alan sayilari artik RESIMDEN (kilavuzdan degil).
Ust guvenli alanin asil bulgusu: oyun dokusu 21:9 tuvalin KIRPILMIS orta kesiti idi (ey yok) -> ust plakalarin kulesi (yuva-271 birim) resmin ustune tasiyor, kamera cozemez. Cozum: tam tuval dokusu + ey 128 (kod N212'de vardi) ve alan[0] = en ust yuva y - 275.
## HARITA s2_tam SONUC
| yol sapmasi | yuva | G8 | guvenli alan (ust, 21:9/19,5:9/16:9/4:3) | kale | yan bant | bot | pageerror |
|---|---|---|---|---|---|---|---|
| medyan 15 / p90 30 px | 12 | 2 ihlal (kavis 66, yuva 1; yuva-yol max 276>260) | 0/0/0/0 ihlal (marj -1 .. +10; alan[-232,976]) | 440 tint 0xb6b0af, yuva cakismasi yok, ankraj-yol 39 | 0/0 (ex clamp) | ZAFER kale 22/22 | 0 |
## HARITA s3_tam SONUC
| 54 / 194 px (resim yolu buyuk sol dongu cizmis, kroki degil) | 12 | 8 ihlal (giris 1, kavis 48, yuva 6; yuva-yol max 282) | 0/0/0/0 (marj +3..+11; alan[-150,1053]) | 440 tint 0xf7fff9, ankraj-yol 19,6 (yol ankraja 128 px duz uzatildi) | 0/0 | ZAFER 27/27 (kule 9/12) | 0 |
## HARITA s4_tam SONUC
| 31 / 86 px | 12 | 4 ihlal (kavis 112<120, alan 1, yuva 2; kale kutusu ile yuva 8 cakisiyor) | 0/0/0/0 (marj +73..+130; alan[-310,872]; yol girisi ustten: gorunur) | 440 tint 0xf3ffec | 0/0 | ZAFER 28/28 | 0 |
## HARITA s10_tam SONUC
| 19 / 58 px | 12 | 0 ihlal | 0/0/0/0 (marj +3..+42; alan[-208,772]) | 440 tint 0xd7c7b3 | 0/0 | ZAFER 20/28 | 0 |
## HARITA s13_tam SONUC
| 31 / 68 px | 12 | 0 ihlal | 0/0/0/0 (marj +3..+64; alan[-26,1019]) | 440 tint 0xbabab5 | 0/0 | ZAFER 32/32 | 0 |
Ortak: giris_kenar_px (resim_olc_hepsi aleti) s4 40,5 px ve s13 21,9 px RED veriyor: alet kilavuz basina bakiyor, benim cizgim kenara degiyor (s4 son 72 px, s13 42 px duz uzatma; yol rengi golgede maskeyi kaciriyor): GOZLE kontrol edildi, yol kenara ulasiyor. Plaka-zemin karsitligi hala 12/12 < 3:1 (WCAG 1,08-1,83; boyali plaka dogasi, kodla cozulmez). Ust giris: s2 21:9 acilista yol basi ekran altinda (gorunmez, pan ile gorulur); ALT: acilis kamerasinda en alttaki 1-3 yuva alt menunun altinda kalabilir (bilgi: s2, s3, s1t 21:9).
## (d) s1t yan bant (kamera zoom clamp)
kod: setupCamera z0 = max(zc*0.8, sigZ, TB.ex ? ekranW/G.w : 0). Yan bant s1t: 844x390 52/49 -> 0/0, 934x400 121/118 -> 0/0, 1024x439 132/131 -> 0/0, 1024x768 0/0. s12d (sid 24, secim {23:11}): 0/0 tum 4 boyutta, ihlal 0. Diger haritalar etkilenmedi: ex'siz stage 12 ve 7 icin eski ve yeni index.html ust_guvenli zoom/ihlal ciktilari BIREBIR ayni (`genis/` ve ../d6 olcumu), ifade ex yokken 0.
s1t yuva 11 (ust guvenli): alan[0] -140 -> -190: ihlal 0 (4 oran, marj +5..+38; once -39/-36 @21:9,19,5:9); bot32 sid 1 ZAFER 20/20; yuva dusurmeye gerek kalmadi. Bedel: 21:9'da en alt yuva 1,4 (y 828) acilista alt menu altinda (-72 px, -7 @19,5:9), pan ile ulasilir.
Dosyalar: genis/ust_guvenli_s1t_clamp_A|B.json, ust_guvenli_s12d_clamp.json, genis/ekran_n225/*.jpg, bot_s1t_n225.json.
## (e) s4 kalkan fleur-de-lis ve (1) s10 gargoyle goz testi
goz/s4_kalkan_fleur_birebir.jpg (1:1 oyun ici): mavi krallik kalkanlari, fleur-de-lis seciliyor, sancaklar mavi-altin; dalga 3 karesi ayrica olc_s4_tam/ekran_bagli/. goz/s10_gargoyle_kaide_birim.jpg: kaide heykeli (oturan) ile gargoyle birimi (kanatli, kucuk) yan yana, yol ustunde; siluet farki gorunur, birim heykelden ~5 kat kucuk. Duzenleme istemi kullaniciya VERILMEYECEK (karar N225).
## KALAN
h14_tam, h16_tam: resim dosyalari paket11c1-gelen'de YOK (git fetch sonrasi sadece h01-h13 var); gelince: plaka_resimden + yol_resimden + resim_olc_hepsi + tablo_deneme_bagla + video ZIP. Yan: h16 mavi-altin sancak goz testi o zaman.
Video ZIP'leri s2t..s13t icin onceki kolun yaklasik maskeleri duruyor; bu turda plaka/yol merkezleri degisti, maske yenilemesi yapilmadi.
