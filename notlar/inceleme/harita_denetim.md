# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)

Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.
Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.

## Özet (bulgu veren harita sayısı)

| bulgu | toplam | tam | dönüş |
|---|---|---|---|
| ayna/tekrar dikişi | 1 | 0 | 1 |
| sert kesik yol kenarı | 4 | 0 | 4 |
| düz dokusuz yol | 6 | 2 | 4 |
| yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) | 10 | 2 | 8 |
| plaka-zemin karşıtlığı <3:1 | 34 | 18 | 16 |
| yol kale önüne boyalı bağlanmıyor (eriyor) | 20 | 8 | 12 |
| yan ara zemin / oyun alanı görüş dışı | 19 | 10 | 9 |

## Harita başına (tam ve dönüş ayrı)

| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stage1_donus | dönüş | 0.183 | 0.095 | 0.36 | 0.375 | 0.178 | 0.762 | -0.46 | 1.1 (12/12) | 1.062 | 380.0 | 0 | 0 | 0 | 136.1 | 2.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_donus | dönüş | 0.286 | 0.12 | 0.403 | 0.403 | 0.198 | 1.238 | 0.41 | 1.23 (11/11) | 0.785 | 2.2 | 0 | 0 | 0 | 136.1 | 4.2 | plaka-zemin karşıtlığı <3:1 |
| stage3_donus | dönüş | 0.342 | 0.095 | 0.536 | 0.556 | 0.286 | 1.69 | 0.5 | 1.44 (13/13) | 0.422 | 2.2 | 0 | 0 | 0 | 136.1 | 1.9 | sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage4_donus | dönüş | 0.546 | 0.115 | 0.633 | 0.593 | 0.272 | 1.549 | 0.68 | 1.15 (17/17) | 1.157 | 2.8 | 0 | 0 | 248.2 | 300.0 | -0.0 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage5_donus | dönüş | 0.321 | 0.075 | 0.437 | 0.405 | 0.212 | 1.078 | 0.28 | 1.07 (17/17) | 0.32 | 67.2 | 0 | 0 | 0 | 136.1 | -0.6 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage6_donus | dönüş | 0.43 | 0.125 | 0.502 | 0.423 | 0.308 | 1.825 | 0.65 | 1.05 (17/17) | 0.33 | 2.2 | 0 | 0 | 90.8 | 169.8 | -1.1 | sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage7_donus | dönüş | 0.216 | 0.157 | 0.519 | 0.532 | 0.215 | 1.212 | 0.3 | 1.08 (19/19) | 0.705 | 1.4 | 0 | 0 | 0 | 136.1 | -1.1 | plaka-zemin karşıtlığı <3:1 |
| stage8_donus | dönüş | 0.176 | 0.107 | 0.511 | 0.481 | 0.236 | 1.045 | 0.06 | 1.11 (19/19) | 0.539 | 0.0 | 0 | 0 | 248.2 | 300.0 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage9_donus | dönüş | 0.328 | 0.113 | 0.457 | 0.441 | 0.265 | 1.195 | 0.08 | 1.05 (17/17) | 0.52 | 0.0 | 0 | 0 | 0 | 136.1 | -0.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage10_donus | dönüş | 0.294 | 0.065 | 0.427 | 0.425 | 0.283 | 0.891 | -0.08 | 1.12 (18/18) | 0.461 | 1.4 | 0 | 0 | 96.0 | 175.7 | 2.3 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage11_donus | dönüş | 0.313 | 0.106 | 0.36 | 0.366 | 0.21 | 0.947 | 0.27 | 1.05 (19/19) | 0.423 | 1.4 | 0 | 0 | 0 | 136.1 | -1.1 | düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage12_donus | dönüş | 0.334 | 0.097 | 0.441 | 0.415 | 0.3 | 0.581 | -0.33 | 1.05 (20/20) | 0.486 | 1.4 | 0 | 125.5 | 253.2 | 300.0 | 0.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage13_donus | dönüş | 0.241 | 0.117 | 0.33 | 0.332 | 0.274 | 1.289 | 0.13 | 1.34 (19/19) | 0.274 | 0.0 | 0 | 0 | 248.2 | 300.0 | 4.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage14_donus | dönüş | 0.609 | 0.244 | 0.714 | 0.746 | 0.244 | 2.124 | 1.22 | 1.19 (20/20) | 0.349 | 0.0 | 273.1 | 192.0 | 253.2 | 300.0 | -0.9 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage15_donus | dönüş | 0.335 | 0.146 | 0.546 | 0.538 | 0.241 | 1.158 | 0.34 | 1.08 (20/20) | 0.186 | 2.8 | 0 | 0 | 248.2 | 300.0 | 1.2 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage16_donus | dönüş | 0.445 | 0.081 | 0.554 | 0.54 | 0.217 | 1.355 | 0.24 | 1.09 (21/21) | 0.994 | 2.2 | 0 | 0 | 248.2 | 300.0 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| kizilay_tam | tam | 0.339 | 0.139 | 0.357 | 0.352 | 0.191 | 1.4 | 0.45 | 1.21 (12/12) | 0.797 | 2.2 | 0 | 0 | 248.2 | 300.0 | -0.0 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage1_tam | tam | 0.524 | 0.067 | 0.494 | 0.542 | 0.231 | 1.436 | 0.51 | 1.18 (12/12) | 0.459 | 1.4 | 0 | 0 | 0 | 136.1 | 3.7 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_tam | tam | 0.461 | 0.09 | 0.559 | 0.533 | 0.257 | 1.571 | 0.67 | 1.13 (11/11) | 0.446 | 1.4 | 0 | 0 | 0 | 136.1 | 0.9 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_tam | tam | 0.34 | 0.08 | 0.564 | 0.598 | 0.267 | 1.436 | 0.38 | 1.1 (13/13) | 0.74 | 2.2 | 0 | 0 | 0 | 136.1 | 1.9 | plaka-zemin karşıtlığı <3:1 |
| stage4_tam | tam | 0.192 | 0.076 | 0.63 | 0.674 | 0.245 | 1.451 | 0.41 | 1.35 (17/17) | 0.34 | 1.0 | 0 | 0 | 0 | 136.1 | -1.1 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage5_tam | tam | 0.221 | 0.075 | 0.559 | 0.485 | 0.233 | 1.014 | 0.32 | 1.09 (17/17) | 1.028 | 3.0 | 0 | 0 | 0 | 136.1 | 2.8 | plaka-zemin karşıtlığı <3:1 |
| stage6_tam | tam | 0.221 | 0.118 | 0.527 | 0.501 | 0.193 | 1.371 | 0.44 | 1.08 (17/17) | 0.439 | 1.4 | 0 | 0 | 187.5 | 279.3 | 1.2 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage7_tam | tam | 0.406 | 0.134 | 0.581 | 0.576 | 0.215 | 1.464 | 0.54 | 1.09 (19/19) | 0.712 | 1.4 | 0 | 0 | 248.2 | 300.0 | -1.1 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_tam | tam | 0.271 | 0.121 | 0.432 | 0.44 | 0.238 | 1.292 | 0.62 | 1.09 (19/19) | 0.651 | 1.4 | 0 | 0 | 248.2 | 300.0 | -0.6 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage9_tam | tam | 0.328 | 0.142 | 0.456 | 0.468 | 0.203 | 0.888 | 0.39 | 1.11 (17/17) | 0.792 | 3.2 | 0 | 0 | 0 | 136.1 | 3.3 | düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage10_tam | tam | 0.258 | 0.064 | 0.476 | 0.496 | 0.218 | 0.87 | 0.06 | 1.1 (15/15) | 0.843 | 0.0 | 0 | 0 | 167.1 | 256.2 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage11_tam | tam | 0.217 | 0.106 | 0.553 | 0.401 | 0.158 | 1.203 | 0.36 | 1.08 (19/19) | 0.903 | 38.6 | 0 | 0 | 0 | 136.1 | -0.0 | plaka-zemin karşıtlığı <3:1 |
| stage12_tam | tam | 0.394 | 0.127 | 0.746 | 0.581 | 0.256 | 1.936 | 0.9 | 1.1 (20/20) | 0.933 | 2.8 | 136.4 | 170.2 | 253.2 | 300.0 | -1.0 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage13_tam | tam | 0.266 | 0.085 | 0.782 | 0.604 | 0.225 | 2.216 | 0.98 | 1.1 (19/19) | 0.462 | 32.6 | 0 | 0 | 0 | 136.1 | 0.9 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage14_tam | tam | 0.29 | 0.16 | 0.441 | 0.537 | 0.213 | 1.286 | 0.41 | 1.1 (20/20) | 0.412 | 2.2 | 108.1 | 151.9 | 253.2 | 300.0 | -1.0 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage15_tam | tam | 0.505 | 0.079 | 0.576 | 0.532 | 0.26 | 1.737 | 0.73 | 1.08 (20/20) | 0.585 | 0.0 | 0 | 0 | 248.2 | 300.0 | -0.0 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage16_tam | tam | 0.53 | 0.179 | 0.468 | 0.501 | 0.226 | 1.176 | 0.13 | 1.09 (21/21) | 0.168 | 0.0 | 0 | 0 | 248.2 | 300.0 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage99_tam | tam | 0.426 | 0.091 | 0.639 | 0.632 | 0.263 | 1.754 | 0.65 | 1.09 (24/24) | 1.034 | 45.2 | 0 | 0 | 248.2 | 300.0 | 0.8 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |

## En kötü 5 (bulgu sayısı + sapma)

| sıra | harita | bulgular |
|---|---|---|
| 1 | stage12_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 2 | stage10_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 3 | stage14_donus | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 4 | stage16_tam | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 5 | stage1_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |

## İnceleyen gözü ile ölçü karşılaştırması (kalibrasyon)

| göz bulgusu | ölçünün yakaladığı | kaçıran (KÖR NOKTA) |
|---|---|---|
| s10/s12/s14 dönüş: aynalı doku dikişi | s10, s12, s14 | - |
| s1/s7/s8/s15/s16 dönüş: düz dokusuz şerit | s1, s8, s16 | s7, s15 |
| s9/s11/s13 dönüş: doku yapıştırma | s9, s11, s13 | - |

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
