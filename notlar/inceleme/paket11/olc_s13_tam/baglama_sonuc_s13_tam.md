# Resim ölçüm raporu: s13_tam (harita_stage13_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita13_tam_v2.png`. Oyun içi bölüm 25.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s13_duzen.json.
- Reçete: OTOMATİK (kılavuz çevresinde ölçüm). Yol ölçümü {'medyan': 9.14, 'p90': 22.59, 'azami': 29.06, 'n': 50}, kapsama (ölçülen yol oranı) [0.55], zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].
- Sonuç: 1 yol (229 nokta), 12 yuva, ankraj (1880, 480). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1375, 663), b(703, 351), b(1387, 795), b(967, 315), b(1735, 711), b(1051, 675), b(1579, 483), b(1135, 411), b(1699, 843), b(1111, 867), b(739, 483), b(1615, 351)],
ankraj: b(1880, 480), castle: b(1880, 480)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 4.9%, merkez bant 4.1%, yan şeritler 8.0% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [100.3, 298.3], yol ucu [0.0, 269.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.4, kavis 145, giris [(5.8, 4.5)], kesisme 0, dugum 0, alan 86, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 133 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 96 / 216 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 18.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 18.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 20.6% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 20.6% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 77..517 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 32.4 / 30.1 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.09, 'plaka_medyan': 1.37, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 4.3, 'p90': 21.7, 'azami': 25.2, 'n': 219}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1375, 663) | (1375, 663) | +0 | +0 | 0 | tamam |
| 2 | (703, 351) | (703, 351) | +0 | +0 | 0 | tamam |
| 3 | (1387, 795) | (1387, 795) | +0 | +0 | 0 | tamam |
| 4 | (967, 315) | (967, 315) | +0 | +0 | 0 | tamam |
| 5 | (1735, 711) | (1735, 711) | +0 | +0 | 0 | tamam |
| 6 | (1051, 675) | (1051, 675) | +0 | +0 | 0 | tamam |
| 7 | (1579, 483) | (1579, 483) | +0 | +0 | 0 | tamam |
| 8 | (1135, 411) | (1135, 411) | +0 | +0 | 0 | tamam |
| 9 | (1699, 843) | (1699, 843) | +0 | +0 | 0 | tamam |
| 10 | (1111, 867) | (1111, 867) | +0 | +0 | 0 | tamam |
| 11 | (739, 483) | (739, 483) | +0 | +0 | 0 | tamam |
| 12 | (1615, 351) | (1615, 351) | +0 | +0 | 0 | tamam |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [264, 1134] | -126 | [[1, [703, 351], -94], [3, [967, 315], -126], [7, [1135, 411], -42], [11, [1615, 351], -94]] |
| 19,5:9 (844x390) | 0.811 | 12 | [264, 1134] | -46 | [[1, [703, 351], -17], [3, [967, 315], -46], [11, [1615, 351], -17]] |
| 16:9 (1280x720) | 0.703 | 12 | [264, 1134] | 89 | yok |
| 4:3 (1024x768) | 0.703 | 12 | [264, 1134] | 89 | yok |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 69, 'kale': 30, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 69, 'kale': 31, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 70, 'kale': 29, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 69, 'kale': 30, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s13_tam/ekran/olc_s13_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s13_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage13_tam | 1.51 | 1.43 | 0xbabab5 | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "32/32", "dalga": "12/12", "sure": 798, "kule": "12/12", "ilk": {"0": {"sn": 5.3, "dist": 217, "uz": 2833, "tur": "necromancer"}}, "yolUz": [2833], "kahraman": "velmora", "sv": 20, "yildiz": 3, "buyu": 67, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 544 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (63s)', '7 savas karesi': 'tamam (437s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (26s)'}
