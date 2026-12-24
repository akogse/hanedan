# Resim ölçüm raporu: s7_tam (harita_stage7_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s7_tam/harita7_tam.png`. Oyun içi bölüm 13.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s7_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s7_tam/recete_tam.json. 
- Sonuç: 1 yol (550 nokta), 11 yuva, ankraj (87, 365). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1291, -92), b(1574, -94), b(1041, -15), b(858, 120), b(1092, 333), b(1480, 272), b(286, 476), b(634, 542), b(800, 768), b(1105, 873), b(1523, 881)],
ankraj: b(87, 365), castle: b(87, 365)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 2.9%, merkez bant 3.2%, yan şeritler 1.8% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 767.2], yol ucu [0.0, 800.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 3.21, kavis 64, giris [(10.0, 10.3)], kesisme 0, dugum 0, alan 113, avlu 4.4, yuva 7, yuva_sayi 11, toplam 9
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 7} -> toplam 9

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 11 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 227 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 96 / 272 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.8% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 36..476 y -37..402 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 25.4 / 25.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.19, 'plaka_3_alti': 11, 'n': 11}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 13.2, 'p90': 58.9, 'azami': 78.3, 'n': 540}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1295, -61) | (1291, -92) | -4 | -31 | 31 | AŞIYOR |
| 2 | (1578, -63) | (1574, -94) | -4 | -31 | 31 | AŞIYOR |
| 3 | (1045, 14) | (1041, -15) | -4 | -29 | 29 | AŞIYOR |
| 4 | (860, 149) | (858, 120) | -2 | -29 | 29 | AŞIYOR |
| 5 | (1096, 365) | (1092, 333) | -4 | -32 | 32 | AŞIYOR |
| 6 | (1484, 303) | (1480, 272) | -4 | -31 | 31 | AŞIYOR |
| 7 | (288, 509) | (286, 476) | -2 | -33 | 33 | AŞIYOR |
| 8 | (636, 575) | (634, 542) | -2 | -33 | 33 | AŞIYOR |
| 9 | (801, 798) | (800, 768) | -1 | -30 | 30 | AŞIYOR |
| 10 | (1109, 905) | (1105, 873) | -4 | -32 | 32 | AŞIYOR |
| 11 | (1527, 911) | (1523, 881) | -4 | -30 | 30 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage7_tam | 1.2 | 1.28 | 0xf9e4da | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 17 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
