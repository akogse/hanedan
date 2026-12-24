# Resim ölçüm raporu: s4_donus (harita_stage4_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s4_donus/harita_s4_donus.png`. Oyun içi bölüm 8, dönüş seçimi {7: 3}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s4_donus/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s4_donus/recete_tam.json. 
- Sonuç: 2 yol (362 nokta), 12 yuva, ankraj (2046, 543). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(634, 285), b(1276, 245), b(1373, 114), b(1654, 123), b(1868, 187), b(1574, 365), b(1197, 412), b(1002, 538), b(1531, 532), b(1006, 690), b(1647, 675), b(1383, 772)],
ankraj: b(2046, 543), castle: b(2046, 543)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 4.5%, merkez bant 3.7%, yan şeritler 7.7% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [135.4, 0.0], yol ucu [130.5, 28.0], **kenara 28.0 px -> RED (yol başı resmin içinde bitiyor)**
- kol `alt`: kılavuz başı [0.0, 350.0], yol ucu [5.6, 353.0], **kenara 5.6 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.75, kavis 105, giris [(11.2, 5.6), (7.0, 3.0)], kesisme 0, dugum 0, alan 101, avlu 4.4, yuva 3, yuva_sayi 12, toplam 4
- İhlaller: {'kavis': 1, 'yuva': 3} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 152 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 114 / 259 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1995..2435 y 140..580 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 12.8 / 9.8 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.09, 'plaka_medyan': 1.35, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 16.3, 'p90': 38.2, 'azami': 62.9, 'n': 342}
- Ankraj kayması: 1.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (631, 318) | (634, 285) | +3 | -33 | 33 | AŞIYOR |
| 2 | (1278, 281) | (1276, 245) | -2 | -36 | 36 | AŞIYOR |
| 3 | (1377, 149) | (1373, 114) | -4 | -35 | 35 | AŞIYOR |
| 4 | (1643, 153) | (1654, 123) | +11 | -30 | 32 | AŞIYOR |
| 5 | (1872, 219) | (1868, 187) | -4 | -32 | 32 | AŞIYOR |
| 6 | (1574, 399) | (1574, 365) | +0 | -34 | 34 | AŞIYOR |
| 7 | (1203, 446) | (1197, 412) | -6 | -34 | 35 | AŞIYOR |
| 8 | (1006, 575) | (1002, 538) | -4 | -37 | 37 | AŞIYOR |
| 9 | (1535, 567) | (1531, 532) | -4 | -35 | 35 | AŞIYOR |
| 10 | (983, 725) | (1006, 690) | +23 | -35 | 42 | AŞIYOR |
| 11 | (1649, 712) | (1647, 675) | -2 | -37 | 37 | AŞIYOR |
| 12 | (1356, 806) | (1383, 772) | +27 | -34 | 43 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage4_donus | 0.93 | 0.99 | 0xf6ffd9 | 0.91 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 19 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (16s)'}
