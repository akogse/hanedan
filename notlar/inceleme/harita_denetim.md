# Harita denetimi (N184, `python -E araclar/harita_denetim.py --yaz`)

Ölçülen: 34 savaş haritası (16 tam + 16 dönüş + Kızıl Ay + Sonsuz). Eşikler ve tanımlar `araclar/harita_denetim.py` başında. Tarayıcısız, yaklaşık 1 dakika.
Mandal: `araclar/harita_denetim_mandal.json` (bulgu sayısı artamaz; azalınca `--mandal` ile iner). `gerileme.py t` kapısı `harita_denetim` bayat ölçümü ve artışı kırmızı yapar.

## Özet (bulgu veren harita sayısı)

| bulgu | toplam | tam | dönüş |
|---|---|---|---|
| ayna/tekrar dikişi | 2 | 1 | 1 |
| sert kesik yol kenarı | 1 | 0 | 1 |
| düz dokusuz yol | 16 | 8 | 8 |
| yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji) | 26 | 13 | 13 |
| plaka-zemin karşıtlığı <3:1 | 34 | 18 | 16 |
| yol kale önüne boyalı bağlanmıyor (eriyor) | 12 | 5 | 7 |
| yan ara zemin / oyun alanı görüş dışı | 8 | 3 | 5 |

## Harita başına (tam ve dönüş ayrı)

| harita | tür | ayna | simetri | tekrar | ayna-kopya | sertlik | dokusuz | uyum (orta ölçek) | plaka min (kötü/n) | yol sonu | ankraj-bit | 4:3 yan px | 16:9 yan px | 19,5:9 yan px | 21:9 yan px | en az pay % | bulgular |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| stage1_donus | dönüş | 0.437 | 0.106 | 0.774 | 0.667 | 0.177 | 1.14 | -0.09 | 1.08 (11/11) | 1.232 | 55.7 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage2_donus | dönüş | 0.166 | 0.146 | 0.437 | 0.407 | 0.229 | 1.251 | 0.26 | 1.11 (9/9) | 1.562 | 100.0 | 0 | 0 | 0 | 0 | 8.1 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage3_donus | dönüş | 0.3 | 0.128 | 0.498 | 0.515 | 0.234 | 0.933 | -0.37 | 1.95 (12/12) | 1.209 | 14.0 | 0 | 0 | 0 | 0 | 7.9 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage4_donus | dönüş | 0.498 | 0.065 | 0.404 | 0.452 | 0.187 | 1.221 | -0.08 | 1.35 (12/12) | 0.799 | 9.8 | 0 | 0 | 0 | 0 | 4.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_donus | dönüş | 0.151 | 0.08 | 0.407 | 0.46 | 0.21 | 1.286 | 0.38 | 1.12 (9/9) | 0.85 | 96.4 | 0 | 0 | 0 | 0 | 9.2 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage6_donus | dönüş | 0.303 | 0.096 | 0.491 | 0.513 | 0.315 | 0.8 | -0.17 | 1.21 (10/10) | 1.065 | 12.0 | 0 | 0 | 46.9 | 120.1 | 10.5 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage7_donus | dönüş | 0.235 | 0.099 | 0.684 | 0.554 | 0.21 | 0.93 | -0.22 | 1.06 (10/10) | 1.202 | 25.1 | 2.4 | 84.0 | 253.2 | 300.0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_donus | dönüş | 0.176 | 0.107 | 0.511 | 0.481 | 0.236 | 1.045 | 0.06 | 1.11 (19/19) | 0.539 | 0.0 | 0 | 0 | 248.2 | 300.0 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage9_donus | dönüş | 0.328 | 0.113 | 0.457 | 0.441 | 0.265 | 1.195 | 0.08 | 1.05 (17/17) | 0.52 | 0.0 | 0 | 0 | 0 | 136.1 | -0.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage10_donus | dönüş | 0.295 | 0.086 | 0.542 | 0.513 | 0.244 | 0.711 | -0.46 | 1.67 (12/12) | 0.61 | 55.7 | 0 | 0 | 0 | 0 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage11_donus | dönüş | 0.313 | 0.106 | 0.36 | 0.366 | 0.21 | 0.947 | 0.27 | 1.05 (19/19) | 0.423 | 1.4 | 0 | 0 | 0 | 136.1 | -1.1 | düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage12_donus | dönüş | 0.27 | 0.087 | 0.541 | 0.537 | 0.271 | 0.767 | -0.15 | 1.05 (11/11) | 1.391 | 64.8 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage13_donus | dönüş | 0.171 | 0.104 | 0.633 | 0.429 | 0.22 | 0.897 | -0.47 | 1.5 (12/12) | 1.007 | 9.8 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage14_donus | dönüş | 0.609 | 0.244 | 0.714 | 0.746 | 0.244 | 2.124 | 1.22 | 1.19 (20/20) | 0.349 | 0.0 | 0 | 60.3 | 253.2 | 300.0 | -1.1 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| stage15_donus | dönüş | 0.291 | 0.125 | 0.607 | 0.556 | 0.232 | 0.811 | -0.21 | 1.05 (9/9) | 1.258 | 24.2 | 0 | 0 | 0 | 90.1 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage16_donus | dönüş | 0.445 | 0.081 | 0.554 | 0.54 | 0.217 | 1.355 | 0.24 | 1.09 (21/21) | 0.994 | 2.2 | 0 | 0 | 248.2 | 300.0 | -1.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| kizilay_tam | tam | 0.339 | 0.139 | 0.357 | 0.352 | 0.191 | 1.4 | 0.45 | 1.05 (12/12) | 0.797 | 2.2 | 0 | 0 | 248.2 | 300.0 | -0.0 | plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage1_tam | tam | 0.308 | 0.093 | 0.427 | 0.433 | 0.197 | 1.284 | 0.07 | 1.1 (11/11) | 1.022 | 76.9 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage2_tam | tam | 0.402 | 0.164 | 0.704 | 0.606 | 0.177 | 1.505 | 0.71 | 1.08 (12/12) | 1.101 | 38.6 | 0 | 0 | 0 | 0 | 8.0 | plaka-zemin karşıtlığı <3:1 |
| stage3_tam | tam | 0.267 | 0.122 | 0.49 | 0.446 | 0.233 | 0.735 | -0.1 | 1.53 (12/12) | 0.98 | 13.6 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage4_tam | tam | 0.492 | 0.079 | 0.419 | 0.418 | 0.182 | 1.087 | -0.27 | 1.68 (10/10) | 0.942 | 27.3 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage5_tam | tam | 0.409 | 0.2 | 0.582 | 0.53 | 0.18 | 1.041 | -0.13 | 1.29 (9/9) | 1.17 | 25.1 | 0 | 0 | 0 | 0 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage6_tam | tam | 0.265 | 0.128 | 0.431 | 0.395 | 0.26 | 0.911 | -0.07 | 1.27 (10/10) | 1.168 | 10.0 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage7_tam | tam | 0.257 | 0.134 | 0.44 | 0.493 | 0.194 | 1.049 | -0.37 | 1.08 (11/11) | 1.021 | 25.0 | 4.4 | 85.3 | 253.2 | 300.0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage8_tam | tam | 0.272 | 0.105 | 0.485 | 0.43 | 0.24 | 1.45 | 0.74 | 1.08 (13/13) | 0.983 | 74.1 | 0 | 0 | 0 | 0 | 7.8 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage9_tam | tam | 0.32 | 0.186 | 0.637 | 0.658 | 0.204 | 0.761 | -0.54 | 1.08 (11/11) | 1.142 | 26.3 | 0 | 74.8 | 253.2 | 300.0 | 7.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| stage10_tam | tam | 0.212 | 0.112 | 0.659 | 0.64 | 0.222 | 0.596 | -0.77 | 1.08 (11/11) | 0.743 | 26.4 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage11_tam | tam | 0.258 | 0.1 | 0.583 | 0.618 | 0.218 | 0.799 | -0.59 | 1.15 (10/10) | 0.889 | 9.2 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage12_tam | tam | 0.281 | 0.114 | 0.747 | 0.594 | 0.251 | 2.227 | 0.98 | 1.1 (10/10) | 0.986 | 94.8 | 0 | 0 | 0 | 0 | 8.9 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage13_tam | tam | 0.352 | 0.114 | 0.433 | 0.435 | 0.183 | 1.235 | 0.03 | 1.08 (12/12) | 0.948 | 16.6 | 0 | 0 | 0 | 0 | 8.0 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1 |
| stage14_tam | tam | 0.534 | 0.084 | 0.517 | 0.503 | 0.262 | 0.482 | -0.97 | 1.58 (12/12) | 1.154 | 27.2 | 0 | 0 | 0 | 125.4 | 7.8 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage15_tam | tam | 0.524 | 0.13 | 0.541 | 0.523 | 0.201 | 0.734 | -0.37 | 1.09 (12/12) | 0.904 | 10.4 | 0 | 0 | 0 | 0 | 8.1 | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1 |
| stage16_tam | tam | 0.585 | 0.097 | 0.653 | 0.583 | 0.262 | 0.559 | -0.67 | 1.05 (12/12) | 0.399 | 25.5 | 0 | 0 | 0 | 0 | 11.1 | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| stage99_tam | tam | 0.243 | 0.102 | 0.535 | 0.539 | 0.249 | 1.705 | 0.65 | 1.1 (15/15) | 1.106 | 82.6 | 0 | 0 | 0 | 0 | 7.9 | plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |

## En kötü 5 (bulgu sayısı + sapma)

| sıra | harita | bulgular |
|---|---|---|
| 1 | stage16_tam | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 2 | stage14_donus | ayna/tekrar dikişi, yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor), yan ara zemin / oyun alanı görüş dışı |
| 3 | stage6_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), sert kesik yol kenarı, düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |
| 4 | stage12_donus | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yol kale önüne boyalı bağlanmıyor (eriyor) |
| 5 | stage9_tam | yol dokusu zeminle uyumsuz (yapıştırma/düz şerit; DoG enerji), düz dokusuz yol, plaka-zemin karşıtlığı <3:1, yan ara zemin / oyun alanı görüş dışı |

## İnceleyen gözü ile ölçü karşılaştırması (kalibrasyon)

| göz bulgusu | ölçünün yakaladığı | kaçıran (KÖR NOKTA) |
|---|---|---|
| s10/s12/s14 dönüş: aynalı doku dikişi | s10, s12, s14 | - |
| s1/s7/s8/s15/s16 dönüş: düz dokusuz şerit | s1, s7, s8, s15, s16 | - |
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
