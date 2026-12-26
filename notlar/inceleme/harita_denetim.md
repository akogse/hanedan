# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)

Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.
Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.

## Özet (bulgu veren harita sayısı)

| bulgu | toplam | tam | dönüş |
|---|---|---|---|
| ayna/tekrar dikişi | 2 | 1 | 1 |
| sert kesik yol kenarı | 1 | 0 | 1 |
| düz dokusuz yol | 4 | 3 | 1 |
| yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) | 21 | 12 | 9 |
| plaka-zemin karşıtlığı <3:1 | 34 | 18 | 16 |
| yol kale önüne boyalı bağlanmıyor (eriyor) | 6 | 2 | 4 |
| yan ara zemin / oyun alanı görüş dışı | 5 | 3 | 2 |

## Harita başına (tam ve dönüş ayrı)

| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stage1_donus | dönüş | 0.359 | 0.122 | 0.771 | 0.653 | 0.175 | 1.219 | -0.05 | 1.08 (11/11) | 1.106 | 67.7 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_donus | dönüş | 0.155 | 0.11 | 0.442 | 0.408 | 0.231 | 1.99 | 0.57 | 1.05 (9/9) | 1.0 | 112.7 | 0 | 0 | 0 | 0 | 8.0 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_donus | dönüş | 0.28 | 0.126 | 0.494 | 0.52 | 0.238 | 1.038 | -0.19 | 2.22 (9/12) | 1.258 | 11.7 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage4_donus | dönüş | 0.509 | 0.065 | 0.462 | 0.444 | 0.182 | 1.477 | -0.08 | 1.35 (12/12) | 0.943 | 9.5 | 0 | 0 | 0 | 0 | 3.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_donus | dönüş | 0.224 | 0.081 | 0.496 | 0.694 | 0.213 | 1.197 | 0.37 | 1.15 (9/9) | 0.787 | 8.0 | 0 | 0 | 0 | 0 | 9.2 | plaka-zemin karşıtlığı <3:1 |
| stage6_donus | dönüş | 0.505 | 0.164 | 0.577 | 0.565 | 0.301 | 0.981 | 0.04 | 1.32 (10/10) | 0.988 | 112.9 | 0 | 0 | 26.1 | 96.6 | 9.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage7_donus | dönüş | 0.297 | 0.133 | 0.459 | 0.468 | 0.175 | 2.028 | 0.33 | 1.06 (10/10) | 1.054 | 14.3 | 0 | 0 | 95.5 | 175.1 | 12.4 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_donus | dönüş | 0.192 | 0.127 | 0.545 | 0.481 | 0.246 | 1.065 | 0.19 | 1.23 (10/10) | 1.042 | 24.1 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage9_donus | dönüş | 0.407 | 0.157 | 0.565 | 0.524 | 0.227 | 1.536 | 0.32 | 1.06 (10/10) | 1.031 | 23.3 | 0 | 0 | 0 | 0 | 8.1 | plaka-zemin karşıtlığı <3:1 |
| stage10_donus | dönüş | 0.203 | 0.058 | 0.442 | 0.456 | 0.238 | 1.222 | -0.12 | 2.1 (12/12) | 1.075 | 10.3 | 0 | 0 | 0 | 0 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_donus | dönüş | 0.288 | 0.111 | 0.377 | 0.391 | 0.189 | 1.198 | 0.44 | 1.16 (9/9) | 0.83 | 4.1 | 0 | 0 | 0 | 0 | 7.7 | plaka-zemin karşıtlığı <3:1 |
| stage12_donus | dönüş | 0.365 | 0.088 | 0.584 | 0.571 | 0.251 | 0.939 | -0.06 | 1.06 (11/11) | 0.813 | 11.7 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage13_donus | dönüş | 0.221 | 0.067 | 0.609 | 0.434 | 0.218 | 1.175 | 0.13 | 1.49 (12/12) | 0.842 | 17.0 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_donus | dönüş | 0.584 | 0.139 | 0.727 | 0.705 | 0.188 | 1.502 | 0.9 | 1.14 (11/11) | 1.064 | 9.4 | 0 | 0 | 0 | 0 | 1.3 | ayna/tekrar dikişi, plaka-zemin karşıtlığı <3:1 |
| stage15_donus | dönüş | 0.288 | 0.128 | 0.556 | 0.526 | 0.203 | 1.012 | -0.26 | 1.07 (8/8) | 1.091 | 236.5 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage16_donus | dönüş | 0.306 | 0.082 | 0.547 | 0.519 | 0.21 | 1.272 | 0.27 | 1.09 (12/12) | 0.821 | 7.1 | 0 | 0 | 0 | 0 | 7.6 | plaka-zemin karşıtlığı <3:1 |
| kizilay_tam | tam | 0.339 | 0.139 | 0.383 | 0.387 | 0.187 | 1.514 | 0.54 | 1.05 (12/12) | 1.008 | 20.2 | 0 | 0 | 248.2 | 300.0 | 0.2 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage1_tam | tam | 0.307 | 0.098 | 0.453 | 0.463 | 0.196 | 1.182 | 0.07 | 1.11 (11/11) | 0.98 | 89.0 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_tam | tam | 0.397 | 0.162 | 0.627 | 0.563 | 0.176 | 1.745 | 0.92 | 1.12 (12/12) | 0.964 | 8.9 | 0 | 0 | 0 | 0 | 8.7 | plaka-zemin karşıtlığı <3:1 |
| stage3_tam | tam | 0.268 | 0.121 | 0.528 | 0.483 | 0.235 | 0.742 | -0.1 | 1.55 (12/12) | 0.953 | 13.9 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage4_tam | tam | 0.516 | 0.076 | 0.445 | 0.453 | 0.175 | 1.134 | -0.22 | 1.68 (10/10) | 0.951 | 6.3 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_tam | tam | 0.422 | 0.213 | 0.586 | 0.545 | 0.186 | 1.101 | -0.07 | 1.35 (8/8) | 1.097 | 8.1 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage6_tam | tam | 0.312 | 0.125 | 0.455 | 0.428 | 0.241 | 1.102 | 0.34 | 1.36 (9/9) | 0.993 | 45.0 | 0 | 0 | 0 | 0 | 8.6 | plaka-zemin karşıtlığı <3:1 |
| stage7_tam | tam | 0.356 | 0.166 | 0.499 | 0.556 | 0.158 | 1.366 | -0.07 | 1.1 (10/10) | 1.002 | 13.4 | 0 | 0 | 95.5 | 175.1 | 12.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_tam | tam | 0.272 | 0.114 | 0.488 | 0.444 | 0.234 | 1.462 | 0.76 | 1.1 (13/13) | 0.988 | 9.1 | 0 | 0 | 0 | 0 | 7.9 | plaka-zemin karşıtlığı <3:1 |
| stage9_tam | tam | 0.311 | 0.198 | 0.5 | 0.488 | 0.171 | 0.995 | -0.07 | 1.7 (11/11) | 1.006 | 2.8 | 0 | 0 | 95.5 | 175.1 | 11.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage10_tam | tam | 0.342 | 0.07 | 0.395 | 0.398 | 0.161 | 1.215 | -0.04 | 1.08 (11/11) | 0.758 | 25.6 | 0 | 0 | 0 | 0 | 8.4 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage11_tam | tam | 0.267 | 0.099 | 0.516 | 0.433 | 0.156 | 1.08 | -0.13 | 1.14 (10/10) | 0.797 | 8.1 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage12_tam | tam | 0.473 | 0.11 | 0.752 | 0.633 | 0.255 | 2.311 | 0.94 | 1.08 (10/10) | 1.011 | 7.3 | 0 | 0 | 0 | 0 | 8.3 | plaka-zemin karşıtlığı <3:1 |
| stage13_tam | tam | 0.406 | 0.114 | 0.444 | 0.445 | 0.186 | 1.305 | 0.07 | 1.08 (12/12) | 0.94 | 23.6 | 0 | 0 | 0 | 0 | 8.7 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_tam | tam | 0.355 | 0.076 | 0.458 | 0.474 | 0.181 | 0.916 | -0.16 | 1.87 (12/12) | 1.063 | 24.0 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage15_tam | tam | 0.596 | 0.145 | 0.608 | 0.611 | 0.177 | 0.823 | -0.14 | 1.08 (12/12) | 1.031 | 10.4 | 0 | 0 | 0 | 0 | 8.5 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage16_tam | tam | 0.349 | 0.08 | 0.574 | 0.528 | 0.167 | 1.011 | -0.45 | 1.2 (12/12) | 0.919 | 11.2 | 0 | 0 | 0 | 0 | 11.6 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage99_tam | tam | 0.243 | 0.102 | 0.535 | 0.539 | 0.249 | 1.705 | 0.65 | 1.1 (14/14) | 1.106 | 82.6 | 0 | 0 | 0 | 0 | 6.9 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |

## En kötü 5 (bulgu sayısı + sapma)

| sıra | harita | bulgular |
|---|---|---|
| 1 | stage6_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 2 | stage15_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| 3 | stage3_tam | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| 4 | stage12_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| 5 | stage15_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |

## İnceleyen gözü ile ölçü karşılaştırması (kalibrasyon)

| göz bulgusu | ölçünün yakaladığı | kaçıran (KÖR NOKTA) |
|---|---|---|
| s10/s12/s14 dönüş: aynalı doku dikişi | s10, s12, s14 | - |
| s1/s7/s8/s15/s16 dönüş: düz dokusuz şerit | s1, s8, s15 | s7, s16 |
| s9/s11/s13 dönüş: doku yapıştırma | s13 | s9, s11 |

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
