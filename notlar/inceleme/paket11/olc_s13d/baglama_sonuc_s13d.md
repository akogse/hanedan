> N220 EK (kol-donus): resim `harita13_donus.png`; bolum/secim 28 {27:13}; TABLO: BAGLI (DENEME); bot (bagli oyun): ZAFER 1819 sn.
> Recete OTOMATIK DEGIL: yol elle waypoint + yol rengi snap, plaka elips-halka sablonu (`araclar/donus_resimden/`, `notlar/inceleme/paket11/donus/yol_ov_s13d.png`, `plaka_ov_s13d.png`); `--recete` ile verildi. Asagidaki "Yol/ankraj kayma" (kroki-resim) tablosu krokiden gercek sapmayi gosterir.
> Arac duzeltmesi: bu rapordaki oyun ici adimlar `seferKur()` ile dogru dönüs haritasinda kosuldu. Yan bant, ust_guvenli ve alan karari: `../donus_sonuc.md`.

# Resim ölçüm raporu: s13d (harita_stage13_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../don/harita13_donus.png`. Oyun içi bölüm 28, dönüş seçimi {27: 14}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s13_donus/duzen.json.
- Reçete: elle: ../don/recete_13.json. 
- Sonuç: 2 yol (741 nokta), 12 yuva, ankraj (1968, 476). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1574, 444), b(1036, 412), b(513, 249), b(873, 307), b(1670, 318), b(1353, 834), b(1784, 703), b(976, 868), b(544, 408), b(1741, 886), b(1341, 680), b(934, 650)],
ankraj: b(1968, 476), castle: b(1968, 476)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 2.5%, merkez bant 2.3%, yan şeritler 3.2% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [-1.9, 240.0], yol ucu [18.9, 249.3], **kenara 18.9 px -> RED (yol başı resmin içinde bitiyor)**
- kol `alt`: kılavuz başı [0.7, 777.5], yol ucu [0.0, 788.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.61, kavis 95, giris [(5.6, 5.2), (10.5, 4.3)], kesisme 0, dugum 0, alan 98, avlu 4.4, yuva 1, yuva_sayi 12, toplam 2
- İhlaller: {'kavis': 1, 'yuva': 1} -> toplam 2

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 154 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 127 / 204 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1917..2357 y 73..513 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 12.0 / 9.8 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.48, 'plaka_medyan': 1.81, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 67.0, 'p90': 105.5, 'azami': 154.5, 'n': 721}
- Ankraj kayması: 88.1 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1027, 759) | (1574, 444) | +547 | -315 | 631 | AŞIYOR |
| 2 | (1723, 711) | (1036, 412) | -687 | -299 | 749 | AŞIYOR |
| 3 | (703, 375) | (513, 249) | -190 | -126 | 228 | AŞIYOR |
| 4 | (799, 819) | (873, 307) | +74 | -512 | 517 | AŞIYOR |
| 5 | (1411, 615) | (1670, 318) | +259 | -297 | 394 | AŞIYOR |
| 6 | (979, 303) | (1353, 834) | +374 | +531 | 649 | AŞIYOR |
| 7 | (1699, 867) | (1784, 703) | +85 | -164 | 185 | AŞIYOR |
| 8 | (991, 627) | (976, 868) | -15 | +241 | 241 | AŞIYOR |
| 9 | (1591, 471) | (544, 408) | -1047 | -63 | 1049 | AŞIYOR |
| 10 | (1147, 399) | (1741, 886) | +594 | +487 | 768 | AŞIYOR |
| 11 | (787, 531) | (1341, 680) | +554 | +149 | 574 | AŞIYOR |
| 12 | (1279, 507) | (934, 650) | -345 | +143 | 373 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.796 | 12 | [236, 1266] | -80 | [[2, [513, 249], -80], [3, [873, 307], -33], [4, [1670, 318], -25]] |
| 19,5:9 (844x390) | 0.811 | 12 | [236, 1266] | -100 | [[2, [513, 249], -100], [3, [873, 307], -53], [4, [1670, 318], -44]] |
| 16:9 (1280x720) | 0.703 | 12 | [236, 1266] | 43 | yok |
| 4:3 (1024x768) | 0.703 | 12 | [236, 1266] | 43 | yok |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 28, 'kale': 28, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 28, 'kale': 31, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 28, 'kale': 31, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 28, 'kale': 31, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s13d/ekran/olc_s13d_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s13d_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage13_donus | 0.87 | 0.89 | 0xfffff6 | 0.87 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "34/34", "dalga": "14/14", "sure": 1918, "kule": "12/12", "ilk": {"0": {"sn": 0, "dist": 199, "uz": 3246, "tur": "skeleton"}, "1": {"sn": 0, "dist": 636, "uz": 2715, "tur": "skeleton"}}, "yolUz": [3246, 2715], "kahraman": "velmora", "sv
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 671 sn. Adımlar: {'1 resimden': 'tamam (1s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (71s)', '7 savas karesi': 'tamam (490s)', '8 kale tint': 'tamam (17s)', '9 bot': 'tamam (88s)'}
