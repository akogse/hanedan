# Resim ölçüm raporu: s4_tam (harita_stage4_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita04_tam.png`. Oyun içi bölüm 6.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: TABLO (şimdiki yol/yuva).
- Reçete: OTOMATİK (kılavuz çevresinde ölçüm). Yol ölçümü {'medyan': 11.72, 'p90': 24.94, 'azami': 28.59, 'n': 79}, kapsama (ölçülen yol oranı) [0.51, 0.51], zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17].
- Sonuç: 2 yol (389 nokta), 17 yuva, ankraj (1845, 418). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(90, 554), b(258, 674), b(318, 326), b(534, 662), b(606, 890), b(678, 410), b(834, 842), b(882, 494), b(966, 338), b(1002, 722), b(1146, 470), b(1194, 842), b(1314, 338), b(1518, 422), b(1530, 662), b(1710, 782), b(1962, 722)],
ankraj: b(1845, 418), castle: b(1845, 418)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.6%, merkez bant 0.4%, yan şeritler 1.1% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [105.6, 464.3], yol ucu [421.2, 500.2], **kenara 421.2 px -> RED (yol başı resmin içinde bitiyor)**
- kol `k1`: kılavuz başı [105.7, 696.0], yol ucu [419.1, 645.7], **kenara 377.3 px -> RED (yol başı resmin içinde bitiyor)**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.2, kavis 37, giris [(0.0, 3.8), (0.5, 3.8)], kesisme 1, dugum 0, alan 89, avlu 5.0, yuva 4, yuva_sayi 17, toplam 9
- İhlaller: {'giris': 2, 'uzunluk': 1, 'kavis': 1, 'kesisme': 1, 'yuva': 4} -> toplam 9

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 17 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 177 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 84 / 280 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 6.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 6.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 9.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 9.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1790..2260 y -12..457 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 3.5 / 255.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.48, 'plaka_medyan': 2.22, 'plaka_3_alti': 17, 'n': 17}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 5.6, 'p90': 10.7, 'azami': 12.6, 'n': 369}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (90, 554) | (90, 554) | +0 | +0 | 0 | tamam |
| 2 | (258, 674) | (258, 674) | +0 | +0 | 0 | tamam |
| 3 | (318, 326) | (318, 326) | +0 | +0 | 0 | tamam |
| 4 | (534, 662) | (534, 662) | +0 | +0 | 0 | tamam |
| 5 | (606, 890) | (606, 890) | +0 | +0 | 0 | tamam |
| 6 | (678, 410) | (678, 410) | +0 | +0 | 0 | tamam |
| 7 | (834, 842) | (834, 842) | +0 | +0 | 0 | tamam |
| 8 | (882, 494) | (882, 494) | +0 | +0 | 0 | tamam |
| 9 | (966, 338) | (966, 338) | +0 | +0 | 0 | tamam |
| 10 | (1002, 722) | (1002, 722) | +0 | +0 | 0 | tamam |
| 11 | (1146, 470) | (1146, 470) | +0 | +0 | 0 | tamam |
| 12 | (1194, 842) | (1194, 842) | +0 | +0 | 0 | tamam |
| 13 | (1314, 338) | (1314, 338) | +0 | +0 | 0 | tamam |
| 14 | (1518, 422) | (1518, 422) | +0 | +0 | 0 | tamam |
| 15 | (1530, 662) | (1530, 662) | +0 | +0 | 0 | tamam |
| 16 | (1710, 782) | (1710, 782) | +0 | +0 | 0 | tamam |
| 17 | (1962, 722) | (1962, 722) | +0 | +0 | 0 | tamam |

(Kılavuz = TABLO şimdiki verisi; yeni krokinin duzen.json'u verilmedi: `--duzen` ile verirseniz tablo gerçek kroki farkını gösterir.)

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 17 | [206, 1076] | -103 | [[2, [318, 326], -103], [5, [678, 410], -30], [8, [966, 338], -93], [12, [1314, 338], -93], [13, [1518, 422], -19]] |
| 19,5:9 (844x390) | 0.811 | 17 | [206, 1076] | -37 | [[2, [318, 326], -37], [8, [966, 338], -28], [12, [1314, 338], -28]] |
| 16:9 (1280x720) | 0.703 | 17 | [206, 1076] | 97 | yok |
| 4:3 (1024x768) | 0.703 | 17 | [206, 1076] | 97 | yok |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 17}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 17}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 10, 'kale': 27, 'kule': 17}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 12, 'kale': 27, 'kule': 17}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s4_tam/ekran/olc_s4_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s4_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage4_tam | 0.82 | 0.94 | 0xf7ffec | 0.81 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "28/28", "dalga": "6/6", "sure": 173, "kule": "17/17", "ilk": {"0": {"sn": 10.3, "dist": 414, "uz": 2156, "tur": "armoredBandit"}, "1": {"sn": 13.4, "dist": 528, "uz": 2174, "tur": "armoredBandit"}}, "yolUz": [2156, 2174], "kahraman": "
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 312 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (62s)', '7 savas karesi': 'tamam (218s)', '8 kale tint': 'tamam (14s)', '9 bot': 'tamam (14s)'}
