# Resim ölçüm raporu: s5_tam (harita_stage5_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s5_tam/harita5_tam.png`. Oyun içi bölüm 9.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s5_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s5_tam/recete_tam.json. 
- Sonuç: 1 yol (629 nokta), 9 yuva, ankraj (860, 965). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(599, 112), b(925, 133), b(1304, 152), b(1730, 105), b(494, 482), b(818, 506), b(1640, 457), b(473, 667), b(790, 667)],
ankraj: b(860, 965), castle: b(860, 965)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 10.0%, merkez bant 8.9%, yan şeritler 14.7% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 949.1], yol ucu [1.7, 943.9], **kenara 1.7 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 3.67, kavis 100, giris [(16.4, 11.7)], kesisme 0, dugum 0, alan 116, avlu 4.4, yuva 3, yuva_sayi 9, toplam 4
- İhlaller: {'kavis': 1, 'yuva': 3} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 9 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 163 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 118 / 272 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 12.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 12.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 14.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 14.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 809..1249 y 562..1002 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | [6, 9] | yok | İHLAL |
| ankraj-yol uzaklığı / yol bitişi (birim) | 12.8 / 10.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.29, 'plaka_medyan': 1.58, 'plaka_3_alti': 9, 'n': 9}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 13.0, 'p90': 30.2, 'azami': 59.6, 'n': 619}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (605, 146) | (599, 112) | -6 | -34 | 35 | AŞIYOR |
| 2 | (927, 164) | (925, 133) | -2 | -31 | 31 | AŞIYOR |
| 3 | (1306, 181) | (1304, 152) | -2 | -29 | 29 | AŞIYOR |
| 4 | (1737, 136) | (1730, 105) | -7 | -31 | 32 | AŞIYOR |
| 5 | (496, 515) | (494, 482) | -2 | -33 | 33 | AŞIYOR |
| 6 | (818, 537) | (818, 506) | +0 | -31 | 31 | AŞIYOR |
| 7 | (1643, 487) | (1640, 457) | -3 | -30 | 30 | AŞIYOR |
| 8 | (475, 699) | (473, 667) | -2 | -32 | 32 | AŞIYOR |
| 9 | (790, 699) | (790, 667) | +0 | -32 | 32 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage5_tam | 1.41 | 1.4 | 0xcdc5c3 | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 17 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
