# Resim ölçüm raporu: s10_tam (harita_stage10_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita10_tam_v2.png`. Oyun içi bölüm 18.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s10_duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s10_tam/recete_tam.json. 
- Sonuç: 1 yol (261 nokta), 12 yuva, ankraj (1880, 640). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1124, 397), b(1628, 493), b(544, 465), b(1071, 266), b(788, 654), b(1433, 712), b(903, 491), b(1338, 125), b(1296, 575), b(680, 270), b(1488, 337), b(910, 67)],
ankraj: b(1880, 640), castle: b(1880, 640)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 7.1%, merkez bant 5.7%, yan şeritler 12.9% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 389.5], yol ucu [0.0, 403.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.52, kavis 128, giris [(8.4, 4.8)], kesisme 0, dugum 0, alan 94, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 141 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 96 / 193 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 237..677 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 28.5 / 26.4 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.15, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 46.4, 'p90': 106.5, 'azami': 162.1, 'n': 251}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1131, 479) | (1124, 397) | -7 | -82 | 82 | AŞIYOR |
| 2 | (1587, 575) | (1628, 493) | +41 | -82 | 92 | AŞIYOR |
| 3 | (639, 539) | (544, 465) | -95 | -74 | 120 | AŞIYOR |
| 4 | (1107, 347) | (1071, 266) | -36 | -81 | 89 | AŞIYOR |
| 5 | (843, 683) | (788, 654) | -55 | -29 | 62 | AŞIYOR |
| 6 | (1383, 731) | (1433, 712) | +50 | -19 | 53 | AŞIYOR |
| 7 | (927, 563) | (903, 491) | -24 | -72 | 76 | AŞIYOR |
| 8 | (1347, 227) | (1338, 125) | -9 | -102 | 102 | AŞIYOR |
| 9 | (1299, 611) | (1296, 575) | -3 | -36 | 36 | AŞIYOR |
| 10 | (759, 347) | (680, 270) | -79 | -77 | 110 | AŞIYOR |
| 11 | (1491, 431) | (1488, 337) | -3 | -94 | 94 | AŞIYOR |
| 12 | (963, 155) | (910, 67) | -53 | -88 | 103 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [95, 1049] | -262 | [[3, [1071, 266], -88], [7, [1338, 125], -211], [9, [680, 270], -84], [10, [1488, 337], -26], [11, [910, 67], -262]] |
| 19,5:9 (844x390) | 0.811 | 12 | [95, 1049] | -220 | [[3, [1071, 266], -58], [7, [1338, 125], -173], [9, [680, 270], -55], [10, [1488, 337], -1], [11, [910, 67], -220]] |
| 16:9 (1280x720) | 0.703 | 12 | [95, 1049] | -85 | [[7, [1338, 125], -44], [11, [910, 67], -85]] |
| 4:3 (1024x768) | 0.703 | 12 | [95, 1049] | -85 | [[7, [1338, 125], -44], [11, [910, 67], -85]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 30, 'kale': 29, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 30, 'kale': 31, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 28, 'kale': 31, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 26, 'kale': 31, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s10_tam/ekran/olc_s10_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s10_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage10_tam | 1.39 | 1.37 | 0xd7c7b3 | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "20/28", "dalga": "9/9", "sure": 527, "kule": "12/12", "ilk": {"0": {"sn": 12.1, "dist": 1071, "uz": 3069, "tur": "fireImp"}}, "yolUz": [3069], "kahraman": "velmora", "sv": 18, "yildiz": 2, "buyu": 40, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 478 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (64s)', '7 savas karesi': 'tamam (374s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (21s)'}
