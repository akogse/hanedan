# Resim ölçüm raporu: s2_tam (harita_stage2_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita02_tam_v3.png`. Oyun içi bölüm 2.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s2_duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s2_tam/recete_tam.json. 
- Sonuç: 1 yol (262 nokta), 12 yuva, ankraj (1880, 600). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1456, 442), b(623, 708), b(1066, 652), b(1488, 272), b(1675, 710), b(996, 369), b(1049, 806), b(1525, 583), b(1163, 251), b(1810, 834), b(1544, 50), b(747, 581)],
ankraj: b(1880, 600), castle: b(1880, 600)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 9.6%, merkez bant 9.1%, yan şeritler 11.8% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 720.6], yol ucu [0.0, 730.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.51, kavis 66, giris [(7.0, 4.8)], kesisme 0, dugum 0, alan 93, avlu 4.4, yuva 1, yuva_sayi 12, toplam 2
- İhlaller: {'kavis': 1, 'yuva': 1} -> toplam 2

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 155 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 97 / 276 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 197..637 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 39.0 / 38.6 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.12, 'plaka_medyan': 1.29, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 31.0, 'p90': 62.8, 'azami': 135.1, 'n': 252}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1447, 459) | (1456, 442) | +9 | -17 | 19 | AŞIYOR |
| 2 | (727, 711) | (623, 708) | -104 | -3 | 104 | AŞIYOR |
| 3 | (1063, 651) | (1066, 652) | +3 | +1 | 3 | tamam |
| 4 | (1483, 327) | (1488, 272) | +5 | -55 | 55 | AŞIYOR |
| 5 | (1615, 723) | (1675, 710) | +60 | -13 | 61 | AŞIYOR |
| 6 | (1051, 411) | (996, 369) | -55 | -42 | 69 | AŞIYOR |
| 7 | (1051, 783) | (1049, 806) | -2 | +23 | 23 | AŞIYOR |
| 8 | (1483, 591) | (1525, 583) | +42 | -8 | 43 | AŞIYOR |
| 9 | (1195, 303) | (1163, 251) | -32 | -52 | 61 | AŞIYOR |
| 10 | (1747, 831) | (1810, 834) | +63 | +3 | 63 | AŞIYOR |
| 11 | (1531, 99) | (1544, 50) | +13 | -49 | 51 | AŞIYOR |
| 12 | (811, 591) | (747, 581) | -64 | -10 | 65 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [190, 1060] | -331 | [[3, [1488, 272], -136], [5, [996, 369], -51], [8, [1163, 251], -155], [10, [1544, 50], -331]] |
| 19,5:9 (844x390) | 0.811 | 12 | [190, 1060] | -261 | [[3, [1488, 272], -81], [5, [996, 369], -2], [8, [1163, 251], -98], [10, [1544, 50], -261]] |
| 16:9 (1280x720) | 0.703 | 12 | [190, 1060] | -97 | [[10, [1544, 50], -97]] |
| 4:3 (1024x768) | 0.703 | 12 | [190, 1060] | -97 | [[10, [1544, 50], -97]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 13, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 13, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 13, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 13, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s2_tam/ekran/olc_s2_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s2_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage2_tam | 1.58 | 1.76 | 0xb6b0af | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "22/22", "dalga": "3/3", "sure": 56, "kule": "5/12", "ilk": {"0": {"sn": 6.6, "dist": 722, "uz": 3066, "tur": "wolf"}}, "yolUz": [3066], "kahraman": "velmora", "sv": 2, "yildiz": 1, "buyu": 0, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 328 sn. Adımlar: {'1 resimden': 'tamam (1s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (68s)', '7 savas karesi': 'tamam (218s)', '8 kale tint': 'tamam (17s)', '9 bot': 'tamam (20s)'}
