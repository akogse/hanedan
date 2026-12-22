# Resim ölçüm raporu: s14_tam (harita_stage14_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s14_tam/harita14_tam.png`. Oyun içi bölüm 26.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s14_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s14_tam/recete_tam.json. 
- Sonuç: 1 yol (370 nokta), 12 yuva, ankraj (1718, 858). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(186, -42), b(931, 15), b(604, 108), b(237, 187), b(957, 226), b(616, 281), b(243, 418), b(978, 425), b(616, 538), b(1593, 532), b(1310, 615), b(1032, 662)],
ankraj: b(1718, 858), castle: b(1718, 858)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.7%, merkez bant 0.6%, yan şeritler 1.5% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [124.6, 0.0], yol ucu [0.0, 36.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 2.15, kavis 112, giris [(1.4, 6.9)], kesisme 0, dugum 0, alan 76, avlu 4.4, yuva 1, yuva_sayi 12, toplam 4
- İhlaller: {'giris': 1, 'kavis': 1, 'alan': 1, 'yuva': 1} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 173 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 91 / 292 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 9.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 9.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 12.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 12.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1667..2107 y 455..895 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | [10] | yok | İHLAL |
| ankraj-yol uzaklığı / yol bitişi (birim) | 29.4 / 27.2 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.56, 'plaka_medyan': 2.02, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 25.9, 'p90': 40.4, 'azami': 61.7, 'n': 360}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (185, -4) | (186, -42) | +1 | -38 | 38 | AŞIYOR |
| 2 | (931, 46) | (931, 15) | +0 | -31 | 31 | AŞIYOR |
| 3 | (593, 140) | (604, 108) | +11 | -32 | 34 | AŞIYOR |
| 4 | (222, 221) | (237, 187) | +15 | -34 | 37 | AŞIYOR |
| 5 | (959, 262) | (957, 226) | -2 | -36 | 36 | AŞIYOR |
| 6 | (603, 309) | (616, 281) | +13 | -28 | 31 | AŞIYOR |
| 7 | (241, 449) | (243, 418) | +2 | -31 | 31 | AŞIYOR |
| 8 | (968, 453) | (978, 425) | +10 | -28 | 30 | AŞIYOR |
| 9 | (603, 571) | (616, 538) | +13 | -33 | 35 | AŞIYOR |
| 10 | (1568, 567) | (1593, 532) | +25 | -35 | 43 | AŞIYOR |
| 11 | (1310, 642) | (1310, 615) | +0 | -27 | 27 | AŞIYOR |
| 12 | (1034, 689) | (1032, 662) | -2 | -27 | 27 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [260, 1180] | -437 | [[0, [186, -42], -437], [1, [931, 15], -387], [2, [604, 108], -305], [3, [237, 187], -236], [4, [957, 226], -202], [5, [616, 281], -154], [6, [243, 418], -34], [7, [978, 425], -28]] |
| 19,5:9 (844x390) | 0.811 | 12 | [260, 1180] | -334 | [[0, [186, -42], -334], [1, [931, 15], -288], [2, [604, 108], -213], [3, [237, 187], -149], [4, [957, 226], -117], [5, [616, 281], -72]] |
| 16:9 (1280x720) | 0.703 | 12 | [260, 1180] | -160 | [[0, [186, -42], -160], [1, [931, 15], -120], [2, [604, 108], -55]] |
| 4:3 (1024x768) | 0.703 | 12 | [260, 1180] | -160 | [[0, [186, -42], -160], [1, [931, 15], -120], [2, [604, 108], -55]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- Kareler: `notlar/inceleme/paket11/olc_s14_tam/ekran/olc_s14_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s14_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage14_tam | 0.87 | 0.96 | 0xd2e1ff | 0.76 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "32/32", "dalga": "13/13", "sure": 1689, "kule": "12/12", "ilk": {"0": {"sn": 4.5, "dist": 189, "uz": 4296, "tur": "runeGuard"}}, "yolUz": [4296], "kahraman": "velmora", "sv": 20, "yildiz": 3, "buyu": 141, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 234 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (64s)', '7 savas karesi': 'tamam (108s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (42s)'}
