# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)

Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.
Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.

## Özet (bulgu veren harita sayısı)

| bulgu | toplam | tam | dönüş |
|---|---|---|---|
| ayna/tekrar dikişi | 13 | 8 | 5 |
| sert kesik yol kenarı | 6 | 4 | 2 |
| düz dokusuz yol | 10 | 7 | 3 |
| yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) | 28 | 16 | 12 |
| plaka-zemin karşıtlığı <3:1 | 29 | 16 | 13 |
| yol kale önüne boyalı bağlanmıyor (eriyor) | 12 | 5 | 7 |
| yan ara zemin / oyun alanı görüş dışı | 5 | 3 | 2 |

## Harita başına (tam ve dönüş ayrı)

| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stage1_donus | dönüş | 0.456 | 0.107 | 0.772 | 0.657 | 0.176 | 1.275 | -0.02 | 1.07 (11/11) | 1.06 | 67.7 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_donus | dönüş | 0.151 | 0.106 | 0.453 | 0.449 | 0.229 | 1.947 | 0.57 | 1.13 (9/9) | 0.956 | 112.7 | 0 | 0 | 0 | 0 | 8.0 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_donus | dönüş | 0.28 | 0.126 | 0.494 | 0.52 | 0.238 | 1.038 | -0.19 | 2.22 (9/12) | 1.258 | 11.7 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage4_donus | dönüş | 0.189 | 0.815 | 0.0 | 0.0 | 0.0 | 1.0 | 0.31 | 1.47 (4/4) | 1.0 | 116.2 | 0 | 0 | 0 | 0 | 3.7 | ayna/tekrar dikişi, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage5_donus | dönüş | 0.0 | 0.877 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 1.49 (2/2) | 1.0 | 44.0 | 0 | 0 | 0 | 0 | 9.2 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage6_donus | dönüş | 0.505 | 0.164 | 0.577 | 0.565 | 0.301 | 0.981 | 0.04 | 1.29 (10/10) | 0.988 | 112.9 | 0 | 0 | 26.1 | 96.6 | 9.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage7_donus | dönüş | 0.297 | 0.133 | 0.459 | 0.468 | 0.175 | 2.028 | 0.33 | 1.06 (10/10) | 1.054 | 14.3 | 0 | 0 | 95.5 | 175.1 | 4.2 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_donus | dönüş | 0.0 | 0.443 | 0.0 | 0.0 | 0.0 | 1.0 | -0.0 | 1.57 (3/3) | 1.0 | 67.0 | 0 | 0 | 0 | 0 | 8.1 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage9_donus | dönüş | 0.407 | 0.157 | 0.565 | 0.524 | 0.227 | 1.536 | 0.32 | 1.05 (10/10) | 1.031 | 23.3 | 0 | 0 | 0 | 0 | 8.1 | plaka-zemin karşıtlığı <3:1 |
| stage10_donus | dönüş | 0.203 | 0.058 | 0.442 | 0.456 | 0.238 | 1.222 | -0.12 | 2.1 (12/12) | 1.075 | 10.3 | 0 | 0 | 0 | 0 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_donus | dönüş | 0.0 | 0.683 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 99 (0/0) | 1.0 | 4.1 | 0 | 0 | 0 | 0 | 7.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) |
| stage12_donus | dönüş | 0.365 | 0.088 | 0.584 | 0.571 | 0.251 | 0.939 | -0.06 | 1.09 (11/11) | 0.813 | 11.7 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage13_donus | dönüş | 0.221 | 0.067 | 0.609 | 0.435 | 0.221 | 1.155 | 0.12 | 1.48 (12/12) | 0.837 | 17.0 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_donus | dönüş | 0.0 | 0.155 | 0.0 | 0.0 | 0.203 | 0.089 | -0.02 | 99 (0/0) | 1.0 | 9.4 | 0 | 0 | 0 | 0 | -0.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol |
| stage15_donus | dönüş | 0.957 | 0.893 | 0.891 | 0.862 | 0.63 | 0.0 | -1.57 | 1.59 (5/5) | 1.0 | 442.8 | 0 | 0 | 0 | 0 | 8.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage16_donus | dönüş | 0.0 | 0.155 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 99 (0/0) | 1.0 | 96.5 | 0 | 0 | 0 | 0 | 7.6 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), yol kale önüne boyalı bağlanmıyor (eriyor) |
| kizilay_tam | tam | 0.339 | 0.139 | 0.383 | 0.387 | 0.187 | 1.514 | 0.54 | 1.05 (12/12) | 1.008 | 20.2 | 0 | 0 | 248.2 | 300.0 | 0.2 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage1_tam | tam | 0.307 | 0.079 | 0.446 | 0.463 | 0.197 | 1.199 | 0.02 | 1.08 (11/11) | 0.976 | 89.0 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_tam | tam | 0.0 | 0.731 | 0.991 | 0.99 | 0.357 | 0.017 | -0.48 | 2.82 (4/4) | 1770.16 | 62.8 | 0 | 0 | 0 | 0 | 8.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_tam | tam | 0.267 | 0.121 | 0.528 | 0.483 | 0.234 | 0.738 | -0.1 | 1.54 (12/12) | 0.986 | 13.9 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage4_tam | tam | 0.278 | 0.779 | 0.0 | 0.0 | 0.0 | 1.0 | -0.3 | 2.11 (5/5) | 1.0 | 36.9 | 0 | 0 | 0 | 0 | 7.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_tam | tam | 0.315 | 0.828 | 0.687 | 0.95 | 0.362 | 0.177 | -0.67 | 2.82 (4/4) | 1.0 | 81.7 | 0 | 0 | 0 | 0 | 8.0 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage6_tam | tam | 0.312 | 0.125 | 0.455 | 0.428 | 0.241 | 1.102 | 0.34 | 1.36 (9/9) | 0.993 | 45.0 | 0 | 0 | 0 | 0 | 8.6 | plaka-zemin karşıtlığı <3:1 |
| stage7_tam | tam | 0.356 | 0.166 | 0.499 | 0.556 | 0.158 | 1.366 | -0.07 | 1.1 (10/10) | 1.002 | 13.4 | 0 | 0 | 95.5 | 175.1 | 3.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_tam | tam | 0.0 | 0.836 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 2.09 (1/2) | 1.0 | 33.1 | 0 | 0 | 0 | 0 | 7.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage9_tam | tam | 0.311 | 0.198 | 0.5 | 0.488 | 0.171 | 0.995 | -0.07 | 1.7 (11/11) | 1.006 | 2.8 | 0 | 0 | 95.5 | 175.1 | 11.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage10_tam | tam | 0.342 | 0.07 | 0.395 | 0.398 | 0.161 | 1.215 | -0.04 | 1.08 (11/11) | 0.758 | 25.6 | 0 | 0 | 0 | 0 | 8.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_tam | tam | 0.648 | 0.879 | 1.0 | 1.0 | 0.299 | 0.148 | -0.6 | 1.62 (7/7) | 5369325.161 | 60.2 | 0 | 0 | 0 | 0 | 8.0 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage12_tam | tam | 0.187 | 0.598 | 0.419 | 0.702 | 0.37 | 0.244 | -0.31 | 99 (0/0) | 1.0 | 7.3 | 0 | 0 | 0 | 0 | 8.3 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol |
| stage13_tam | tam | 0.406 | 0.114 | 0.444 | 0.445 | 0.186 | 1.305 | 0.07 | 1.08 (12/12) | 0.94 | 23.6 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_tam | tam | 0.355 | 0.076 | 0.458 | 0.474 | 0.181 | 0.916 | -0.16 | 1.87 (12/12) | 1.063 | 24.0 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage15_tam | tam | 0.596 | 0.145 | 0.608 | 0.611 | 0.177 | 0.823 | -0.14 | 1.08 (12/12) | 1.031 | 10.4 | 0 | 0 | 0 | 0 | 8.5 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage16_tam | tam | 0.349 | 0.08 | 0.574 | 0.528 | 0.167 | 1.011 | -0.45 | 1.2 (12/12) | 0.919 | 11.2 | 0 | 0 | 0 | 0 | 10.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage99_tam | tam | 0.0 | 0.776 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 99 (0/0) | 1.0 | 70.6 | 0 | 0 | 0 | 0 | 6.2 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), yol kale önüne boyalı bağlanmıyor (eriyor) |

## En kötü 5 (bulgu sayısı + sapma)

| sıra | harita | bulgular |
|---|---|---|
| 1 | stage15_donus | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 2 | stage11_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 3 | stage2_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 4 | stage5_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 5 | stage6_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |

## İnceleyen gözü ile ölçü karşılaştırması (kalibrasyon)

| göz bulgusu | ölçünün yakaladığı | kaçıran (KÖR NOKTA) |
|---|---|---|
| s10/s12/s14 dönüş: aynalı doku dikişi | s10, s12, s14 | - |
| s1/s7/s8/s15/s16 dönüş: düz dokusuz şerit | s1, s8, s15, s16 | s7 |
| s9/s11/s13 dönüş: doku yapıştırma | s11, s13 | s9 |

Sonuç (N186 kalibrasyonu sonrası): kaçıranlar sütunundaki harita ölçüye GÖRÜNMEZ (kör nokta). DÜRÜST SINIR: (1) s10/s12 "ayna" olarak değil, sert kenar ve DoG enerji uyumsuzluğu olarak yakalanır; yol ekseni aynası, boyuna tekrar ve NCC ayna ayırt etmedi (gerçek ayna piksel kopyası değil, yapay doku dikişi). Yalnız s14 (haç, sahne simetrisi 0,24) gerçek ayna olarak görülür. (2) Eşikler bu 11 göz örneği üzerinde ayarlandı, ayrı doğrulama kümesi yok (aşırı uyum riski); tam haritalar olumsuz kontrol: 2 yanlış pozitif (s10 tam, s16 tam, DoG alt eşik). (3) Ölçülemeyen: renk/ışık uyumsuzluğu, kenarın karla kaynaşması (algısal). Mandal gözün YERİNE değil, YANINDA çalışır: yeni görsel gelince önce göz (1:1 kırpık), sonra ölçü.

## Okuma notları

- **Kalibrasyon (dürüst sınır):** ölçümler sezgiseldir (görseli anlamaz): ayna/tekrar yalnız piksel-düzeyi kopyayı, sertlik yalnız yol kenarının profilini, dokusuz yalnız yüksek-frekans enerjisini ölçer. İnceleyenin 1:1 gözlemiyle (s10/s12/s14 dönüş ayna; s1/7/8/15/16 dönüş düz şerit; s9/11/13 dönüş doku yapıştırma) karşılaştırması aşağıda; ölçü gözle çelişirse GÖZ kazanır ve ölçü düzeltilir.
- **Plaka**: plaka kodla çizilen `kule_zemin` (dönüşte `kule_zemin_kis` + hava tint'i) sprite'ıdır, resimde boyalı değildir; oranı plaka ortalama parlaklığı / çevre zemin halkası parlaklığıdır (WCAG göreli parlaklık).
- **Yol sonu**: yolun son çeyreğindeki karşıtlık / yolun geri kalanı; ankraj-bit = kale köprü ayağı ile boyalı yol bitişi arası (N179 kol-kapi çıktısı: ayak yola ≤12 birimde).
- **s7 "yüzen beyaz kule" (N184-4, N186 kesinleşti):** boyalı görselde YOK (sağ üstte beyaza yakın piksel 0). `araclar/harita_nokta.py 13 1200 195` ile bölüm 13 (s7 tam) karesinde (x=1200, y=195, 1280 ölçeği) o noktayı kaplayan nesneler ve 1:1 kırpık (`notlar/inceleme/paket11/11c1/nokta/`):

  | ekran | nokta (oyun px) | o noktada ne var | sonuç |
  |---|---|---|---|
  | 4:3 / 16:9 (1024x768 -> 16:9 tuval) | (2560, 416) | `tablo_stage7_tam` + canlı video + ışık katmanı (zemin), `kale_buyuk` kutusu [1952,156,2592,796] İÇİNDE, `efekt_duman_bulutu` | kale görselinin SAĞ BURCU (mavi çatılı küçük kule, taş duvarın sağ ucunda) tam o noktada; 1:1 kırpıkta burcun üstünde mavi sancak. Ayrı bir kod sprite'ı yok. KESİN: kale sağ burcu |
  | 19,5:9 (844x390) | (2374, 386) | yalnız düz ara zemin dikdörtgeni (haritanın dışı) + `efekt_duman_bulutu` (iki sis); kale kutusu [1703,124,2180,601] noktanın SOLUNDA | kule yok; nokta yan düz şeritte. İnceleyenin "yüzen minik kule" 4:3/16:9 karesindeki kale burcuyla örtüşüyor (burç mavi çatılı olduğu için "beyaz" görünüyorsa taş rengi), yoksa 10.4 derlemesinde kale konumu N179 öncesiydi |

- **Kenar**: açılış ölçeğinde (setupCamera aynası, `harita_genislet.sinif_hesap`) yan düz ara zemin px; pay = oyun alanı (yuva + yol + kale) ile görüş kenarı arası, % ekran genişliği.
