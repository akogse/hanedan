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

- kol 1, uzun_w 1.51, kavis 66, giris [(7.0, 4.8)], kesisme 0, dugum 0, alan 86, avlu 4.0, yuva 1, yuva_sayi 12, toplam 2
- İhlaller: {'kavis': 1, 'yuva': 1} -> toplam 2

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 155 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 97 / 276 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 8.7% (yan şerit 181.2 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 8.4% (yan şerit 272.2 px) | >= -2% | TAMAM |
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

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 1 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)'}
