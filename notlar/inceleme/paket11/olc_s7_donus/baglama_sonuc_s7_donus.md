# Resim ölçüm raporu: s7_donus (harita_stage7_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s7d_donus/harita07_donus.png`. Oyun içi bölüm 13.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s7d_donus/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s7d_donus/recete_tam.json. 
- Sonuç: 2 yol (778 nokta), 10 yuva, ankraj (89, 333). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(976, -25), b(1304, -88), b(1576, -94), b(818, 110), b(1034, 328), b(1484, 290), b(267, 455), b(586, 526), b(749, 766), b(1038, 879)],
ankraj: b(89, 333), castle: b(89, 333)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 3.4%, merkez bant 3.0%, yan şeritler 4.8% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 782.0], yol ucu [0.0, 792.0], **kenara 0.0 px -> TAMAM**
- kol `alt`: kılavuz başı [900.0, -15.0], yol ucu [883.3, 38.6], **kenara 38.6 px -> RED (yol başı resmin içinde bitiyor)**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 3.27, kavis 109, giris [(9.2, 10.5), (0.6, 4.1)], kesisme 0, dugum 0, alan 106, avlu 4.0, yuva 5, yuva_sayi 10, toplam 8
- İhlaller: {'giris': 2, 'kavis': 1, 'yuva': 5} -> toplam 8

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 10 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 208 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 66 / 300 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 10.1% (yan şerit 2.4 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 9.2% (yan şerit 84.0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 8.1% (yan şerit 253.2 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 8.1% (yan şerit 300.0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 38..478 y -69..370 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 22.1 / 16.3 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.28, 'plaka_medyan': 1.45, 'plaka_3_alti': 10, 'n': 10}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 5.7, 'p90': 13.8, 'azami': 28.0, 'n': 758}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (974, 5) | (976, -25) | +2 | -30 | 30 | AŞIYOR |
| 2 | (1306, -61) | (1304, -88) | -2 | -27 | 27 | AŞIYOR |
| 3 | (1576, -64) | (1576, -94) | +0 | -30 | 30 | AŞIYOR |
| 4 | (820, 140) | (818, 110) | -2 | -30 | 30 | AŞIYOR |
| 5 | (1038, 359) | (1034, 328) | -4 | -31 | 31 | AŞIYOR |
| 6 | (1484, 314) | (1484, 290) | +0 | -24 | 24 | AŞIYOR |
| 7 | (269, 485) | (267, 455) | -2 | -30 | 30 | AŞIYOR |
| 8 | (590, 556) | (586, 526) | -4 | -30 | 30 | AŞIYOR |
| 9 | (749, 800) | (749, 766) | +0 | -34 | 34 | AŞIYOR |
| 10 | (1040, 911) | (1038, 879) | -2 | -32 | 32 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage7_tam_boyali | 1.16 | 1.21 | 0xffece2 | 1.09 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 16 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
