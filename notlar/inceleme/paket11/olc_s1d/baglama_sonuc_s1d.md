> N220 EK (kol-donus): resim `harita01_donus.png`; bolum/secim 4 {3:2}; TABLO: BAGLI (DENEME); bot (bagli oyun): ZAFER 172 sn.
> Recete OTOMATIK DEGIL: yol elle waypoint + yol rengi snap, plaka elips-halka sablonu (`araclar/donus_resimden/`, `notlar/inceleme/paket11/donus/yol_ov_s1d.png`, `plaka_ov_s1d.png`); `--recete` ile verildi. Asagidaki "Yol/ankraj kayma" (kroki-resim) tablosu krokiden gercek sapmayi gosterir.
> Arac duzeltmesi: bu rapordaki oyun ici adimlar `seferKur()` ile dogru dönüs haritasinda kosuldu. Yan bant, ust_guvenli ve alan karari: `../donus_sonuc.md`.

# Resim ölçüm raporu: s1d (harita_stage1_donus, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../don/harita01_donus.png`. Oyun içi bölüm 4, dönüş seçimi {3: 2}.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki notlar/inceleme/paket11/s1_donus/duzen.json.
- Reçete: elle: ../don/recete_01.json. 
- Sonuç: 2 yol (409 nokta), 12 yuva, ankraj (1940, 645). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1364, 823), b(953, 825), b(758, 632), b(1623, 706), b(1163, 510), b(1190, 369), b(1647, 579), b(805, 506), b(1047, 678), b(1047, 75), b(1223, 232), b(1563, 217)],
ankraj: b(1940, 645), castle: b(1940, 645)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 25.0%, merkez bant 21.2%, yan şeritler 40.1% -> UYARI: geniş boş zemin

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [1.6, 693.6], yol ucu [0.0, 696.0], **kenara 0.0 px -> TAMAM**
- kol `k1`: kılavuz başı [-0.4, 312.5], yol ucu [0.0, 318.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 2, uzun_w 1.68, kavis 145, giris [(8.6, 5.4), (10.8, 4.7)], kesisme 0, dugum 0, alan 96, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 129 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 39 / 231 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1889..2329 y 242..682 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 18.4 / 18.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.25, 'plaka_medyan': 1.47, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 49.4, 'p90': 82.7, 'azami': 126.0, 'n': 389}
- Ankraj kayması: 129.7 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1063, 351) | (1364, 823) | +301 | +472 | 560 | AŞIYOR |
| 2 | (1615, 639) | (953, 825) | -662 | +186 | 688 | AŞIYOR |
| 3 | (703, 675) | (758, 632) | +55 | -43 | 70 | AŞIYOR |
| 4 | (1531, 759) | (1623, 706) | +92 | -53 | 106 | AŞIYOR |
| 5 | (1099, 483) | (1163, 510) | +64 | +27 | 69 | AŞIYOR |
| 6 | (1459, 231) | (1190, 369) | -269 | +138 | 302 | AŞIYOR |
| 7 | (907, 867) | (1647, 579) | +740 | -288 | 794 | AŞIYOR |
| 8 | (1123, 615) | (805, 506) | -318 | -109 | 336 | AŞIYOR |
| 9 | (1483, 363) | (1047, 678) | -436 | +315 | 538 | AŞIYOR |
| 10 | (1291, 855) | (1047, 75) | -244 | -780 | 817 | AŞIYOR |
| 11 | (727, 543) | (1223, 232) | +496 | -311 | 585 | AŞIYOR |
| 12 | (979, 723) | (1563, 217) | +584 | -506 | 773 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [222, 1092] | -336 | [[5, [1190, 369], -79], [9, [1047, 75], -336], [10, [1223, 232], -198], [11, [1563, 217], -212]] |
| 19,5:9 (844x390) | 0.811 | 12 | [222, 1092] | -241 | [[5, [1190, 369], -2], [9, [1047, 75], -241], [10, [1223, 232], -114], [11, [1563, 217], -126]] |
| 16:9 (1280x720) | 0.703 | 12 | [222, 1092] | -79 | [[9, [1047, 75], -79]] |
| 4:3 (1024x768) | 0.703 | 12 | [222, 1092] | -79 | [[9, [1047, 75], -79]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 17, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s1d/ekran/olc_s1d_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s1d_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage1_donus | 0.92 | 1.1 | 0xfbffe1 | 0.91 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "21/21", "dalga": "5/5", "sure": 170, "kule": "11/12", "ilk": {"0": {"sn": 14, "dist": 1574, "uz": 3354, "tur": "wolf"}, "1": {"sn": 9.6, "dist": 1075, "uz": 2963, "tur": "wolf"}}, "yolUz": [3354, 2963], "kahraman": "velmora", "sv": 4, 
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 343 sn. Adımlar: {'1 resimden': 'tamam (0s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (62s)', '7 savas karesi': 'tamam (249s)', '8 kale tint': 'tamam (14s)', '9 bot': 'tamam (14s)'}
