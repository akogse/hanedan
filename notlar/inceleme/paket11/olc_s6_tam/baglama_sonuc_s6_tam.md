# Resim ölçüm raporu: s6_tam (harita_stage6_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s6_tam/harita6_tam.png`. Oyun içi bölüm 10.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s6_tam/duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s6_tam/recete_tam.json. 
- Sonuç: 1 yol (378 nokta), 10 yuva, ankraj (2140, 684). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(856, -10), b(1572, -68), b(1733, 60), b(674, 225), b(1047, 234), b(550, 358), b(451, 496), b(500, 669), b(1038, 607), b(1596, 646)],
ankraj: b(2140, 684), castle: b(2140, 684)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 6.7%, merkez bant 6.5%, yan şeritler 7.3% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 254.8], yol ucu [7.9, 259.3], **kenara 7.9 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 2.19, kavis 102, giris [(7.1, 7.0)], kesisme 0, dugum 0, alan 105, avlu 4.4, yuva 3, yuva_sayi 10, toplam 4
- İhlaller: {'kavis': 1, 'yuva': 3} -> toplam 4

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 10 | >= 12 | İHLAL |
| en yakın iki yuva (birim) | 170 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 104 / 391 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 2089..2529 y 281..721 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 11.5 / 10.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.27, 'plaka_3_alti': 10, 'n': 10}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 15.0, 'p90': 31.1, 'azami': 49.7, 'n': 368}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (856, 24) | (856, -10) | +0 | -34 | 34 | AŞIYOR |
| 2 | (1568, -33) | (1572, -68) | +4 | -35 | 35 | AŞIYOR |
| 3 | (1733, 89) | (1733, 60) | +0 | -29 | 29 | AŞIYOR |
| 4 | (676, 256) | (674, 225) | -2 | -31 | 31 | AŞIYOR |
| 5 | (1047, 266) | (1047, 234) | +0 | -32 | 32 | AŞIYOR |
| 6 | (537, 389) | (550, 358) | +13 | -31 | 34 | AŞIYOR |
| 7 | (449, 524) | (451, 496) | +2 | -28 | 28 | AŞIYOR |
| 8 | (503, 702) | (500, 669) | -3 | -33 | 33 | AŞIYOR |
| 9 | (1043, 637) | (1038, 607) | -5 | -30 | 30 | AŞIYOR |
| 10 | (1596, 674) | (1596, 646) | +0 | -28 | 28 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage6_tam | 1.26 | 1.34 | 0xd2e4e2 | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 17 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '8 kale tint': 'tamam (14s)'}
