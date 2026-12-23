# N270 avlu / kapi / on sur listesi

Olcum: goz ile 1:1 kirpma uzerinde (poligonlar +-10-15 px; isaretli kareler `<harita>/avlu_isaretli.jpg`). px = onayli orijinal resmin mantiksal pikseli (1536 genislik); dunya koordinati genisletmeden etkilenmez. Maske: `assets/tablo_<harita>_onsur.webp` (alfa'li, kenar ~2-3 px yumusak, kapi agzi maskeden cikarilmis). Kale onerisi: kopru ayagi (ankraj) kapi ic yuzunde, kale_G = min(mevcut, ic genisligin %70'i) -> kale ayak izi ~%60-75, ON SURUN ARKASINDA (maske kale govdesinin alt kismini orter). Sprite (kale_buyuk 1200x1200) kopruyu sol-altta tasir; kapi sol-alt/asagi bakan tum haritalarda ayna gerekmez (yol kaleye soldan gelir). Resmin sag kenarinda kesilen avlular E genislemesinde devam eder (yeniden olc). Tum yol uzunluk degisimleri icin bot kanitu gerekir; TABLO.zor ve kayit bicimi degismez.

| harita | avlu | ic gen. (dunya) | kapi merkez (dunya) / genislik / yon | mevcut kale (G) | oneri ankraj (dunya) / G / oran | yol uzunluk degisimi | maske |
|---|---|---|---|---|---|---|---|
| kizilay_tam | YOK (acik meydan, merkez [1725.0, 720.0]) | - | - | [1712, 773] (440) | mevcut yer uygun | 0 | gerekmez |
| stage10_donus | var | 469 | [1933.9, 557.1] / 112 / sol-asagi | [1943, 588] (440) | [2055.8, 500.8] / 330 / 0.7 | +120.3 | assets/tablo_stage10_donus_onsur.webp |
| stage10_tam | var | 375 | [2037.0, 458.6] / 131 / sol-asagi (rampa) | [1880, 640] (440) | [2055.8, 439.9] / 260 / 0.69 | +45.5 | assets/tablo_stage10_tam_onsur.webp |
| stage11_tam | var | 638 | [2031.4, 646.1] / 131 / asagi-sol | [1949, 753] (440) | [2074.5, 599.2] / 440 / 0.69 | +28.7 | assets/tablo_stage11_tam_onsur.webp |
| stage12_donus | YOK (acik meydan, merkez [1904.2, 505.6]) | - | - | [1928, 772] (440) | mevcut yer uygun | 0 | gerekmez |
| stage13_donus | var | 431 | [1975.1, 362.0] / 131 / sol-asagi (merdiven) | [1968, 476] (440) | [2059.5, 277.6] / 300 / 0.7 | +114.1 | assets/tablo_stage13_donus_onsur.webp |
| stage13_tam | var | 431 | [1990.1, 364.9] / 131 / sol-asagi (merdiven) | [1880, 480] (440) | [2074.5, 280.5] / 300 / 0.7 | +7.5 | assets/tablo_stage13_tam_onsur.webp |
| stage14_tam | var | 712 | [1980.8, 805.5] / 150 / sol (yol soldan duz gelir) | [1718, 858] (440) | [2027.6, 749.2] / 440 / 0.62 | +125.8 | assets/tablo_stage14_tam_onsur.webp |
| stage15_donus | var | 431 | [2233.9, 346.1] / 131 / sol-asagi | [2093, 399] (440) | [2243.2, 289.9] / 300 / 0.7 | +55.4 | assets/tablo_stage15_donus_onsur.webp |
| stage15_tam | var | 488 | [2140.1, 655.5] / 112 / asagi-sol | [2065, 702] (440) | [2149.5, 589.9] / 340 / 0.7 | +47.1 | assets/tablo_stage15_tam_onsur.webp |
| stage16_tam | YOK (acik meydan, merkez [2093.2, 505.5]) | - | - | [2093, 652] (440) | mevcut yer uygun | 0 | gerekmez |
| stage1_donus | YOK (acik meydan, merkez [2149.5, 547.7]) | - | - | [1940, 645] (440) | mevcut yer uygun | 0 | gerekmez |
| stage1_tam | YOK (acik meydan, merkez [2073.5, 543.9]) | - | - | [1958, 633] (440) | mevcut yer uygun | 0 | gerekmez |
| stage2_donus | var | 619 | [2140.1, 294.5] / 178 / asagi (rampa asagidan, yol soldan) | [1996, 476] (440) | [2149.5, 243.9] / 430 / 0.69 | +130.8 | assets/tablo_stage2_donus_onsur.webp |
| stage2_tam | var | 574 | [2149.5, 364.9] / 131 / sol-alt (yol sol-alttan gelir) | [1880, 600] (440) | [2158.9, 327.4] / 400 / 0.7 | +217.1 | assets/tablo_stage2_tam_onsur.webp |
| stage3_donus | YOK (acik meydan, merkez [1800.0, 435.0]) | - | - | [1777, 512] (500) | mevcut yer uygun | 0 | gerekmez |
| stage3_tam | var | 574 | [2121.4, 768.0] / 150 / asagi/sol-alt (yol soldan gelir) | [1880, 760] (440) | [2130.8, 726.8] / 400 / 0.7 | +192.6 | assets/tablo_stage3_tam_onsur.webp |
| stage4_donus | var | 562 | [2046.4, 520.5] / 131 / sol (kanatsiz aralik) | [2046, 543] (440) | [2121.4, 464.2] / 390 / 0.69 | +93.9 | assets/tablo_stage4_donus_onsur.webp |
| stage4_tam | var | 611 | [2008.9, 528.0] / 112 / sol (yol soldan/yukaridan gelip kapi aralığına girer; kapi kanadi yok, acik aralik) | [1880, 560] (440) | [2055.8, 477.4] / 430 / 0.7 | +76.5 | assets/tablo_stage4_tam_onsur.webp |
| stage5_tam | var | 619 | [996.4, 880.5] / 94 / asagi/sol (yol soldan gelir) | [1010, 950] (480) | [1033.9, 824.2] / 430 / 0.69 | +119.0 | assets/tablo_stage5_tam_onsur.webp |
| stage6_donus | var | 356 | [2280.8, 486.8] / 150 / sol-asagi (rampa) | [2193, 631] (440) | [2337.0, 449.2] / 250 / 0.7 | +59.8 | assets/tablo_stage6_donus_onsur.webp |
| stage6_tam | var | 375 | [2252.6, 449.2] / 150 / sol-asagi (rampa sol-alttan cikar) | [2140, 684] (440) | [2308.9, 393.0] / 260 / 0.69 | +66.0 | assets/tablo_stage6_tam_onsur.webp |
| stage7_donus | var | 656 | [283.9, 252.4] / 169 / sol-asagi | [89, 333] (440) | [274.5, 214.9] / 440 / 0.67 | +74.2 | assets/tablo_stage7_donus_onsur.webp |
| stage7_tam | var | 656 | [283.9, 252.4] / 169 / sol-asagi (yol soldan gelir) | [87, 365] (440) | [274.5, 214.9] / 440 / 0.67 | +62.2 | assets/tablo_stage7_tam_onsur.webp |
| stage99_tam | YOK (acik meydan, merkez [2070.0, 540.0]) | - | - | [1892, 574] (440) | mevcut yer uygun | 0 | gerekmez |
| stage9_tam | var | 675 | [77.6, 711.8] / 169 / asagi-sol (yol asagidan gelir) | [115, 776] (440) | [152.6, 589.9] / 440 / 0.65 | +113.2 | assets/tablo_stage9_tam_onsur.webp |

Olcumu YAPILMAYANLAR (yeni resim gelecek / bekleyen): stage8_tam (h08t), stage12_tam (h12t), stage14_donus (h14d_v2), stage5_donus, stage8_donus, stage9_donus, stage11_donus, stage16_donus: resimler degisecegi icin yeni resimle olculur.

Cekinceler: stage5_tam ve stage6_tam on sur poligonlari kaba (alcak direk+duvar, kapi cok kucuk); stage7_tam/stage7_donus sol parcasi rampa zeminini de kapsiyor (kopru ustune binebilir): kareden bak. stage2_donus kapi kanatlari resimde KAPALI cizili (kapi agzi maskeden cikarildi ama kanatlar resim pikselinde duruyor). stage6_tam/stage6_donus/stage10_tam/stage10_donus/stage13_*: avlu kucuk, kale_G 250-330.
## Kenar hatasi ve isik uyumsuzlugu (N270/N271/N272)

| harita | kenar hatasi px (maske-Canny medyan) | isik sinifi | isik uyumsuzluk skoru (dE) | sinif varyanti + kaleTint |
|---|---|---|---|---|
| kizilay_tam | - | gece | 40.1 | kale_buyuk_gece 0xffff99 |
| stage10_donus | 0.48 | kis | 7.0 | kale_buyuk_kis 0xfbf6f6 |
| stage10_tam | 0.48 | gun | 5.5 | kale_buyuk 0xddc6b4 |
| stage11_tam | 0.48 | gece | 8.6 | kale_buyuk_gece 0xffffd7 |
| stage12_donus | - | kis | 30.8 | kale_buyuk_kis 0xf5faff |
| stage13_donus | 0.48 | gece | 10.1 | kale_buyuk_gece 0xffffff |
| stage13_tam | 0.48 | gece | 5.7 | kale_buyuk_gece 0xffffbd |
| stage14_tam | 0.48 | gun | 16.2 | kale_buyuk 0xf6ffff |
| stage15_donus | 0.48 | gece | 34.9 | kale_buyuk_gece 0xffffe6 |
| stage15_tam | 0.48 | gun | 9.7 | kale_buyuk 0xf0ebb1 |
| stage16_tam | - | gece | 20.6 | kale_buyuk_gece 0xffffff |
| stage1_donus | - | gece | 29.6 | kale_buyuk_gece 0xffffff |
| stage1_tam | - | gun | 11.6 | kale_buyuk 0xeef6cd |
| stage2_donus | 0.48 | firtina | 17.9 | kale_buyuk_firtina 0xf6e9ff |
| stage2_tam | 0.48 | gece | 9.1 | kale_buyuk_gece 0xfffe9d |
| stage3_donus | - | kis | 24.7 | kale_buyuk_kis 0xcaf3ff |
| stage3_tam | 0.48 | gun | 6.2 | kale_buyuk 0xfaffff |
| stage4_donus | 0.48 | gece | 8.2 | kale_buyuk_gece 0xffffff |
| stage4_tam | 0.48 | gun | 10.4 | kale_buyuk 0xffffff |
| stage5_tam | 0.48 | gun | 7.1 | kale_buyuk 0xddccc1 |
| stage6_donus | 0.48 | kis | 2.1 | kale_buyuk_kis 0xbdc1c3 |
| stage6_tam | 0.48 | firtina | 9.4 | kale_buyuk_firtina 0xffffff |
| stage7_donus | 0.48 | gece | 35.3 | kale_buyuk_gece 0xffffca |
| stage7_tam | 0.48 | gun | 10.1 | kale_buyuk 0xecd2ca |
| stage99_tam | - | gun | 24.2 | kale_buyuk 0xffffe0 |
| stage9_tam | 0.48 | gun | 11.5 | kale_buyuk 0xdce8ff |

Not: skor = Lab ortalama farki + parlak uc (p95 L) + soguk piksel orani; >20 belirgin, >35 cok belirgin yapistirilmis. Kale sprite tint yalniz karartir; gece sprite soguk-mavi, sicak turuncu gece sahnelerinde (stage2_tam) kale_buyuk + sicak tint daha iyi (oneri alani). kenar hatasi px resmin kendi Canny kenarina mesafe; elle kontrol onsur_kontrol.jpg.
Maske notu: stage7_tam/7_donus/5/6 sol-sag ayak/sancak duvarlari sikilastirildi, rampa zemini maskeden cikarildi; stage2_donus kapi kanatlari maskeden CIKARILDI (kapi acik gorunsun diye; resimde kapali cizili, dusman girisi kapida): karar yazili.

## Goz kontrolu (2. tur, 1:1 onsur_kontrol.jpg)
tamam: stage2_tam, stage3_tam, stage4_tam, stage7_tam, stage7_donus, stage6_donus, stage9_tam, stage10_donus, stage13_tam, stage13_donus, stage14_tam
duzeltildi (sag kuyruk kirpildi, kaya/agac disarida): stage11_tam, stage10_tam (kirmizi agac), stage15_tam
sorunlu (kenar >3 px olabilir, ince elle cizim gerek): stage5_tam (alcak duvar seridi gevsek), stage6_tam (kaba), stage2_donus (sol ust lob), stage15_donus (avlu zemininde leke), stage4_donus (sag kuyruk)

## Goz kontrolu (3. tur, 1:1 baktim: onsur_kontrol.jpg = 2x doku 1:1 kirpma, cizgi bindirilmis)
Ikinci turdaki "tamam" yargisi kucuk montajdan verilmisti, gecersiz. Bu turda 5 sorunlu + 8 gevsek harita (5,6,2d,15d,4d,10d,10t,11,14,15t,13t,13d,9,6d,4t) elle cokgen (sur kenarina yakin noktalar, 1:1 kirpma) + GrabCut +-4 px bant ile yeniden cizildi; sonra her harita 1:1 acilip bakildi.
tamam (1:1 baktim): stage3_tam, stage4_tam, stage5_tam, stage6_tam, stage7_tam, stage7_donus, stage6_donus, stage9_tam, stage10_tam, stage10_donus, stage11_tam, stage14_tam, stage15_tam, stage15_donus, stage4_donus, stage13_tam, stage13_donus, stage2_donus (ust sol kose ~4 px tasma)
sorunlu: stage2_tam (sag ve sol sur tepelerinde dis dis (merlon) yer yer 6-8 px kesik/tasma; polygon yukari cekince bosluk birakiyor, dis dis elle kontur gerek)
Sonuc: 18 / 19 tamam, 1 sorunlu. Maske kapi kanatlari: stage2_donus kanatlar maskede yok (giris acik gorunur); stage2_tam kanat maskede (resimde aralik).
Not: "tamam" = gozle +-3 mantiksal px (+-6 doku px) icinde; kenar hatasi px sutunu Canny proxy'sidir, 1:1 goz kontrolu yerine gecmez.

## stage2_tam / stage2_donus ince kontrol (4. tur)
stage2_tam: sol ve sag sur konturu merlon merlon elle cizildi (5.5x ve 5x kirpmada; her dis ayri), banner/direk dahil; onsur_kontrol_ince.jpg (4 parca, 4x buyutme, kenar bindirilmis). 1:1 baktim: dis tepeleri ~+-2 px, TAMAM. Not: sol surun alt tabani ve kapi kanadi yumusak.
stage2_donus: ust sol kose (cit diregi taşması) merlon silueti ile kapatildi, tamam. KALAN: sag sur ust kenari duz cizgi, dis aralari (notch) ~5 px dolu; onsur_kontrol_ince.jpg'de goruluyor, istenirse merlon merlon cizilir.

## N270 kilit duzeltmesi (kapi agzi + kale onerisi)
Kapi agzi merkezi bu turda resimde 1:1 yeniden olculdu (koordinat izgarali kirpma, kapg): onceki merkezler sur uzerine dusuyordu. Doluluk = kapi dairesi (yaricap = genislik/2) icinde on sur maskesi alfa orani.
| harita | kapi merkez px | genislik px | maske doluluk % | kale_oneri x,y,G (dunya) | ayak izi taban/genis | bant uzunlugu (a..b) | kale bandi genisletiyor |
|---|---|---|---|---|---|---|---|
| stage5_tam | [684, 676] | 44 | 1 | 992.0,834.0,440 | 0.99/0.8 | [-189, 892.0] | True |
| stage7_tam | [293, 343] | 52 | 11 | 284.2,150.8,440 | 0.99/0.99 | [-388, 956] | False |
| stage7_donus | [280, 334] | 44 | 11 | 244.2,142.8,440 | 0.99/0.98 | [-388, 954] | False |
| stage14_tam | [1088, 668] | 44 | 14 | 1878.8,694.2,440 | 0.98/0.99 | [-336, 752.2] | True |
| stage15_tam | [1268, 566] | 44 | 9 | 2149.2,578.8,440 | 0.98/0.99 | [-313, 761] | False |
| stage15_donus | [1287, 402] | 40 | 1 | 2224.2,279.8,400 | 0.97/0.67 | [-471, 491] | False |
| stage9_tam | [195, 610] | 90 | - | 72.5,593.0,440 | 0.99/0.82 | [-313, 1008] | False |
| stage13_tam | [1215, 425] | 70 | - | 2012.5,284.8,440 | 0.87/0.79 | [-45, 961] | False |
| stage13_donus | [1207, 321] | 70 | - | 1997.5,281.8,440 | 0.87/0.79 | [-45, 961] | False |
| stage2_donus | [1295, 285] | 95 | - | 2164.0,227.5,440 | 0.99/1.0 | [-244, 913] | False |
| stage6_tam | [1355, 470] | 80 | - | 2221.8,368.2,400 | 0.98/0.64 | [-362, 744] | False |
| stage6_donus | [1370, 490] | 80 | - | 2272.5,428.6,340 | 0.99/0.65 | [-394, 973] | False |

Ayak izi: kale sprite alt %38 (taban) ve alt %65 (genis) alfa piksellerinin avlu_poligon_dunya icinde orani; ikisi >=0.60, sprite tamami resim icinde (12 dunya pay), kapiya uzaklik <=0.6 G. Isaretli kareler: notlar/inceleme/n270/<harita>/kale_oneri_isaretli.jpg (yesil=avlu poligonu, camgobegi=kapi, kirmizi=kopru ayagi, yari seffaf=onerilen kale).
Not: avlu.json kale_oneri_olcum alani araclar/n270_kale.py ile yazilir; n270_avlu.py yeniden calisirsa n270_kale.py de yeniden calistirilmali.
stage7_donus kapi merkezi (280,334) w44: maske doluluk 11 %.

## N274 kapi gecidi seridi (oyun-testi tanimi: son yol noktasi -> kapi merkezi, 8 birim yaricapli serit, maske opak orani <%15)
Oyun-testi sayilari aynen yeniden uretildi (40/36/47/88/61/25/61/79/31/66): ../serit.py avlu_kilit.py ile ayni hesap. NEDEN: maske gecidi ORTMUYOR (gecit zemini acik); eski yol son noktasi on sur/pilonun OTE tarafindaydi, kapi merkezine giden dogru pilon+sura carpiyordu. Kapi merkezi dogru (+-5 birim).
| harita | eski serit % | yeni serit % | yeni yol son noktasi (dunya) | ara nokta onerisi (mevcut yol ucundan sonra) | mevcut yol ucundan yeni uca dogru opak % |
|---|---|---|---|---|---|
| stage5_tam | 40 | 5 | [881.9, 900.5] | [[931.9, 1010.5], [891.9, 1000.5], [881.9, 980.5]] | 72 |
| stage6_tam | 36 | 7 | [2208.1, 571.4] | [[2160.0, 591.4], [2170.0, 571.4], [2190.0, 561.4]] | 63 |
| stage7_tam | 47 | 0 | [148.8, 276.1] | - | 0 |
| stage6_donus | 88 | 7 | [2251.2, 550.2] | - | 52 |
| stage7_donus | 61 | 7 | [137.4, 277.8] | - | 0 |
| stage10_tam | 25 | 0 | [1937.4, 542.2] | - | 0 |
| stage11_tam | 61 | 6 | [1905.8, 679.7] | [[1915.8, 699.7]] | 33 |
| stage14_tam | 79 | 0 | [1642.0, 820.5] | - | 0 |
| stage15_tam | 31 | 6 | [2005.9, 728.8] | [] | 34 |
| stage15_donus | 66 | 0 | [2018.6, 396.4] | [] | 82 |

1:1 kirpmalar: notlar/inceleme/n270/<harita>/serit_kontrol.jpg (serit camgobegi=yeni, turuncu=eski; kirmizi=kapi merkezi, yesil=yeni yol ucu, beyaz cizgi = mevcut yol ucundan yeni uca onerilen yol).
Uyari: stage5/6/11 mevcut yol ucu zaten yanlis yerde (stage5_tam: on pilonun saginda cimde, gercek toprak yol solda); ara noktalarla zemin uzerinden gecit onerildi. stage6_donus: merdiven koridoru ~16-19 birim genis (serit 16 birim), yeni uca giden ikinci ayak %41 opak: yeni yol ucu merdiven kovasinda tek nokta olarak kullanilmali, dusman kisa bir kisimda pilon arkasinda gorunmeyebilir. stage14_tam: giris duvarin SOL ucu acik (yol soldan duz gelir), yeni uc kapinin 110 birim solunda.
Maske DEGISMEDI (gecit zaten acik); yalniz yol ucu/ara nokta onerisi.
