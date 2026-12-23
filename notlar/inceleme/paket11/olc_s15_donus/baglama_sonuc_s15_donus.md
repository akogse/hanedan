# Resim ölçüm raporu: s15_donus (harita_stage15_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s15d_donus/harita15_donus.png`. Oyun içi bölüm 29.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s15d_donus/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s15d_donus/recete_tam.json. 
- Sonuç: 2 yol (530 nokta), 9 yuva, ankraj (2093, 399). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(794, -177), b(1111, -177), b(1405, -167), b(1696, -45), b(1776, 140), b(591, 281), b(1038, 401), b(1360, 416), b(1668, 375)],
ankraj: b(2093, 399), castle: b(2093, 399)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 4.0%, merkez bant 2.8%, yan şeritler 8.7% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 189.0], yol ucu [0.0, 205.0], **kenara 0.0 px -> TAMAM**
- kol `alt`: kılavuz başı [933.0, 1039.0], yol ucu [829.0, 1021.0], **kenara 2.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 2.32, kavis 53, giris [(8.2, 7.4), (9.4, 3.0)], kesisme 0, dugum 0, alan 103, avlu 4.4, yuva 3, yuva_sayi 9, toplam 4
- İhlaller: {'kavis': 1, 'yuva': 3} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 9 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 202 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 98 / 169 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 11.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 11.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 13.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 13.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 2042..2482 y -3..436 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 19.9 / 13.9 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.23, 'plaka_medyan': 1.61, 'plaka_3_alti': 9, 'n': 9}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 4.0, 'p90': 15.6, 'azami': 21.5, 'n': 510}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (794, -149) | (794, -177) | +0 | -28 | 28 | AŞIYOR |
| 2 | (1111, -149) | (1111, -177) | +0 | -28 | 28 | AŞIYOR |
| 3 | (1407, -136) | (1405, -167) | -2 | -31 | 31 | AŞIYOR |
| 4 | (1698, -16) | (1696, -45) | -2 | -29 | 29 | AŞIYOR |
| 5 | (1775, 170) | (1776, 140) | +1 | -30 | 30 | AŞIYOR |
| 6 | (591, 311) | (591, 281) | +0 | -30 | 30 | AŞIYOR |
| 7 | (1038, 432) | (1038, 401) | +0 | -31 | 31 | AŞIYOR |
| 8 | (1362, 446) | (1360, 416) | -2 | -30 | 30 | AŞIYOR |
| 9 | (1668, 402) | (1668, 375) | +0 | -27 | 27 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage15_tam_boyali | 1.19 | 1.31 | 0xeeeecc | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 17 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (15s)'}
