# Resim ölçüm raporu: s16_tam (harita_stage16_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s16_tam/harita16_tam.png`. Oyun içi bölüm 30.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s16_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s16_tam/recete_tam.json. 
- Sonuç: 1 yol (313 nokta), 12 yuva, ankraj (2093, 652). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(591, -81), b(353, 101), b(1383, 43), b(1128, 123), b(1894, 136), b(1234, 264), b(1281, 420), b(1701, 549), b(246, 423), b(539, 738), b(955, 736), b(1364, 695)],
ankraj: b(2093, 652), castle: b(2093, 652)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 14.7%, merkez bant 14.9%, yan şeritler 14.1% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 961.7], yol ucu [0.0, 963.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.82, kavis 108, giris [(7.8, 5.8)], kesisme 0, dugum 0, alan 102, avlu 4.4, yuva 2, yuva_sayi 12, toplam 3
- İhlaller: {'kavis': 1, 'yuva': 2} -> toplam 3

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 163 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 90 / 545 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 2042..2482 y 249..689 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 29.3 / 25.5 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.1, 'plaka_medyan': 1.24, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 25.6, 'p90': 55.9, 'azami': 72.8, 'n': 303}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (593, -48) | (591, -81) | -2 | -33 | 33 | AŞIYOR |
| 2 | (340, 125) | (353, 101) | +13 | -24 | 27 | AŞIYOR |
| 3 | (1386, 65) | (1383, 43) | -3 | -22 | 22 | AŞIYOR |
| 4 | (1141, 153) | (1128, 123) | -13 | -30 | 33 | AŞIYOR |
| 5 | (1887, 172) | (1894, 136) | +7 | -36 | 37 | AŞIYOR |
| 6 | (1231, 305) | (1234, 264) | +3 | -41 | 41 | AŞIYOR |
| 7 | (1278, 449) | (1281, 420) | +3 | -29 | 29 | AŞIYOR |
| 8 | (1700, 577) | (1701, 549) | +1 | -28 | 28 | AŞIYOR |
| 9 | (203, 449) | (246, 423) | +43 | -26 | 50 | AŞIYOR |
| 10 | (509, 768) | (539, 738) | +30 | -30 | 42 | AŞIYOR |
| 11 | (953, 768) | (955, 736) | +2 | -32 | 32 | AŞIYOR |
| 12 | (1362, 731) | (1364, 695) | +2 | -36 | 36 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [212, 1242] | -472 | [[0, [591, -81], -472], [1, [353, 101], -313], [2, [1383, 43], -364], [3, [1128, 123], -294], [4, [1894, 136], -282], [5, [1234, 264], -170], [6, [1281, 420], -34], [8, [246, 423], -31]] |
| 19,5:9 (844x390) | 0.811 | 12 | [212, 1242] | -368 | [[0, [591, -81], -368], [1, [353, 101], -220], [2, [1383, 43], -267], [3, [1128, 123], -202], [4, [1894, 136], -191], [5, [1234, 264], -88]] |
| 16:9 (1280x720) | 0.703 | 12 | [212, 1242] | -189 | [[0, [591, -81], -189], [1, [353, 101], -61], [2, [1383, 43], -102], [3, [1128, 123], -46], [4, [1894, 136], -36]] |
| 4:3 (1024x768) | 0.703 | 12 | [212, 1242] | -189 | [[0, [591, -81], -189], [1, [353, 101], -61], [2, [1383, 43], -102], [3, [1128, 123], -46], [4, [1894, 136], -36]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 22, 'kale': 31, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 22, 'kale': 31, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 22, 'kale': 31, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 22, 'kale': 31, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s16_tam/ekran/olc_s16_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s16_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage16_tam | 1.45 | 1.45 | 0xceb9fa | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "34/34", "dalga": "15/15", "sure": 2295, "kule": "12/12", "ilk": {"0": {"sn": 9.5, "dist": 266, "uz": 3657, "tur": "boneGiant"}}, "yolUz": [3657], "kahraman": "velmora", "sv": 20, "yildiz": 3, "buyu": 187, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 575 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (67s)', '7 savas karesi': 'tamam (411s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (77s)'}
