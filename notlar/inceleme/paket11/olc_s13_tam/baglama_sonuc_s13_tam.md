# Resim ölçüm raporu: s13_tam (harita_stage13_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita13_tam_v2.png`. Oyun içi bölüm 25.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s13_duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s13_tam/recete_tam.json. 
- Sonuç: 1 yol (272 nokta), 12 yuva, ankraj (1880, 480). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1347, 680), b(509, 249), b(1353, 834), b(865, 307), b(1776, 705), b(940, 652), b(1568, 442), b(1030, 412), b(1748, 886), b(983, 885), b(541, 410), b(1666, 316)],
ankraj: b(1880, 480), castle: b(1880, 480)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 4.9%, merkez bant 4.1%, yan şeritler 8.0% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 256.8], yol ucu [21.9, 259.8], **kenara 21.9 px -> RED (yol başı resmin içinde bitiyor)**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.58, kavis 121, giris [(5.2, 5.0)], kesisme 0, dugum 0, alan 93, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 154 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 116 / 213 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 18.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 18.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 20.6% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 20.6% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 77..517 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 36.5 / 35.4 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.1, 'plaka_medyan': 1.17, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 54.0, 'p90': 119.3, 'azami': 159.2, 'n': 262}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1375, 663) | (1347, 680) | -28 | +17 | 33 | AŞIYOR |
| 2 | (703, 351) | (509, 249) | -194 | -102 | 219 | AŞIYOR |
| 3 | (1387, 795) | (1353, 834) | -34 | +39 | 52 | AŞIYOR |
| 4 | (967, 315) | (865, 307) | -102 | -8 | 102 | AŞIYOR |
| 5 | (1735, 711) | (1776, 705) | +41 | -6 | 41 | AŞIYOR |
| 6 | (1051, 675) | (940, 652) | -111 | -23 | 113 | AŞIYOR |
| 7 | (1579, 483) | (1568, 442) | -11 | -41 | 42 | AŞIYOR |
| 8 | (1135, 411) | (1030, 412) | -105 | +1 | 105 | AŞIYOR |
| 9 | (1699, 843) | (1748, 886) | +49 | +43 | 65 | AŞIYOR |
| 10 | (1111, 867) | (983, 885) | -128 | +18 | 129 | AŞIYOR |
| 11 | (739, 483) | (541, 410) | -198 | -73 | 211 | AŞIYOR |
| 12 | (1615, 351) | (1666, 316) | +51 | -35 | 62 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [264, 1134] | -184 | [[1, [509, 249], -184], [3, [865, 307], -133], [6, [1568, 442], -15], [7, [1030, 412], -41], [10, [541, 410], -43], [11, [1666, 316], -125]] |
| 19,5:9 (844x390) | 0.811 | 12 | [264, 1134] | -100 | [[1, [509, 249], -100], [3, [865, 307], -53], [11, [1666, 316], -45]] |
| 16:9 (1280x720) | 0.703 | 12 | [264, 1134] | 43 | yok |
| 4:3 (1024x768) | 0.703 | 12 | [264, 1134] | 43 | yok |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 73, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 70, 'kale': 30, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 72, 'kale': 31, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 73, 'kale': 29, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s13_tam/ekran/olc_s13_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s13_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage13_tam | 1.51 | 1.43 | 0xbabab5 | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "32/32", "dalga": "12/12", "sure": 785, "kule": "12/12", "ilk": {"0": {"sn": 9.9, "dist": 614, "uz": 3173, "tur": "ghost"}}, "yolUz": [3173], "kahraman": "velmora", "sv": 20, "yildiz": 3, "buyu": 66, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 549 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (65s)', '7 savas karesi': 'tamam (438s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (27s)'}
