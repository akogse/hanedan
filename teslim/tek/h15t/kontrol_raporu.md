# KONTROL RAPORU h15t (stage15_tam)

| madde | sonuc | ayrinti |
|---|---|---|
| 1 yuva (N280) | YESIL | N280 TEMIZ: yuva degismez (12 plaka) |
| 2 SERT+UYARI (N300) | YESIL | SERT once [] sonra []; UYARI once [(6, 7, 0, 178)] sonra [(6, 7, 0, 178)] |
| 3 avlu + hayalet (N299) | YESIL | hayalet (kol C, G sabit) + mavi cerceve = ayak izi+kopru uclari zarfi; cerceve/stage15_tam.json; kol C kilidi: ayak izi %100 ortusme, tasma 0 |
| 4 kopru ayagi (N298) | YESIL | BRIDGE FOOT TRANSITION istemde + turuncu F cercevesi |
| 5 bant ve HUD | YESIL | bant once {'21:9': [False, 113.6], '19,5:9': [False, 49.7]} sonra {'21:9': [False, 113.6], '19,5:9': [False, 49.7]} (HUD: kol C N303 kontrol araci bekleniyor) |
| 6 G8h | SARI | kol C N303 KONTROL ARACI bekleniyor (elle olculmedi) |
| 7 kenar genisletme (E) | YESIL | resim zaten E bagli (gb2 *_e): yeni kenar isi yok; girdi E tuvali 1536x1024 |
| 8 tek istem + isaretli | YESIL | istem.txt (EN), 1_resim.png, 2_referans_B.jpg, 3_duzeltme_isaretli.png (hayalet+mavi+turuncu) |

Oncekinden fark: bu harita daha once kullaniciya verilmedi (avlu-4 grup ZIP iptal); N298+N299+N300 eklendi.


Doldur kuralı (N303 madde 8): kırmızı X sayısı 0, istemde "repaint that plate pad as plain ground" cümlesi 0 -> YESIL
