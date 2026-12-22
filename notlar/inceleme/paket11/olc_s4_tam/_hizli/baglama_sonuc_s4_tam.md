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

- kol 1, uzun_w 1.72, kavis 112, giris [(12.0, 5.5)], kesisme 0, dugum 0, alan 76, avlu 4.0, yuva 2, yuva_sayi 12, toplam 4
- İhlaller: {'kavis': 1, 'alan': 1, 'yuva': 2} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 150 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 121 / 253 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 8.9% (yan şerit 157.4 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 8.5% (yan şerit 245.2 px) | >= -2% | TAMAM |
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

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 1 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)'}
