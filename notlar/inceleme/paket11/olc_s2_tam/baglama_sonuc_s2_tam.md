# Resim ölçüm raporu: s2_tam (harita_stage2_tam, tuval 21x9)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `../gel/harita02_tam_v3.png`. Oyun içi bölüm 2.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 21x9: dünya x -288..2592 y -432..1488, 0.5333 px/birim, orta bant px (153.6, 1382.4).
- Kılavuz: kroki ../gel/s2_duzen.json.
- Reçete: OTOMATİK (kılavuz çevresinde ölçüm). Yol ölçümü {'medyan': 12.66, 'p90': 24.38, 'azami': 26.72, 'n': 51}, kapsama (ölçülen yol oranı) [0.56], zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].
- Sonuç: 1 yol (230 nokta), 12 yuva, ankraj (1880, 600). Önerilen TABLO `ex` = 192 (yan manzara payı, mantıksal px), dikey pay `ey` = 128 (oyunda henüz YOK).

```
spots: [b(1447, 459), b(727, 711), b(1063, 651), b(1483, 327), b(1615, 723), b(1051, 411), b(1051, 783), b(1483, 591), b(1195, 303), b(1747, 831), b(1531, 99), b(811, 591)],
ankraj: b(1880, 600), castle: b(1880, 600)
```

### 1b. giris_kenar_px (resimden olculen giris yolu ucu -> resim kenari, 1536 px olcegi; kural <= 8 px)

- kol `ust`: kılavuz başı [100.3, 708.5], yol ucu [0.0, 721.0], **kenara 0.0 px -> TAMAM**

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.43, kavis 128, giris [(5.7, 4.6)], kesisme 0, dugum 0, alan 85, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 133 | >= 120 (gösterge: plaka 230x106 çakışmasın) | TAMAM |
| yuva-yol uzaklığı min/max (birim) | 69 / 210 | 40-260 (gösterge: menzil) | TAMAM |
| kenar payı 4:3 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 8.1% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 10.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 10.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1829..2269 y 197..637 | tuval x -288..2592 y -432..1488 (+-60 pay) | TAMAM |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 24.7 / 21.9 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.08, 'plaka_medyan': 1.23, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 9.7, 'p90': 14.5, 'azami': 17.7, 'n': 220}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (1447, 459) | (1447, 459) | +0 | +0 | 0 | tamam |
| 2 | (727, 711) | (727, 711) | +0 | +0 | 0 | tamam |
| 3 | (1063, 651) | (1063, 651) | +0 | +0 | 0 | tamam |
| 4 | (1483, 327) | (1483, 327) | +0 | +0 | 0 | tamam |
| 5 | (1615, 723) | (1615, 723) | +0 | +0 | 0 | tamam |
| 6 | (1051, 411) | (1051, 411) | +0 | +0 | 0 | tamam |
| 7 | (1051, 783) | (1051, 783) | +0 | +0 | 0 | tamam |
| 8 | (1483, 591) | (1483, 591) | +0 | +0 | 0 | tamam |
| 9 | (1195, 303) | (1195, 303) | +0 | +0 | 0 | tamam |
| 10 | (1747, 831) | (1747, 831) | +0 | +0 | 0 | tamam |
| 11 | (1531, 99) | (1531, 99) | +0 | +0 | 0 | tamam |
| 12 | (811, 591) | (811, 591) | +0 | +0 | 0 | tamam |

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x1638 (21:9 tuvalin yatay orta kesiti: dünya y -240..1296); TABLO yamaları: paths/spots/castle/ankraj, ex: 192.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [190, 1060] | -288 | [[3, [1483, 327], -88], [5, [1051, 411], -15], [8, [1195, 303], -109], [10, [1531, 99], -288]] |
| 19,5:9 (844x390) | 0.811 | 12 | [190, 1060] | -221 | [[3, [1483, 327], -36], [8, [1195, 303], -56], [10, [1531, 99], -221]] |
| 16:9 (1280x720) | 0.703 | 12 | [190, 1060] | -62 | [[10, [1531, 99], -62]] |
| 4:3 (1024x768) | 0.703 | 12 | [190, 1060] | -62 | [[10, [1531, 99], -62]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 12, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 12, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- 934x400 {'idx': 2, 'canli': 12, 'kale': 27, 'kule': 12}
- 934x400 pageerror [] hataKutu
- 1024x439 {'idx': 2, 'canli': 13, 'kale': 27, 'kule': 12}
- 1024x439 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s2_tam/ekran/olc_s2_tam_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s2_tam_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage2_tam | 1.58 | 1.76 | 0xb6b0af | 1.1 |

### 9. Bot (bot32 normal; ilk zaferde durur)

- deneme 1: {"gecti": true, "kale": "22/22", "dalga": "3/3", "sure": 57, "kule": "5/12", "ilk": {"0": {"sn": 6.4, "dist": 700, "uz": 2900, "tur": "wolf"}}, "yolUz": [2900], "kahraman": "velmora", "sv": 2, "yildiz": 1, "buyu": 0, "bomba": 0, "teshis": null}
- Sonuç: ZAFER

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 307 sn. Adımlar: {'1 resimden': 'tamam (0s)', '1b giris_kenar_px': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (64s)', '7 savas karesi': 'tamam (212s)', '8 kale tint': 'tamam (14s)', '9 bot': 'tamam (14s)'}
