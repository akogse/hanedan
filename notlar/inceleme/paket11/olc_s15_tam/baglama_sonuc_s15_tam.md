# Resim ölçüm raporu: s15_tam (harita_stage15_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s15_tam/harita_s15_tam.png`. Oyun içi bölüm 29.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s15_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s15_tam/recete_tam.json. 
- Sonuç: 1 yol (405 nokta), 12 yuva, ankraj (2065, 702). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(732, -15), b(1023, -19), b(1296, -6), b(1566, 30), b(1720, 170), b(1758, 348), b(1758, 526), b(653, 296), b(576, 545), b(966, 680), b(1300, 684), b(1615, 686)],
ankraj: b(2065, 702), castle: b(2065, 702)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 1.8%, merkez bant 1.8%, yan şeritler 1.8% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 290.2], yol ucu [0.0, 306.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 2.36, kavis 97, giris [(6.8, 7.5)], kesisme 0, dugum 0, alan 102, avlu 4.4, yuva 3, yuva_sayi 12, toplam 5
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 3} -> toplam 5

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 178 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 121 / 218 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 2014..2454 y 299..739 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 16.3 / 10.4 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.23, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 10.7, 'p90': 26.3, 'azami': 36.0, 'n': 395}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (734, 18) | (732, -15) | -2 | -33 | 33 | AŞIYOR |
| 2 | (1025, 12) | (1023, -19) | -2 | -31 | 31 | AŞIYOR |
| 3 | (1296, 24) | (1296, -6) | +0 | -30 | 30 | AŞIYOR |
| 4 | (1568, 65) | (1566, 30) | -2 | -35 | 35 | AŞIYOR |
| 5 | (1722, 206) | (1720, 170) | -2 | -36 | 36 | AŞIYOR |
| 6 | (1756, 380) | (1758, 348) | +2 | -32 | 32 | AŞIYOR |
| 7 | (1756, 562) | (1758, 526) | +2 | -36 | 36 | AŞIYOR |
| 8 | (655, 327) | (653, 296) | -2 | -31 | 31 | AŞIYOR |
| 9 | (580, 581) | (576, 545) | -4 | -36 | 36 | AŞIYOR |
| 10 | (968, 716) | (966, 680) | -2 | -36 | 36 | AŞIYOR |
| 11 | (1302, 716) | (1300, 684) | -2 | -32 | 32 | AŞIYOR |
| 12 | (1615, 721) | (1615, 686) | +0 | -35 | 35 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage15_tam | 1.26 | 1.41 | 0xdfe2ba | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 19 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (16s)'}
