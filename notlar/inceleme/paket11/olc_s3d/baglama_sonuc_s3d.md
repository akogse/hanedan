> N220 EK (kol-donus): resim `harita03_donus.png`; bolum/secim 8 {7:4}; TABLO: BAGLI DEGIL: G8 ihlali 6 -> 11, duzenleme istemi bekliyor; bot (bagli oyun): overlay ZAFER 465 sn.
> Recete OTOMATIK DEGIL: yol elle waypoint + yol rengi snap, plaka elips-halka sablonu (`araclar/donus_resimden/`, `notlar/inceleme/paket11/donus/yol_ov_s3d.png`, `plaka_ov_s3d.png`); `--recete` ile verildi. Asagidaki "Yol/ankraj kayma" (kroki-resim) tablosu krokiden gercek sapmayi gosterir.
> Arac duzeltmesi: bu rapordaki oyun ici adimlar `seferKur()` ile dogru dönüs haritasinda kosuldu. Yan bant, ust_guvenli ve alan karari: `../donus_sonuc.md`.

# Resim ölçüm raporu: s3d (harita_stage3_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../don/harita03_donus.png`. Oyun içi bölüm 8, dönüş seçimi {7: 4}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s3_donus/duzen.json.
- Reçete: elle: ../don/recete_03.json. 
- Sonuç: 2 yol (519 nokta), 12 yuva, ankraj (1894, 1002). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1278, 433), b(393, 763), b(1598, 680), b(762, 817), b(1724, 483), b(1448, 821), b(1137, 549), b(1109, 817), b(794, 641), b(773, 236), b(475, 305), b(1317, 122)],
ankraj: b(1894, 1002), castle: b(1894, 1002)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.3%, merkez bant 0.2%, yan şeritler 0.8% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [-1.6, 231.8], yol ucu [0.0, 178.0], **kenara 0.0 px -> TAMAM**
- kol `bati`: kılavuz başı [-2.8, 354.9], yol ucu [0.0, 233.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 2.54, kavis 93, giris [(5.3, 8.1), (11.6, 4.7)], kesisme 0, dugum 0, alan 94, avlu 4.4, yuva 9, yuva_sayi 12, toplam 11
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 9} -> toplam 11

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 179 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 127 / 499 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1843..2283 y 599..1039 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 18.2 / 14.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.91, 'plaka_medyan': 2.4, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 126.9, 'p90': 318.4, 'azami': 471.2, 'n': 499}
- Ankraj kayması: 242.4 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (919, 315) | (1278, 433) | +359 | +118 | 378 | AŞIYOR |
| 2 | (871, 747) | (393, 763) | -478 | +16 | 478 | AŞIYOR |
| 3 | (1423, 723) | (1598, 680) | +175 | -43 | 180 | AŞIYOR |
| 4 | (751, 627) | (762, 817) | +11 | +190 | 190 | AŞIYOR |
| 5 | (1135, 735) | (1724, 483) | +589 | -252 | 641 | AŞIYOR |
| 6 | (1627, 639) | (1448, 821) | -179 | +182 | 255 | AŞIYOR |
| 7 | (1267, 111) | (1137, 549) | -130 | +438 | 457 | AŞIYOR |
| 8 | (703, 387) | (1109, 817) | +406 | +430 | 591 | AŞIYOR |
| 9 | (1327, 255) | (794, 641) | -533 | +386 | 658 | AŞIYOR |
| 10 | (1327, 387) | (773, 236) | -554 | -151 | 574 | AŞIYOR |
| 11 | (1231, 543) | (475, 305) | -756 | -238 | 793 | AŞIYOR |
| 12 | (1003, 627) | (1317, 122) | +314 | -505 | 595 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [307, 1177] | -295 | [[0, [1278, 433], -23], [9, [773, 236], -195], [10, [475, 305], -135], [11, [1317, 122], -295]] |
| 19,5:9 (844x390) | 0.811 | 12 | [307, 1177] | -203 | [[9, [773, 236], -110], [10, [475, 305], -54], [11, [1317, 122], -203]] |
| 16:9 (1280x720) | 0.703 | 12 | [307, 1177] | -46 | [[11, [1317, 122], -46]] |
| 4:3 (1024x768) | 0.703 | 12 | [307, 1177] | -46 | [[11, [1317, 122], -46]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 29, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 29, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 29, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 29, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s3d/ekran/olc_s3d_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s3d_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage3_donus | 0.97 | 1.06 | 0xfafcff | 0.96 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "29/29", "dalga": "7/7", "sure": 465, "kule": "12/12", "ilk": {"0": {"sn": 7, "dist": 706, "uz": 5026, "tur": "wolf"}, "1": {"sn": 11.1, "dist": 1124, "uz": 2965, "tur": "wolf"}}, "yolUz": [5026, 2965], "kahraman": "velmora", "sv": 10, 
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 515 sn. Adımlar: {'1 resimden': 'tamam (1s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (70s)', '7 savas karesi': 'tamam (400s)', '8 kale tint': 'tamam (16s)', '9 bot': 'tamam (24s)'}
