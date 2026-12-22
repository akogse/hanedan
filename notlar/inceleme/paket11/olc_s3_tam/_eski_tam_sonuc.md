# Resim ölçüm raporu: s3_tam (harita_stage3_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita03_tam_v3.png`. Oyun içi bölüm 5.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s3_duzen.json.
- Reçete: elle: notlar/inceleme/paket11/s3_tam/recete_tam.json. 
- Sonuç: 1 yol (429 nokta), 12 yuva, ankraj (1880, 760). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(398, 785), b(773, 262), b(1598, 725), b(768, 838), b(1454, 838), b(1317, 125), b(475, 326), b(1726, 500), b(1120, 845), b(1283, 446), b(1148, 573), b(794, 662)],
ankraj: b(1880, 760), castle: b(1880, 760)
```

### 4b. bos_zemin_oran (düşük yerel varyanslı düz zemin, ekranın %; eşik %15)

- tüm 0.2%, merkez bant 0.2%, yan şeritler 0.4% -> tamam

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [0.0, 220.9], yol ucu [0.0, 238.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 2.5, kavis 109, giris [(5.8, 8.0)], kesisme 0, dugum 0, alan 91, avlu 4.4, yuva 5, yuva_sayi 12, toplam 7
- İhlaller: {'giris': 1, 'kavis': 1, 'yuva': 5} -> toplam 7

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 178 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 120 / 457 | 40-260 (gösterge: menzil) | İHLAL |
| kenar payı 4:3 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.0% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.2% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 357..797 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 248.9 / 247.3 | <= 60 | İHLAL |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.37, 'plaka_medyan': 1.49, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 101.7, 'p90': 367.4, 'azami': 465.2, 'n': 419}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (775, 723) | (398, 785) | -377 | +62 | 382 | AŞIYOR |
| 2 | (919, 315) | (773, 262) | -146 | -53 | 155 | AŞIYOR |
| 3 | (1591, 699) | (1598, 725) | +7 | +26 | 27 | AŞIYOR |
| 4 | (1075, 747) | (768, 838) | -307 | +91 | 320 | AŞIYOR |
| 5 | (1327, 747) | (1454, 838) | +127 | +91 | 156 | AŞIYOR |
| 6 | (1315, 207) | (1317, 125) | +2 | -82 | 82 | AŞIYOR |
| 7 | (691, 399) | (475, 326) | -216 | -73 | 228 | AŞIYOR |
| 8 | (1675, 579) | (1726, 500) | +51 | -79 | 94 | AŞIYOR |
| 9 | (1219, 627) | (1120, 845) | -99 | +218 | 239 | AŞIYOR |
| 10 | (1327, 375) | (1283, 446) | -44 | +71 | 84 | AŞIYOR |
| 11 | (1315, 507) | (1148, 573) | -167 | +66 | 180 | AŞIYOR |
| 12 | (967, 627) | (794, 662) | -173 | +35 | 177 | AŞIYOR |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [140, 1010] | -221 | [[1, [773, 262], -101], [5, [1317, 125], -221], [6, [475, 326], -45]] |
| 19,5:9 (844x390) | 0.811 | 12 | [140, 1010] | -175 | [[1, [773, 262], -64], [5, [1317, 125], -175], [6, [475, 326], -12]] |
| 16:9 (1280x720) | 0.703 | 12 | [140, 1010] | -44 | [[5, [1317, 125], -44]] |
| 4:3 (1024x768) | 0.703 | 12 | [140, 1010] | -44 | [[5, [1317, 125], -44]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 10, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s3_tam/ekran/olc_s3_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s3_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage3_tam | 0.99 | 1.0 | 0xf7fff9 | 0.98 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "27/27", "dalga": "5/5", "sure": 132, "kule": "10/12", "ilk": {"0": {"sn": 8.3, "dist": 382, "uz": 4807, "tur": "shieldBandit"}}, "yolUz": [4807], "kahraman": "velmora", "sv": 6, "yildiz": 1, "buyu": 5, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 355 sn. Adımlar: {'1 resimden': 'tamam (1s)', '4b bos_zemin_oran': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (69s)', '7 savas karesi': 'tamam (250s)', '8 kale tint': 'tamam (15s)', '9 bot': 'tamam (16s)'}
