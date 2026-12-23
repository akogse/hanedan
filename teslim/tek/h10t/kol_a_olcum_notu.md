# KONTROL RAPORU h10t (stage10_tam)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | yuva 1 (S donemeci ust kivrim okcu) KALDIRILIR (N300b); yuva 9 TASINMAZ (inceleyen N306c: kaldirma ortusmeyi cozdu, UYARI 0); madde 1 (ilk plakaya kadar korumasiz giris) ve madde 4 (dE 12.6, rampa istemi cozer) h10t icin ISTISNA ONAYLI (inceleyen) |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [(1, 4, 53, 131)] sonra [] |
| 3 avlu + hayalet (N299) | YESIL | hayalet (kol C, G sabit) + mavi cerceve = ayak izi+kopru uclari zarfi; cerceve/stage10_tam.json; kol C kilidi: ayak izi %100 ortusme, tasma 0 |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi |
| 5 bant ve HUD | YESIL | bant once {'21:9': [False, 61.1], '19,5:9': [False, 1.0]} sonra {'21:9': [False, 61.1], '19,5:9': [False, 1.0]} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | resim zaten E bagli (gb2 *_e): yeni kenar isi yok; girdi E tuvali 1536x1024 |
| 8 tek istem + isaretli | YESIL | istem.txt (EN), 1_resim.png, 2_referans_B.jpg, 3_duzeltme_isaretli.png (hayalet+mavi+turuncu+kirmizi X) |

Oncekinden fark: bu harita daha once kullaniciya verilmedi (avlu-4 grup ZIP iptal); N298+N299+N300 eklendi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 1, istemde "repaint that plate pad as plain ground" cümlesi 1 -> YESIL
