# N280 capraz kontrol: benim hesap ile kroki kolu araci (n280_kapsama.py)

SONUC: oyunun gercek okcu menzili `kaynak/oyun.js` archer L1 range 300 ve hedefleme `hypot(dx, dy*1.15) <= range` (satir ~25086): ELIPS, dikeyde ~261. Kroki kolu elips kullaniyor (dogru); ilk sayfalarim DAIRE kullaniyordu (dikey kapsami fazla gosteriyordu) -> sayfalar ELIPSE cevrildi ve yeniden uretildi (tum yesil/kirmizi isaretler guncel).

FARKIN ASIL NEDENI: kroki kolunun dalinda (paket11c1-n184) TABLO yuva/yol verisi benim agacimdan (n270-avlu-olcum, onayli resimlerle uyumlu) FARKLI (ornegin stage7_tam orada 19 yuva, bende 11). Bu yuzden kroki dali veri/ -> `veri_kroki_dali/` olarak saklandi; ayni araci BENIM TABLO uzerinde kosturdum -> `veri_ko10/`. Asagi tablo bu ikisini karsilastirir (ayni veri, iki yontem).

Korumasiz = ardisik kapsama-0 yol parcasi >=150 birim. Benim: ham yol noktalari 12 birim ornek; onun: catmull egri 8 birim ornek.

| harita | benim korumasiz (parca/birim) | onun aracinin sonucu (ayni TABLO) | kroki dali verisi (farkli TABLO) | fark nedeni | gereksiz: benim kirmizi / onun aday | eksik: benim yesil / onun aday |
|---|---|---|---|---|---|---|
| kizilay_tam | 1 / 192 | 1 / 256 | 1 / 256 | uyumlu (<=64 birim) | 3 / 9 | 1 / 1 |
| stage10_donus | 4 / 2040 | 4 / 2704 | 2 / 608 (yuva 18 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 664 br | 3 / 9 | 3 / 6 |
| stage10_tam | 1 / 936 | 1 / 1256 | 1 / 256 (yuva 15 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 320 br | 2 / 10 | 3 / 1 |
| stage11_donus | 0 / 0 | 1 / 192 | 1 / 192 | uyumlu (<=192 birim) | 8 / 17 | 0 / 1 |
| stage11_tam | 2 / 840 | 2 / 1144 | 0 / 0 (yuva 19 != 11) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 304 br | 0 / 4 | 3 / 2 |
| stage12_donus | 3 / 1680 | 3 / 2272 | 6 / 2256 (yuva 12 != 11) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 592 br | 2 / 8 | 3 / 3 |
| stage12_tam | 1 / 276 | 2 / 528 | 2 / 528 | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 252 br | 11 / 16 | 3 / 2 |
| stage13_donus | 2 / 1632 | 2 / 2216 | 1 / 224 (yuva 19 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 584 br | 0 / 8 | 0 / 3 |
| stage13_tam | 1 / 576 | 1 / 776 | 0 / 0 (yuva 19 != 12) | uyumlu (<=200 birim) | 0 / 10 | 3 / 1 |
| stage14_donus | 0 / 0 | 1 / 160 | 1 / 160 | uyumlu (<=160 birim) | 5 / 18 | 0 / 1 |
| stage14_tam | 3 / 972 | 3 / 1296 | 0 / 0 (yuva 20 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 324 br | 2 / 7 | 3 / 4 |
| stage15_donus | 4 / 2064 | 4 / 2736 | 1 / 280 (yuva 20 != 9) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 672 br | 3 / 2 | 3 / 8 |
| stage15_tam | 2 / 912 | 2 / 1216 | 1 / 224 (yuva 20 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 304 br | 0 / 6 | 3 / 3 |
| stage16_donus | 0 / 0 | 2 / 368 | 2 / 368 | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 368 br | 10 / 19 | 3 / 2 |
| stage16_tam | 1 / 792 | 1 / 1056 | 1 / 224 (yuva 21 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 264 br | 2 / 6 | 3 / 2 |
| stage1_donus | 2 / 1956 | 2 / 2648 | 1 / 256 | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 692 br | 2 / 9 | 3 / 2 |
| stage2_donus | 2 / 1488 | 2 / 1992 | 0 / 0 (yuva 11 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 504 br | 1 / 10 | 3 / 3 |
| stage2_tam | 1 / 732 | 1 / 984 | 3 / 488 (yuva 11 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 252 br | 2 / 11 | 3 / 1 |
| stage3_donus | 0 / 0 | 0 / 0 | 0 / 0 | uyumlu (<=0 birim) | 1 / 10 | 0 / 2 |
| stage3_tam | 3 / 1416 | 3 / 1920 | 0 / 0 (yuva 13 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 504 br | 3 / 4 | 3 / 5 |
| stage4_donus | 2 / 1764 | 3 / 2520 | 1 / 256 (yuva 15 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 756 br | 5 / 8 | 3 / 5 |
| stage4_tam | 1 / 1176 | 1 / 1576 | 3 / 544 (yuva 15 != 12) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 400 br | 3 / 9 | 3 / 1 |
| stage5_donus | 1 / 168 | 1 / 224 | 1 / 224 | uyumlu (<=56 birim) | 7 / 15 | 3 / 2 |
| stage5_tam | 4 / 3420 | 4 / 4560 | 1 / 160 (yuva 17 != 9) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 1140 br | 2 / 2 | 3 / 5 |
| stage6_donus | 6 / 2808 | 6 / 3688 | 0 / 0 (yuva 17 != 10) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 880 br | 4 / 4 | 3 / 9 |
| stage6_tam | 3 / 1272 | 4 / 1880 | 0 / 0 (yuva 17 != 10) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 608 br | 3 / 5 | 3 / 5 |
| stage7_donus | 4 / 4608 | 4 / 6152 | 0 / 0 (yuva 19 != 10) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 1544 br | 4 / 5 | 3 / 6 |
| stage7_tam | 3 / 3168 | 3 / 4240 | 0 / 0 (yuva 19 != 11) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 1072 br | 1 / 5 | 3 / 4 |
| stage8_donus | 0 / 0 | 1 / 192 | 1 / 192 | uyumlu (<=192 birim) | 5 / 13 | 3 / 1 |
| stage8_tam | 1 / 168 | 1 / 224 | 1 / 224 | uyumlu (<=56 birim) | 5 / 15 | 1 / 1 |
| stage99_tam | 0 / 0 | 0 / 0 | 0 / 0 (yuva 22 != 24) | uyumlu (<=0 birim) | 5 / 17 | 0 / 2 |
| stage9_donus | 0 / 0 | 0 / 0 | 0 / 0 | uyumlu (<=0 birim) | 9 / 13 | 2 / 1 |
| stage9_tam | 3 / 1644 | 3 / 2184 | 1 / 192 (yuva 17 != 11) | onun egri yolu/8 birim ornek + yuva menzil merkezi; benim ham poligon yol 12 birim (kose kesme): fark 540 br | 2 / 1 | 3 / 3 |

Gereksiz/eksik sayilari yontem farkidir: kroki araci gereksiz = kapsama <%6 ve tek-kapsama <%1,5 ya da ortusme >=%97 (cok siki, az aday); benim kirmizi = kapsama <%6 ya da kapsanan noktalarin >%80'i >=4 kuleyle kapli (S cebi yigilmasi). Eksik: o yol boyunca bos zemin + plaka cakismazligi (resme bakmadan), ben ek olarak resim zemin rengi/doku maskesi uyguladim.
Karar: menzil modeli ayni (elips 300); sayfalardaki isaretler GOZLE yargilanir, sayilar degil. Kroki dali TABLO verisi ayri bir yuva durumudur (yeni kroki); onunla ayni haritada karsilastirma yapmadan once TABLO esitlenmeli.
