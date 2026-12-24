# s12 dönüş (bölüm 24) yuva yeniden düzeni: ÖNERİ (N188; uygulanmadı, onaya bağlı)

Araç: `python -E araclar/yuva_yarar.py --yalniz harita_stage12_donus`. Kural (N188): her yuva okçu sev.1 menzilinde (300, elips dy*1,15) yolun >=%8'ini görür; kışla toplanma noktası yola ulaşır (menzil+90); iki yuva elipsi >= plaka+20 (250x126); kavşak ve dönemeçler yuvalı; ölü köşe yok.

## Mevcut düzen (20 yuva): 6 GEREKSIZ

| yuva | x,y | okçu sev.1 % | okçu sev.3 % | kışla yola | komşu elips | durum |
|---|---|---|---|---|---|---|
| 1 | 126,586 | 0.0 | 3.5 | 340 | 0.98 | GEREKSIZ |
| 2 | 210,430 | 18.0 | 29.7 | 152 | 1.22 | iyi |
| 3 | 258,178 | 23.3 | 27.9 | 134 | 1.44 | iyi |
| 4 | 318,742 | 16.3 | 26.7 | 158 | 1.44 | iyi |
| 5 | 366,562 | 32.0 | 37.8 | 155 | 0.98 | ÇAKIŞMA |
| 6 | 606,130 | 12.2 | 14.0 | 179 | 1.44 | iyi |
| 7 | 654,814 | 19.8 | 26.2 | 163 | 1.24 | iyi |
| 8 | 666,310 | 22.7 | 28.5 | 167 | 1.19 | iyi |
| 9 | 786,502 | 26.2 | 31.4 | 136 | 1.15 | iyi |
| 10 | 930,742 | 13.4 | 16.3 | 140 | 1.06 | iyi |
| 11 | 954,346 | 0.0 | 7.0 | 315 | 1.19 | GEREKSIZ |
| 12 | 1074,502 | 13.4 | 15.7 | 136 | 1.15 | iyi |
| 13 | 1074,886 | 0.0 | 8.1 | 306 | 1.24 | GEREKSIZ |
| 14 | 1194,742 | 13.4 | 15.7 | 140 | 0.96 | ÇAKIŞMA |
| 15 | 1314,418 | 9.9 | 12.8 | 233 | 1.17 | iyi |
| 16 | 1434,742 | 18.6 | 20.9 | 140 | 0.96 | ÇAKIŞMA |
| 17 | 1530,898 | 3.5 | 11.6 | 262 | 0.98 | GEREKSIZ |
| 18 | 1566,298 | 0.0 | 0.0 | 353 | 1.34 | GEREKSIZ |
| 19 | 1590,466 | 12.8 | 15.1 | 159 | 1.17 | iyi |
| 20 | 1770,922 | 4.7 | 5.2 | 175 | 0.98 | GEREKSIZ |

Çakışma (plaka+20 kuralı): 1-5, 14-16, 17-20 çiftleri 240 birim aralıklı (kural 250). Gereksiz yuvalar: 1 (yoldan 340 uzak, okçu %0), 11 (%0), 13 (%0), 17 (%3,5), 18 (%0), 20 (%4,7); 19 kale kutusuna biniyor (kale çizilince plakayı örter).

## ÖNERİ: 17 yuva (13 kalan + 4 taşınan; 3 kaldırıldı)

Kalanlar AYNEN (1536 görselde plaka yerleri değişmez): 2,3,4,5*,6,7,8,9,10,12,14,15,16*. (* 5 ve 16: kural gereği 12 birim yana kaydı: 5: 366->378, 16: 1434->1446; boyalı plaka merkezinden <=12 birim, tolerans içinde.)

| yuva | eski | yeni | okçu sev.1 % | kışla yola | neden |
|---|---|---|---|---|---|
| 1 | 126,586 | 172,878 | 18,0 | 131 | alt-sol kolun kenarı; eski yer yoldan 340 uzaktaydı |
| 11 | 954,346 | 1528,866 | 8,7 | ~200 | kale ayağı bölgesi alt köşe (dönemeç 1657,604 yakını); eski %0 |
| 13 | 1074,886 | 532,926 | 15,1 | 131 | kavşak güneyi/alt kol; eski %0 |
| 17 | 1530,898 | 928,398 | 8,1 | 256 | orta üst boşluk (kavşak kuzeyi); eski %3,5 |
| 18, 19, 20 | 1566,298 / 1590,466 / 1770,922 | KALDIRILDI | | | 18: %0; 19: kale kutusunda; 20: %4,7 ve alan dışına yakın. Yerlerine yer bulunamadı: kural (250x126 aralık, yoldan >=125) bunları taşımaya izin vermiyor |

Kural kontrolü (öneri, 17 yuva): GEREKSIZ 0, ÇAKIŞMA 0; okçu sev.1 % min 8.1; kışla en uzak yola 256. Yol hücresi (24 birim) 172: <2 yuvanın menzilinde kalan hücre 25 (%14: yol başı/sonu uçları: yuvasız bırakılan 3 kolun dışarı çıkan ilk 200 birimi ve kale yakını).

Kavşak (601,645) 300 birimde yuvalar: 4, 5, 7, 9, 17; dönemeç (1657,604): 11 (yeni), 16, 13 uzak: dönemeç/kale önü tarafı bir yuva az: yuvasız kale önü, kale kutusu ve ankraj nedeniyle (kale kutusu +40 birim yasak).

## Bot denge ölçümü (bölüm 24; araclar/bot32.py yeni `--yuva dosya.json` ölçüm seçeneği, oyun verisi değişmez)

| koşu (bölüm 24, kozmetiksiz bot) | eski 20 yuva | yeni 17 yuva |
|---|---|---|
| normal (zorK=1), ilk zafer | d1 dengeli ZAFER, kale 30/30, kule 20/20 | d1 dengeli ZAFER, kale 30/30, kule 17/17 |
| zorK=1,5, 10 strateji (--hepsi) | 4 zafer (d1 30/30, d5 30/30, d7 14/30, d9 20/30); 3 yenilgi; 3 HATA | 4 zafer (d1 28/30, d5 4/30, d7 30/30, d9 29/30); 3 yenilgi; 3 HATA |
| zorK=2,0 | KALAN (akşam; ağır, mesai dışı) | KALAN |

Sonuç: 20 -> 17 yuva denge ölçüsünde fark yaratmadı (zafer sayısı aynı, kale canı dalgalanması gürültü düzeyinde; yeni düzende d5 sınırda 4/30). Not: bot her yuvayı doldurur (20/20, 17/17): "hiç seçilmeyen yuva" bu bot için bilgi vermez; yuva yararlılığı menzil ölçüsüyle (üstte) yapıldı. ESKİ HATA (düzenden bağımsız, her iki koşuda aynı): zorK=1,5'te HATA panelinde `Cannot read properties of undefined (reading 'texture')` (figurUstu/drawBars, d2/d6/d10): ayrı hata bulgusu, inceleyen/hata kolu bakmalı.
