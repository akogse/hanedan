# Resim ölçüm raporu: s9_tam (harita_stage9_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s9_tam/harita9_tam.png`. Oyun içi bölüm 17.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s9_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s9_tam/recete_tam.json. 
- Sonuç: 1 yol (566 nokta), 11 yuva, ankraj (115, 776). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(612, -8), b(2011, -19), b(1816, 281), b(2084, 270), b(2208, 598), b(1981, 746), b(134, 892), b(614, 933), b(867, 892), b(1435, 920), b(1703, 907)],
ankraj: b(115, 776), castle: b(115, 776)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 1.0%, merkez bant 1.1%, yan şeritler 0.3% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 176.3], yol ucu [0.0, 187.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 3.3, kavis 94, giris [(6.0, 10.6)], kesisme 0, dugum 0, alan 116, avlu 4.4, yuva 4, yuva_sayi 11, toplam 6
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 4} -> toplam 6

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 11 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 256 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 87 / 390 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 7.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 9.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 9.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 64..504 y 373..813 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 31.4 / 26.3 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.13, 'plaka_medyan': 1.27, 'plaka_3_alti': 11, 'n': 11}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 12.1, 'p90': 30.9, 'azami': 73.1, 'n': 556}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (614, 22) | (612, -8) | -2 | -30 | 30 | AŞIYOR |
| 2 | (2009, 11) | (2011, -19) | +2 | -30 | 30 | AŞIYOR |
| 3 | (1814, 312) | (1816, 281) | +2 | -31 | 31 | AŞIYOR |
| 4 | (2082, 301) | (2084, 270) | +2 | -31 | 31 | AŞIYOR |
| 5 | (2206, 629) | (2208, 598) | +2 | -31 | 31 | AŞIYOR |
| 6 | (1981, 776) | (1981, 746) | +0 | -30 | 30 | AŞIYOR |
| 7 | (132, 924) | (134, 892) | +2 | -32 | 32 | AŞIYOR |
| 8 | (614, 963) | (614, 933) | +0 | -30 | 30 | AŞIYOR |
| 9 | (869, 922) | (867, 892) | -2 | -30 | 30 | AŞIYOR |
| 10 | (1435, 950) | (1435, 920) | +0 | -30 | 30 | AŞIYOR |
| 11 | (1703, 937) | (1703, 907) | +0 | -30 | 30 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage9_tam | 1.02 | 1.17 | 0xe2e9ff | 0.93 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 16 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
