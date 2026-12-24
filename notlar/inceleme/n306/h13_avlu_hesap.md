# N306 (2): h13t / h13d avlu: G_hedef ve kayma (kol C hesabi)
**G_hedef = 813** (ikisi de). G10c: yukseklik G >= 2*374/0.92 = 813 (belirleyici); genislik 0,95G >= 2,5*235 = 588 -> G >= 619 (813'te saglanir: 772 >= 588).
Hayalet (G=813) ve cerceveleri: notlar/inceleme/n299/hayalet/stage13_tam.{png,json}, stage13_donus.{png,json} (onceki G700 hayaletlerin YERINE; F env F_DX/F_DY ile).

## Neden sigmiyor
Avlu onerisi ankraji (tam 2012,285 / donus 1998,282 dunya): kamera ust siniri G'yi tam icin 319-325'e, donus icin 81-173'e dusuruyor (sinirlayici 'ust': ust HUD + 8 px; sag sinir 628-651, sol/alt serbest). Yani avlu haritanin USTUNDE; 813 kale icin yukseltilemez.

## Gereken yer (n277 kamera sinirlari, 844x390 ve 1050x450 ikisi de >= 813; en kucuk oklid kayma, onerinin ustune)
| harita | yeni F (dunya) | kayma | G sinirlari 844/1050 | sinirlayici |
|---|---|---|---|---|
| stage13_tam | (1842,5 ; 724,8) | dx -170, dy +440 (aşağı) | 814 / 820 | ust |
| stage13_donus | (1847,5 ; 941,8) | dx -150, dy +660 (aşağı) | 816 / 822 | sag/ust |
Resim px (logik 1536 genis; resim px x2 = 3072): tam avlu ankraji (2272, 1234)/3072x2048, donus (2278, 1261)/3072x1638: yani avlu ~235 (tam) / ~352 (donus) logik px ASAGI + ~85 px SOLA kayar. donus resmi 1638 px yuksek: F'nin alt kenara payi 377 px.

## Avlu ayak izi (0,90G x 0,33G = 732 x 268 dunya birimi = 781 x 286 px @3072) tasma
Cerceve resim px: tam (2228,987)-(3009,1273); donus (2234,1013)-(3014,1300). Resim sinirlarina gore tasma: sol 0, sag 0, ust 0, alt 0 (sag kenara 63 px / 58 px pay kalir). Kale sprite kutusu yukari 811 px'e kadar cikar (tam y 463'e; yuksek kule govdesi, G10c: arka sur ustune tasabilir). Yon: cerceve disa tasmaz; SAGA yakinlik (63 px) icin E kenar uzatmasinin SAG tarafi bu avluyu kesmemeli (E agi 3:2 tuvale uzatinca orta resim ayni kalir; kenar uzatma yalniz dis serit).

## Yan etkiler (yeni F'de kale kutusuna giren plakalar, oyun TABLO yuva no)
- tam: plaka 5; donus: plaka 7, 10 -> tasinmali/silinmeli (kale govdesi kutusu, +-80/45/25 pay).
- Yol ucu yeni kapiya uzatilmali (kapi ~ F + (0,3G ; 0,77G) - KF); eski yol ucu ~(1880,480)/(1968,476) avlunun ustunde kalir; yol son kismi ~245/466 birim asagi kivrilmali = YENI YOL CIZIMI (resim isi).
- Kenar genisletme E ile birlikte: bu haritalar E bagli degil mi? (kontrol: h13 TABLO genis_resim yok -> once E).
Bu hesap yalniz kamera/G10c sinirlari; yerlesimin gorsel uygunlugu (yolun avluya kivrilmasi) kol A + inceleyen kararidir.
