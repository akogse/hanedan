# Resim ölçüm raporu: s4_tam (harita_stage4_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita04_tam.png`. Oyun içi bölüm 6.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s4_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s4_tam/recete_tam.json. 
- Sonuç: 1 yol (297 nokta), 12 yuva, ankraj (1880, 560). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1533, 530), b(1199, 412), b(1006, 688), b(638, 283), b(1576, 363), b(1647, 673), b(1000, 538), b(1868, 187), b(1656, 123), b(1383, 772), b(1278, 245), b(1375, 114)],
ankraj: b(1880, 560), castle: b(1880, 560)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.6%, merkez bant 0.4%, yan şeritler 1.1% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [160.2, 0.0], yol ucu [149.7, 40.5], **kenara 40.5 px -> RED (yol başı resmin içinde bitiyor)**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.72, kavis 112, giris [(12.0, 5.5)], kesisme 0, dugum 0, alan 83, avlu 4.4, yuva 2, yuva_sayi 12, toplam 4
- İhlaller: {'kavis': 1, 'alan': 1, 'yuva': 2} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 150 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 121 / 253 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 157..597 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | [8] | yok | İHLAL |
| ankraj-yol uzaklığı / yol bitişi (birim) | 27.5 / 27.3 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.43, 'plaka_medyan': 1.83, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 67.8, 'p90': 173.1, 'azami': 187.6, 'n': 287}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1503, 515) | (1533, 530) | +30 | +15 | 34 | AŞIYOR |
| 2 | (1059, 527) | (1199, 412) | +140 | -115 | 181 | AŞIYOR |
| 3 | (1059, 659) | (1006, 688) | -53 | +29 | 60 | AŞIYOR |
| 4 | (711, 311) | (638, 283) | -73 | -28 | 78 | AŞIYOR |
| 5 | (1527, 383) | (1576, 363) | +49 | -20 | 53 | AŞIYOR |
| 6 | (1587, 635) | (1647, 673) | +60 | +38 | 71 | AŞIYOR |
| 7 | (891, 419) | (1000, 538) | +109 | +119 | 161 | AŞIYOR |
| 8 | (1215, 419) | (1868, 187) | +653 | -232 | 693 | AŞIYOR |
| 9 | (1587, 167) | (1656, 123) | +69 | -44 | 82 | AŞIYOR |
| 10 | (1359, 719) | (1383, 772) | +24 | +53 | 58 | AŞIYOR |
| 11 | (1287, 287) | (1278, 245) | -9 | -42 | 43 | AŞIYOR |
| 12 | (1335, 155) | (1375, 114) | +40 | -41 | 57 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [206, 1076] | -289 | [[1, [1199, 412], -28], [3, [638, 283], -141], [4, [1576, 363], -71], [7, [1868, 187], -225], [8, [1656, 123], -281], [10, [1278, 245], -174], [11, [1375, 114], -289]] |
| 19,5:9 (844x390) | 0.811 | 12 | [206, 1076] | -209 | [[3, [638, 283], -72], [4, [1576, 363], -7], [7, [1868, 187], -150], [8, [1656, 123], -202], [10, [1278, 245], -103], [11, [1375, 114], -209]] |
| 16:9 (1280x720) | 0.703 | 12 | [206, 1076] | -52 | [[7, [1868, 187], -1], [8, [1656, 123], -46], [11, [1375, 114], -52]] |
| 4:3 (1024x768) | 0.703 | 12 | [206, 1076] | -52 | [[7, [1868, 187], -1], [8, [1656, 123], -46], [11, [1375, 114], -52]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 18, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 18, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 18, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 18, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s4_tam/ekran/olc_s4_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s4_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage4_tam | 0.82 | 0.94 | 0xf3ffec | 0.81 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "28/28", "dalga": "6/6", "sure": 179, "kule": "12/12", "ilk": {"0": {"sn": 9.3, "dist": 381, "uz": 3460, "tur": "armoredBandit"}}, "yolUz": [3460], "kahraman": "velmora", "sv": 7, "yildiz": 1, "buyu": 6, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 340 sn. Adımlar: {'1 resimden': 'tamam (1s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (69s)', '7 savas karesi': 'tamam (229s)', '8 kale tint': 'tamam (17s)', '9 bot': 'tamam (18s)'}
