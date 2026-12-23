# Resim ölçüm raporu: s6_donus (harita_stage6_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s6d_donus/harita06_donus.png`. Oyun içi bölüm 12, dönüş seçimi {11: 5}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s6d_donus/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s6d_donus/recete_tam.json. 
- Sonuç: 2 yol (617 nokta), 10 yuva, ankraj (2193, 631). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(753, -68), b(1542, -100), b(1677, 24), b(657, 193), b(963, 187), b(494, 332), b(415, 504), b(1004, 598), b(1564, 622), b(1782, 898)],
ankraj: b(2193, 631), castle: b(2193, 631)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 2.2%, merkez bant 2.6%, yan şeritler 0.6% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 242.0], yol ucu [10.0, 242.2], **kenara 10.0 px -> RED (yol başı resmin içinde bitiyor)**
- kol `alt`: kılavuz başı [0.0, 1004.0], yol ucu [0.0, 909.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 2.21, kavis 75, giris [(6.6, 7.1), (13.7, 4.5)], kesisme 0, dugum 0, alan 99, avlu 4.0, yuva 5, yuva_sayi 10, toplam 7
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 5} -> toplam 7

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 10 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 183 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 121 / 436 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 9.5% (yan şerit 27.2 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.7% (yan şerit 100.0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 7.8% (yan şerit 253.2 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 7.8% (yan şerit 300.0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 2142..2582 y 228..668 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 15.7 / 14.4 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.23, 'plaka_medyan': 1.5, 'plaka_3_alti': 10, 'n': 10}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 6.4, 'p90': 13.5, 'azami': 26.0, 'n': 597}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (753, -38) | (753, -68) | +0 | -30 | 30 | AŞIYOR |
| 2 | (1544, -70) | (1542, -100) | -2 | -30 | 30 | AŞIYOR |
| 3 | (1679, 56) | (1677, 24) | -2 | -32 | 32 | AŞIYOR |
| 4 | (659, 224) | (657, 193) | -2 | -31 | 31 | AŞIYOR |
| 5 | (966, 217) | (963, 187) | -3 | -30 | 30 | AŞIYOR |
| 6 | (496, 363) | (494, 332) | -2 | -31 | 31 | AŞIYOR |
| 7 | (417, 536) | (415, 504) | -2 | -32 | 32 | AŞIYOR |
| 8 | (1004, 629) | (1004, 598) | +0 | -31 | 31 | AŞIYOR |
| 9 | (1565, 654) | (1564, 622) | -1 | -32 | 32 | AŞIYOR |
| 10 | (1778, 927) | (1782, 898) | +4 | -29 | 29 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage6_donus_boyali | 1.38 | 1.32 | 0xc8cccd | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 16 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
