# Resim ölçüm raporu: s11_tam (harita_stage11_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s11_tam/harita11_tam.png`. Oyun içi bölüm 21.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s11_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s11_tam/recete_tam.json. 
- Sonuç: 2 yol (538 nokta), 11 yuva, ankraj (1949, 753). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(252, -55), b(471, 95), b(1032, -2), b(1654, 116), b(1373, 249), b(620, 281), b(316, 378), b(278, 540), b(539, 744), b(1497, 744), b(1750, 834)],
ankraj: b(1949, 753), castle: b(1949, 753)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 7.1%, merkez bant 7.1%, yan şeritler 7.3% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 204.3], yol ucu [13.3, 216.6], **kenara 13.3 px -> RED (yol başı resmin içinde bitiyor)**
- kol `alt`: kılavuz başı [0.0, 735.4], yol ucu [3.9, 741.6], **kenara 3.9 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.63, kavis 92, giris [(2.0, 4.7), (5.5, 5.2)], kesisme 1, dugum 0, alan 97, avlu 4.4, yuva 0, yuva_sayi 11, toplam 3
- İhlaller: {'giris': 1, 'kavis': 1, 'kesisme': 1} -> toplam 3

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 11 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 166 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 80 / 165 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1898..2338 y 350..790 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 13.0 / 9.2 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.11, 'plaka_medyan': 1.33, 'plaka_3_alti': 11, 'n': 11}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 19.7, 'p90': 39.6, 'azami': 78.0, 'n': 518}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (250, -21) | (252, -55) | +2 | -34 | 34 | AŞIYOR |
| 2 | (470, 131) | (471, 95) | +1 | -36 | 36 | AŞIYOR |
| 3 | (1032, 29) | (1032, -2) | +0 | -31 | 31 | AŞIYOR |
| 4 | (1655, 149) | (1654, 116) | -1 | -33 | 33 | AŞIYOR |
| 5 | (1373, 279) | (1373, 249) | +0 | -30 | 30 | AŞIYOR |
| 6 | (599, 311) | (620, 281) | +21 | -30 | 37 | AŞIYOR |
| 7 | (314, 410) | (316, 378) | +2 | -32 | 32 | AŞIYOR |
| 8 | (278, 571) | (278, 540) | +0 | -31 | 31 | AŞIYOR |
| 9 | (539, 776) | (539, 744) | +0 | -32 | 32 | AŞIYOR |
| 10 | (1495, 776) | (1497, 744) | +2 | -32 | 32 | AŞIYOR |
| 11 | (1750, 864) | (1750, 834) | +0 | -30 | 30 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage11_tam | 1.5 | 1.59 | 0xa1c3d2 | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 17 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
