> N220 EK (kol-donus): resim `harita02_donus.png`; bolum/secim 4 {3:1}; TABLO: BAGLI (DENEME, yagmurYok); bot (bagli oyun): ZAFER 183 sn.
> Recete OTOMATIK DEGIL: yol elle waypoint + yol rengi snap, plaka elips-halka sablonu (`araclar/donus_resimden/`, `notlar/inceleme/paket11/donus/yol_ov_s2d.png`, `plaka_ov_s2d.png`); `--recete` ile verildi. Asagidaki "Yol/ankraj kayma" (kroki-resim) tablosu krokiden gercek sapmayi gosterir.
> Arac duzeltmesi: bu rapordaki oyun ici adimlar `seferKur()` ile dogru dönüs haritasinda kosuldu. Yan bant, ust_guvenli ve alan karari: `../donus_sonuc.md`.

# Resim ölçüm raporu: s2d (harita_stage2_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../don/harita02_donus.png`. Oyun içi bölüm 4, dönüş seçimi {3: 1}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s2_donus/duzen.json.
- Reçete: elle: ../don/recete_02.json. 
- Sonuç: 2 yol (407 nokta), 12 yuva, ankraj (1996, 476). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(743, 579), b(1463, 446), b(618, 708), b(1684, 708), b(1520, 586), b(1488, 272), b(1156, 260), b(1550, 50), b(1816, 838), b(1068, 662), b(1030, 821), b(976, 397)],
ankraj: b(1996, 476), castle: b(1996, 476)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 5.2%, merkez bant 4.7%, yan şeritler 7.1% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [-2.1, 711.0], yol ucu [0.0, 564.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.61, kavis 93, giris [(6.9, 5.0), (7.0, 5.1)], kesisme 0, dugum 0, alan 99, avlu 4.4, yuva 1, yuva_sayi 12, toplam 2
- İhlaller: {'kavis': 1, 'yuva': 1} -> toplam 2

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 151 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 96 / 258 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1945..2385 y 73..513 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 19.0 / 14.9 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.05, 'plaka_medyan': 1.39, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 28.2, 'p90': 77.6, 'azami': 117.2, 'n': 387}
- Ankraj kayması: 169.8 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1447, 459) | (743, 579) | -704 | +120 | 714 | AŞIYOR |
| 2 | (799, 675) | (1463, 446) | +664 | -229 | 702 | AŞIYOR |
| 3 | (1447, 327) | (618, 708) | -829 | +381 | 912 | AŞIYOR |
| 4 | (1063, 675) | (1684, 708) | +621 | +33 | 622 | AŞIYOR |
| 5 | (1615, 723) | (1520, 586) | -95 | -137 | 167 | AŞIYOR |
| 6 | (1051, 411) | (1488, 272) | +437 | -139 | 459 | AŞIYOR |
| 7 | (1483, 591) | (1156, 260) | -327 | -331 | 465 | AŞIYOR |
| 8 | (1195, 303) | (1550, 50) | +355 | -253 | 436 | AŞIYOR |
| 9 | (1051, 807) | (1816, 838) | +765 | +31 | 766 | AŞIYOR |
| 10 | (1747, 831) | (1068, 662) | -679 | -169 | 700 | AŞIYOR |
| 11 | (1531, 99) | (1030, 821) | -501 | +722 | 879 | AŞIYOR |
| 12 | (835, 543) | (976, 397) | +141 | -146 | 203 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [188, 1058] | -329 | [[5, [1488, 272], -135], [6, [1156, 260], -145], [7, [1550, 50], -329], [11, [976, 397], -25]] |
| 19,5:9 (844x390) | 0.811 | 12 | [188, 1058] | -261 | [[5, [1488, 272], -81], [6, [1156, 260], -91], [7, [1550, 50], -261]] |
| 16:9 (1280x720) | 0.703 | 12 | [188, 1058] | -97 | [[7, [1550, 50], -97]] |
| 4:3 (1024x768) | 0.703 | 12 | [188, 1058] | -97 | [[7, [1550, 50], -97]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 16, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s2d/ekran/olc_s2d_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s2d_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage2_donus | 1.06 | 1.23 | 0xfaf3ff | 1.02 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "22/22", "dalga": "5/5", "sure": 181, "kule": "9/12", "ilk": {"0": {"sn": 7.2, "dist": 790, "uz": 3170, "tur": "wolf"}, "1": {"sn": 9, "dist": 1014, "uz": 3237, "tur": "wolf"}}, "yolUz": [3170, 3237], "kahraman": "velmora", "sv": 4, "yi
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 356 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (61s)', '7 savas karesi': 'tamam (255s)', '8 kale tint': 'tamam (16s)', '9 bot': 'tamam (21s)'}
