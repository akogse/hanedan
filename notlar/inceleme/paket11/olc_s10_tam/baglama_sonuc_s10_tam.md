# Resim ölçüm raporu: s10_tam (harita_stage10_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita10_tam_v2.png`. Oyun içi bölüm 18.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s10_duzen.json.
- Reçete: OTOMATİK (kılavuz çevresinde ölçüm). Yol ölçümü {'medyan': 11.72, 'p90': 21.75, 'azami': 28.59, 'n': 55}, kapsama (ölçülen yol oranı) [0.61], zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].
- Sonuç: 1 yol (227 nokta), 12 yuva, ankraj (1880, 640). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1131, 479), b(1587, 575), b(639, 539), b(1107, 347), b(843, 683), b(1383, 731), b(927, 563), b(1347, 227), b(1299, 611), b(759, 347), b(1491, 431), b(963, 155)],
ankraj: b(1880, 640), castle: b(1880, 640)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 7.1%, merkez bant 5.7%, yan şeritler 12.9% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [100.1, 445.1], yol ucu [0.0, 399.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.4, kavis 125, giris [(7.7, 4.5)], kesisme 0, dugum 0, alan 86, avlu 4.4, yuva 0, yuva_sayi 12, toplam 1
- İhlaller: {'uzunluk': 1} -> toplam 1

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 134 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 100 / 214 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.8% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 237..677 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 23.3 / 18.9 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.57, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 3.2, 'p90': 13.1, 'azami': 18.0, 'n': 217}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1131, 479) | (1131, 479) | +0 | +0 | 0 | tamam |
| 2 | (1587, 575) | (1587, 575) | +0 | +0 | 0 | tamam |
| 3 | (639, 539) | (639, 539) | +0 | +0 | 0 | tamam |
| 4 | (1107, 347) | (1107, 347) | +0 | +0 | 0 | tamam |
| 5 | (843, 683) | (843, 683) | +0 | +0 | 0 | tamam |
| 6 | (1383, 731) | (1383, 731) | +0 | +0 | 0 | tamam |
| 7 | (927, 563) | (927, 563) | +0 | +0 | 0 | tamam |
| 8 | (1347, 227) | (1347, 227) | +0 | +0 | 0 | tamam |
| 9 | (1299, 611) | (1299, 611) | +0 | +0 | 0 | tamam |
| 10 | (759, 347) | (759, 347) | +0 | +0 | 0 | tamam |
| 11 | (1491, 431) | (1491, 431) | +0 | +0 | 0 | tamam |
| 12 | (963, 155) | (963, 155) | +0 | +0 | 0 | tamam |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [95, 1049] | -185 | [[3, [1107, 347], -17], [7, [1347, 227], -122], [9, [759, 347], -17], [11, [963, 155], -185]] |
| 19,5:9 (844x390) | 0.811 | 12 | [95, 1049] | -149 | [[7, [1347, 227], -90], [11, [963, 155], -149]] |
| 16:9 (1280x720) | 0.703 | 12 | [95, 1049] | -23 | [[11, [963, 155], -23]] |
| 4:3 (1024x768) | 0.703 | 12 | [95, 1049] | -23 | [[11, [963, 155], -23]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 23, 'kale': 29, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 24, 'kale': 31, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 20, 'kale': 29, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 21, 'kale': 29, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s10_tam/ekran/olc_s10_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s10_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage10_tam | 1.39 | 1.37 | 0xd7c7b3 | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "22/28", "dalga": "9/9", "sure": 516, "kule": "12/12", "ilk": {"0": {"sn": 10.1, "dist": 909, "uz": 2838, "tur": "fireImp"}}, "yolUz": [2838], "kahraman": "velmora", "sv": 18, "yildiz": 2, "buyu": 40, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 469 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (62s)', '7 savas karesi': 'tamam (368s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (20s)'}
