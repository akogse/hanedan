> N220 EK (kol-donus): resim `harita10_donus.png`; bolum/secim 20 {19:9}; TABLO: BAGLI (DENEME); bot (bagli oyun): ZAFER 1017 sn.
> Recete OTOMATIK DEGIL: yol elle waypoint + yol rengi snap, plaka elips-halka sablonu (`araclar/donus_resimden/`, `notlar/inceleme/paket11/donus/yol_ov_s10d.png`, `plaka_ov_s10d.png`); `--recete` ile verildi. Asagidaki "Yol/ankraj kayma" (kroki-resim) tablosu krokiden gercek sapmayi gosterir.
> Arac duzeltmesi: bu rapordaki oyun ici adimlar `seferKur()` ile dogru dönüs haritasinda kosuldu. Yan bant, ust_guvenli ve alan karari: `../donus_sonuc.md`.

# Resim ölçüm raporu: s10d (harita_stage10_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../don/harita10_donus.png`. Oyun içi bölüm 20, dönüş seçimi {19: 9}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s10_donus/duzen.json.
- Reçete: elle: ../don/recete_10.json. 
- Sonuç: 2 yol (730 nokta), 12 yuva, ankraj (1943, 588). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1628, 493), b(1486, 332), b(904, 485), b(1332, 129), b(681, 277), b(1430, 701), b(786, 652), b(912, 67), b(1131, 393), b(548, 461), b(1077, 264), b(1285, 566)],
ankraj: b(1943, 588), castle: b(1943, 588)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.1%, merkez bant 0.0%, yan şeritler 0.1% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [-2.6, 252.0], yol ucu [0.0, 249.0], **kenara 0.0 px -> TAMAM**
- kol `alt`: kılavuz başı [-3.0, 391.2], yol ucu [0.0, 284.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.54, kavis 93, giris [(6.8, 4.4), (6.0, 4.9)], kesisme 0, dugum 0, alan 97, avlu 4.4, yuva 0, yuva_sayi 12, toplam 1
- İhlaller: {'kavis': 1} -> toplam 1

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 140 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 82 / 211 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 7.9% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 7.8% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1892..2332 y 185..625 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 17.6 / 15.6 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.63, 'plaka_medyan': 1.98, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 101.2, 'p90': 316.9, 'azami': 420.7, 'n': 710}
- Ankraj kayması: 81.7 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1131, 479) | (1628, 493) | +497 | +14 | 497 | AŞIYOR |
| 2 | (1587, 575) | (1486, 332) | -101 | -243 | 263 | AŞIYOR |
| 3 | (639, 539) | (904, 485) | +265 | -54 | 270 | AŞIYOR |
| 4 | (1107, 347) | (1332, 129) | +225 | -218 | 313 | AŞIYOR |
| 5 | (843, 683) | (681, 277) | -162 | -406 | 437 | AŞIYOR |
| 6 | (1383, 731) | (1430, 701) | +47 | -30 | 56 | AŞIYOR |
| 7 | (927, 563) | (786, 652) | -141 | +89 | 167 | AŞIYOR |
| 8 | (1347, 227) | (912, 67) | -435 | -160 | 463 | AŞIYOR |
| 9 | (1299, 611) | (1131, 393) | -168 | -218 | 275 | AŞIYOR |
| 10 | (759, 347) | (548, 461) | -211 | +114 | 240 | AŞIYOR |
| 11 | (1491, 431) | (1077, 264) | -414 | -167 | 446 | AŞIYOR |
| 12 | (963, 155) | (1285, 566) | +322 | +411 | 522 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [212, 1108] | -343 | [[1, [1486, 332], -111], [3, [1332, 129], -289], [4, [681, 277], -159], [7, [912, 67], -343], [8, [1131, 393], -58], [10, [1077, 264], -170]] |
| 19,5:9 (844x390) | 0.811 | 12 | [212, 1108] | -247 | [[1, [1486, 332], -32], [3, [1332, 129], -197], [4, [681, 277], -77], [7, [912, 67], -247], [10, [1077, 264], -88]] |
| 16:9 (1280x720) | 0.703 | 12 | [212, 1108] | -85 | [[3, [1332, 129], -41], [7, [912, 67], -85]] |
| 4:3 (1024x768) | 0.703 | 12 | [212, 1108] | -85 | [[3, [1332, 129], -41], [7, [912, 67], -85]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 24, 'kale': 29, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 23, 'kale': 29, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 23, 'kale': 29, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 23, 'kale': 29, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s10d/ekran/olc_s10d_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s10d_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage10_donus | 1.03 | 1.08 | 0xfdfcff | 1.02 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "22/28", "dalga": "10/10", "sure": 1018, "kule": "12/12", "ilk": {"0": {"sn": 11.2, "dist": 809, "uz": 2783, "tur": "fireImp"}, "1": {"sn": 18.2, "dist": 1426, "uz": 3106, "tur": "fireImp"}}, "yolUz": [2783, 3106], "kahraman": "velmora"
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 513 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (73s)', '7 savas karesi': 'tamam (388s)', '8 kale tint': 'tamam (16s)', '9 bot': 'tamam (32s)'}
