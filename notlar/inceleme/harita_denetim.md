# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)

Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.
Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.

## Özet (bulgu veren harita sayısı)

| bulgu | toplam | tam | dönüş |
|---|---|---|---|
| ayna/tekrar dikişi | 13 | 8 | 5 |
| sert kesik yol kenarı | 6 | 3 | 3 |
| düz dokusuz yol | 10 | 7 | 3 |
| yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) | 29 | 16 | 13 |
| plaka-zemin karşıtlığı <3:1 | 31 | 16 | 15 |
| yol kale önüne boyalı bağlanmıyor (eriyor) | 15 | 7 | 8 |
| yan ara zemin / oyun alanı görüş dışı | 4 | 2 | 2 |

## Harita başına (tam ve dönüş ayrı)

| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stage1_donus | dönüş | 0.507 | 0.097 | 0.777 | 0.656 | 0.18 | 1.197 | -0.1 | 1.16 (11/11) | 1.156 | 67.7 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_donus | dönüş | 0.154 | 0.107 | 0.443 | 0.404 | 0.227 | 1.978 | 0.52 | 1.21 (9/9) | 1.021 | 112.7 | 0 | 0 | 0 | 0 | 8.0 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_donus | dönüş | 0.282 | 0.126 | 0.497 | 0.521 | 0.236 | 1.046 | -0.17 | 2.22 (9/12) | 1.297 | 16.1 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage4_donus | dönüş | 0.207 | 0.151 | 0.0 | 0.0 | 0.0 | 1.0 | 0.03 | 1.42 (3/3) | 1.0 | 116.2 | 0 | 0 | 0 | 0 | 4.6 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage5_donus | dönüş | 0.0 | 0.736 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 1.16 (2/2) | 1.0 | 44.0 | 0 | 0 | 0 | 0 | 8.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage6_donus | dönüş | 0.505 | 0.164 | 0.577 | 0.565 | 0.301 | 0.981 | 0.04 | 1.51 (10/10) | 0.988 | 112.9 | 0 | 0 | 26.1 | 96.6 | 9.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage7_donus | dönüş | 0.297 | 0.133 | 0.459 | 0.468 | 0.175 | 2.028 | 0.33 | 1.06 (10/10) | 1.054 | 64.5 | 0 | 0 | 95.5 | 175.1 | 5.6 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage8_donus | dönüş | 0.0 | 0.542 | 0.0 | 0.0 | 0.0 | 1.0 | -0.0 | 1.47 (3/3) | 1.0 | 67.0 | 0 | 0 | 0 | 0 | 8.1 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage9_donus | dönüş | 0.407 | 0.157 | 0.565 | 0.524 | 0.227 | 1.536 | 0.32 | 1.04 (10/10) | 1.031 | 23.3 | 0 | 0 | 0 | 0 | 8.1 | plaka-zemin karşıtlığı <3:1 |
| stage10_donus | dönüş | 0.203 | 0.058 | 0.442 | 0.456 | 0.238 | 1.222 | -0.12 | 2.1 (12/12) | 1.075 | 10.3 | 0 | 0 | 0 | 0 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_donus | dönüş | 0.0 | 0.149 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 99 (0/0) | 1.0 | 4.1 | 0 | 0 | 0 | 0 | 5.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) |
| stage12_donus | dönüş | 0.365 | 0.088 | 0.584 | 0.571 | 0.251 | 0.939 | -0.06 | 1.09 (11/11) | 0.813 | 11.7 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage13_donus | dönüş | 0.22 | 0.067 | 0.608 | 0.434 | 0.219 | 1.157 | 0.12 | 1.43 (12/12) | 0.825 | 15.3 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_donus | dönüş | 0.0 | 0.442 | 0.0 | 0.0 | 0.286 | 0.075 | -0.01 | 1.83 (1/1) | 1.0 | 9.4 | 0 | 0 | 0 | 0 | 2.1 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage15_donus | dönüş | 0.968 | 0.817 | 0.972 | 0.977 | 0.602 | 0.0 | -1.27 | 1.39 (5/5) | 1.0 | 442.8 | 0 | 0 | 0 | 0 | 8.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage16_donus | dönüş | 0.0 | 0.227 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 1.83 (1/1) | 1.0 | 96.5 | 0 | 0 | 0 | 0 | 7.6 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| kizilay_tam | tam | 0.337 | 0.138 | 0.386 | 0.383 | 0.188 | 1.508 | 0.54 | 1.05 (11/11) | 1.012 | 20.2 | 0 | 0 | 0 | 0 | 8.1 | plaka-zemin karşıtlığı <3:1 |
| stage1_tam | tam | 0.312 | 0.076 | 0.456 | 0.465 | 0.197 | 1.194 | 0.04 | 1.11 (11/11) | 0.994 | 89.0 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_tam | tam | 0.208 | 0.116 | 0.852 | 0.911 | 0.319 | 0.224 | -0.33 | 2.48 (4/4) | 208.499 | 62.8 | 0 | 0 | 0 | 0 | 8.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_tam | tam | 0.252 | 0.121 | 0.59 | 0.484 | 0.236 | 0.743 | -0.1 | 1.38 (12/12) | 1.013 | 21.1 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage4_tam | tam | 0.321 | 0.313 | 0.0 | 0.0 | 0.0 | 1.0 | -0.04 | 1.67 (3/4) | 1.0 | 36.9 | 0 | 0 | 0 | 0 | 7.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_tam | tam | 0.315 | 0.646 | 0.941 | 0.82 | 0.375 | 0.18 | -0.88 | 2.57 (4/4) | 1.0 | 81.7 | 0 | 0 | 0 | 0 | 8.0 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage6_tam | tam | 0.312 | 0.125 | 0.455 | 0.428 | 0.241 | 1.102 | 0.34 | 1.36 (9/9) | 0.993 | 45.0 | 0 | 0 | 0 | 0 | 8.6 | plaka-zemin karşıtlığı <3:1 |
| stage7_tam | tam | 0.356 | 0.166 | 0.499 | 0.556 | 0.158 | 1.366 | -0.07 | 1.08 (10/10) | 1.002 | 63.8 | 0 | 0 | 95.5 | 175.1 | 5.6 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage8_tam | tam | 0.0 | 0.648 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 3.0 (0/2) | 1.0 | 33.1 | 0 | 0 | 0 | 0 | 2.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) |
| stage9_tam | tam | 0.311 | 0.198 | 0.5 | 0.488 | 0.171 | 0.995 | -0.07 | 1.7 (11/11) | 1.006 | 68.4 | 0 | 0 | 95.5 | 175.1 | 11.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage10_tam | tam | 0.342 | 0.07 | 0.395 | 0.398 | 0.161 | 1.215 | -0.04 | 1.1 (11/11) | 0.758 | 25.6 | 0 | 0 | 0 | 0 | 8.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_tam | tam | 0.506 | 0.634 | 0.963 | 0.981 | 0.328 | 0.182 | -0.53 | 1.37 (7/7) | 6.487 | 60.2 | 0 | 0 | 0 | 0 | 8.0 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage12_tam | tam | 0.15 | 0.131 | 0.749 | 0.752 | 0.234 | 0.283 | -0.25 | 2.35 (2/2) | 1.0 | 7.3 | 0 | 0 | 0 | 0 | 7.8 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage13_tam | tam | 0.406 | 0.114 | 0.444 | 0.445 | 0.186 | 1.305 | 0.07 | 1.08 (12/12) | 0.94 | 23.6 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_tam | tam | 0.355 | 0.076 | 0.458 | 0.474 | 0.181 | 0.916 | -0.16 | 1.76 (12/12) | 1.063 | 24.0 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage15_tam | tam | 0.596 | 0.145 | 0.608 | 0.611 | 0.177 | 0.823 | -0.14 | 1.08 (12/12) | 1.031 | 10.4 | 0 | 0 | 0 | 0 | 8.5 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage16_tam | tam | 0.349 | 0.08 | 0.574 | 0.528 | 0.167 | 1.011 | -0.45 | 1.25 (12/12) | 0.919 | 11.2 | 0 | 0 | 0 | 0 | 9.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage99_tam | tam | 0.0 | 0.359 | 0.0 | 0.0 | 0.0 | 1.0 | 0.0 | 99 (0/0) | 1.0 | 70.6 | 0 | 0 | 0 | 0 | 6.7 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), yol kale önüne boyalı bağlanmıyor (eriyor) |

## En kötü 5 (bulgu sayısı + sapma)

| sıra | harita | bulgular |
|---|---|---|
| 1 | stage15_donus | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 2 | stage11_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 3 | stage5_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 4 | stage2_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 5 | stage14_donus | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |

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
