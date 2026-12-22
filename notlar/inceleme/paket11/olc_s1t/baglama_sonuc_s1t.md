# Resim ölçüm raporu: s1t (harita_stage1_tam, tuval 3x2)

Üreten: araclar/resim_olc_hepsi.py (salt okunur; oyun deposuna yazmaz). Resim: `notlar/inceleme/paket11/s1t/harita01_tam.png`. Oyun içi bölüm 1.

## 1. Resim + resimden yol/yuva/ankraj

- Gelen [1536, 1024] -> 3072x2048 (kırpma %{'sol': 0, 'ust': 0, 'sag': 0, 'alt': 0}, ölçek x2.0, kaynak 3072 px altı: ölçek büyütme, 1:1 keskinlik yok). Tuval 3x2: dünya x 0..2304 y -240..1296, 0.6667 px/birim, orta bant px (0.0, 1536.0).
- Kılavuz: TABLO (şimdiki yol/yuva).
- Reçete: OTOMATİK (kılavuz çevresinde ölçüm). Yol ölçümü {'medyan': 8.25, 'p90': 16.88, 'azami': 24.38, 'n': 55}, kapsama (ölçülen yol oranı) [0.54], zayıf plaka eşleşmesi (kılavuz yeri kullanıldı) [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12].
- Sonuç: 1 yol (257 nokta), 12 yuva, ankraj (1958, 633). Önerilen TABLO `ex` = 0 (yan manzara payı, mantıksal px), dikey pay `ey` = 0 (oyunda henüz YOK).

```
spots: [b(806, 512), b(966, 828), b(760, 638), b(1040, 682), b(1383, 828), b(1624, 716), b(1652, 585), b(1184, 514), b(1206, 375), b(1220, 240), b(1558, 216), b(1047, 87)],
ankraj: b(1958, 633), castle: b(1958, 633)
```

## 2. G8 (harita düzeni; orta bant %80 üzerinden, ex değişmeden)

- kol 1, uzun_w 1.59, kavis 142, giris [(6.8, 5.1)], kesisme 0, dugum 0, alan 88, avlu 4.4, yuva 0, yuva_sayi 12, toplam 0
- İhlaller: {} -> toplam 0

## 3. Yapılabilirlik ve kale yerleşimi (resimden çıkan veriyle)

| ölçü | değer | kural | sonuç |
|---|---|---|---|
| yuva sayısı | 12 | >= 12 | TAMAM |
| en yakın iki yuva (birim) | 134 | >= 150 (plaka 230x106 çakışmasın) | İHLAL |
| yuva-yol uzaklığı min/max (birim) | 97 / 231 | 40-260 (menzil) | TAMAM |
| kenar payı 4:3 | 0.3% (yan şerit 0 px) | >= -2% | TAMAM |
| kenar payı 16:9 | 0.2% (yan şerit 81.3 px) | >= -2% | TAMAM |
| kenar payı 19,5:9 | 0.2% (yan şerit 253.2 px) | >= -2% | TAMAM |
| kenar payı 21:9 | 0.2% (yan şerit 300.0 px) | >= -2% | TAMAM |
| kale kutusu tuval içinde | x 1907..230 y 2347..670 | tuval 0..2304 x -240..1296 | İHLAL |
| kale kutusu ile çakışan yuva | yok | yok | TAMAM |
| ankraj-yol uzaklığı / yol bitişi (birim) | 19.0 / 16.0 | <= 60 | TAMAM |

## 4. Resim denetimi

- Plaka-zemin karşıtlığı (WCAG, eşik 3:1): {'plaka_min': 1.19, 'plaka_medyan': 1.27, 'plaka_3_alti': 12, 'n': 12}

## 5. Kroki - resim fark tablosu (birim; yuva tolerans 12, yol p90 tolerans 16)

- Yol (resim yolu - kılavuz yolu uzaklığı): {'medyan': 2.7, 'p90': 4.3, 'azami': 5.7, 'n': 247}
- Ankraj kayması: 0.0 birim

| yuva | kroki | resim | dx | dy | |d| | sonuç |
|---|---|---|---|---|---|---|
| 1 | (806, 512) | (806, 512) | +0 | +0 | 0 | tamam |
| 2 | (966, 828) | (966, 828) | +0 | +0 | 0 | tamam |
| 3 | (760, 638) | (760, 638) | +0 | +0 | 0 | tamam |
| 4 | (1040, 682) | (1040, 682) | +0 | +0 | 0 | tamam |
| 5 | (1383, 828) | (1383, 828) | +0 | +0 | 0 | tamam |
| 6 | (1624, 716) | (1624, 716) | +0 | +0 | 0 | tamam |
| 7 | (1652, 585) | (1652, 585) | +0 | +0 | 0 | tamam |
| 8 | (1184, 514) | (1184, 514) | +0 | +0 | 0 | tamam |
| 9 | (1206, 375) | (1206, 375) | +0 | +0 | 0 | tamam |
| 10 | (1220, 240) | (1220, 240) | +0 | +0 | 0 | tamam |
| 11 | (1558, 216) | (1558, 216) | +0 | +0 | 0 | tamam |
| 12 | (1047, 87) | (1047, 87) | +0 | +0 | 0 | tamam |

(Kılavuz = TABLO şimdiki verisi; yeni krokinin duzen.json'u verilmedi: `--duzen` ile verirseniz tablo gerçek kroki farkını gösterir.)

## 6-9. Oyun içi (kaplama sunucusu: yamalı index.html + gelen resim; depoya yazılmadı)

- Oyuna verilen doku 3072x2048; TABLO yamaları: paths/spots/castle/ankraj.

### 6. Güvenli alan (kule tepesi üst çubuğun altında mı; 12 okçu kulesi, açılış kamerası)

| oran | zoom | yuva | alan | en kötü marj | ihlalli yuva (i, spot, marj) |
|---|---|---|---|---|---|
| 21:9 (1050x450) | 0.875 | 12 | [-140, 935] | -61 | [[11, [1047, 87], -61]] |
| 19,5:9 (844x390) | 0.811 | 12 | [-140, 935] | -65 | [[11, [1047, 87], -65]] |
| 16:9 (1280x720) | 0.763 | 12 | [-140, 935] | -68 | [[11, [1047, 87], -68]] |
| 4:3 (1024x768) | 0.763 | 12 | [-140, 935] | -68 | [[11, [1047, 87], -68]] |

### 7. Oyun içi savaş karesi (kuleler kurulu, dalga 3)

- 844x390 {'idx': 2, 'canli': 11, 'kale': 27, 'kule': 12}
- 844x390 pageerror [] hataKutu
- 1024x768 {'idx': 2, 'canli': 12, 'kale': 27, 'kule': 12}
- 1024x768 pageerror [] hataKutu
- Kareler: `notlar/inceleme/paket11/olc_s1t/ekran/olc_s1t_savas_dalga3_844x390.jpg`, `..._1024x768.jpg`, `olc_s1t_kale_yakin_844x390.jpg`

### 8. Kale tint (kale/çevre luminans oranı; hedef 1.0-1.5)

| doku | kale/çevre (önce) | p90 oranı | önerilen kaleTint | sonra |
|---|---|---|---|---|
| tablo_stage1_tam | 1.2 | 1.37 | 0xe5edda | 1.1 |

## Sınırlar

- 21:9 kipinde oyun içi doku tuvalin yatay orta kesitidir (ey yok): dikey manzara payı oyunda çizilmez; yalnız yan şeritler `ex` ile gelir.
- Otomatik reçete kılavuza yakın yolu izler (dik kesitte yol rengi bitişik parça 30-150 px); kılavuzdan > 75 px uzak boyanmış yol ölçülemez (kapsama oranı düşer): kapsama < %80 ise elle reçete verin (`--recete`).
- Plaka şablonu oyunun `kule_zemin` sprite'ı; farklı çizilmiş plakada skor < 0,35 olur ve kılavuz yeri kullanılır (rapor "zayıf plaka").
- Bot/oyun içi adımlar yamalı index.html (derlenmiş) üzerinde koşar; oyun.js yeniden derlenmedi.


Süre: 183 sn. Adımlar: {'1 resimden': 'tamam (0s)', '3 yapilabilirlik': 'tamam (0s)', '4 resim denetimi': 'tamam (0s)', '5 fark': 'tamam (0s)', '6 guvenli alan': 'tamam (60s)', '7 savas karesi': 'tamam (106s)', '8 kale tint': 'tamam (14s)'}
