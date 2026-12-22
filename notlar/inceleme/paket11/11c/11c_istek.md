# Paket 11c: genişletilmiş savaş haritası (Çözüm B) — İLK 9 İSTEK (N183)

Karar (N178/N183): Çözüm A (kapla) 1-7, 9, 11, 12, 15'te yeterli. 8, 10, 13, 14, 16, 20, 24, 28, 32 için haritanın iki yanı genişletilmiş GÖRSEL gelecek. Kenar renginden düz ara zemin oyuncuya GİTMEZ: geçit `duz_ara_zemin` (bekleyen: B bekleniyor), `python araclar/gerileme.py --dagitim` ve `node araclar/www_hazirla.js` (mağaza paketi) ara zemin kullanan tablo varken KIRMIZI/DURUR (`araclar/ara_zemin_durumu.json`).

## Bölüm -> tablo eşlemesi (koddan: SEFER + haritaTam)
Bölüm 8, 20, 24, 28 seçim sonucuna göre iki olası dönüş tablosundan birini kullanır (7: 3|4, 19: 9|10, 23: 11|12, 27: 13|14); ölçümde (varsayılan seçim) şerit çıkaran tablo 1. öncelik listesine girdi, diğer seçenek 2. aşamada (aynı genişleme betikle). 10 = harita 6 (tam), 13 = 7 (tam), 14 = 8 (tam), 16 = 8 (dönüş), 32 = 16 (dönüş). Aynı görseli paylaşan bölümler tek istekte toplandı (tablo_stage4_donus: 7 ve 8; _stage10_donus: 19 ve 20; _stage12_donus: 23 ve 24; _stage14_donus: 27 ve 28).

## 1. aşama: 9 istek
Ölçüler zoom ölçümünden (`python araclar/harita_genislet.py --durum`; formül setupCamera'nın aynası, doğrulandı: 932x430 yan şerit 246 px = 164 mantıksal). Tablo 3072x2048 doku = 1536x1024 mantıksal (sw); her yana eklenen genişlik 'ex' MANTIKSAL piksel (= 2 doku pikseli = 1,5 dünya birimi). Gereken ex sütunu: 932x430 / 844x390 / 21:9 (1000x430) / 16:9 / 4:3. Önerilen ex = en yüksek gereken ve en az %12 (184 mantıksal = haritanın her yanda %12'si), 8'e yuvarlanmış.

| # | harita görseli (referans `ref/<ad>.jpg`, 1536x1024) | bölüm | alan bandı | gereken ex | ÖNERİLEN ex (her yana) | yeni dosya boyutu | canlı video |
|---|---|---|---|---|---|---|---|
| 1 | `tablo_stage6_tam` | 10 | 972 | 112 / 134 / 176 / 0 / 0 | **192** (384 px) | 3840x2048 | VAR (video+maske de genişler) |
| 2 | `tablo_stage7_tam` | 13 | 1030 | 164 / 187 / 232 / 0 / 0 | **232** (464 px) | 4000x2048 | VAR (video+maske de genişler) |
| 3 | `tablo_stage8_tam` | 14 | 1030 | 164 / 187 / 232 / 0 / 0 | **232** (464 px) | 4000x2048 | VAR (video+maske de genişler) |
| 4 | `tablo_stage4_donus` | 7,8 | 1030 | 164 / 187 / 232 / 0 / 0 | **232** (464 px) | 4000x2048 | - |
| 5 | `tablo_stage8_donus` | 16 | 1030 | 164 / 187 / 232 / 0 / 0 | **232** (464 px) | 4000x2048 | - |
| 6 | `tablo_stage10_donus` | 19,20 | 896 | 43 / 63 / 102 / 0 / 0 | **192** (384 px) | 3840x2048 | - |
| 7 | `tablo_stage12_donus` | 23,24 | 1132 | 256 / 282 / 331 / 116 / 0 | **336** (672 px) | 4416x2048 | - |
| 8 | `tablo_stage14_donus` | 27,28 | 1356 | 342 / 340 / 423 / 142 / 142 | **424** (848 px) | 4768x2048 | - |
| 9 | `tablo_stage16_donus` | 32 | 1030 | 164 / 187 / 232 / 0 / 0 | **232** (464 px) | 4000x2048 | - |

Kenar payı yüzdesi: ex / 1536. Örn. 232 = %15,1; 192 = %12,5; 336 = %21,9; 424 = %27,6 (her yana). En boy: yeni genişlik / 2048 (3840: 1,875; 4000: 1,953; 4768: 2,328). 21:9 ve 19,5:9 için hesaba katıldı. 4:3 yalnız 3 haritada şerit istiyor.
Bölüm 28 (tablo_stage14_donus, bant 1356): genişletme tek başına yetmez (alt/üst kesik %10'a iner); yerleşim ayrı bulgu (aşağıda, `zoom_n177.md`).

## İstem metni (her istek için; ChatGPT'ye referans görselle birlikte)
**Türkçe:**
> Ekteki oyun haritası görselini AYNEN koru (ortadaki hiçbir piksel, yol, kule yeri, kale, ışık, renk değişmesin). Görseli sol ve sağ yana, her yana {GENIŞLİK} piksellik (yaklaşık {YÜZDE}%) şeritle genişlet: aynı manzara aynı perspektif ve ışıkla sürsün; yol, nehir, kayalık, ağaç dili ve sis kesintisiz devam etsin, kenarlarda dikiş ya da ayna/simetri kopyası görünmesin. Yeni yol, yapı, kule yeri, kale, insan ya da yazı EKLEME. Çıktı: tek PNG, oran {ORAN} (yükseklik aynı, genişlik {YENİ_GENİŞLİK} px'e orantılı), mümkün olan en yüksek çözünürlük.

**English:**
> Keep the attached game-map image EXACTLY as is (no change to any pixel in the middle: roads, tower pads, castle, light, colour). Extend it to the left and right by {WIDTH} px (about {PERCENT}%) per side: continue the same landscape with the same perspective and lighting; roads, river, rocks, tree line and mist must flow seamlessly, no visible seam, no mirrored/symmetric copies. Do NOT add any new road, building, tower pad, castle, person or text. Output: a single PNG, aspect ratio {RATIO} (same height, width proportional to {NEW_WIDTH} px), highest resolution available.

Ad kuralı: `<harita_img>_genis.png` (örn. `tablo_stage6_tam_genis.png`), `notlar/inceleme/paket11/11c/gelen/` altına. Çözünürlük: betik yeni görseli (yeni genişlik x 2048) boyutuna ölçekler; yalnız yan şeritler kullanılır, merkez orijinalden gelir; model çıktısı 1:1 gelmeyebilir.

## Birleştirme planı (`araclar/harita_genislet.py`; hazır, sentetik testi yeşil)
1. `python araclar/harita_genislet.py --birlestir assets/<ad>.webp notlar/inceleme/paket11/11c/gelen/<ad>_genis.png assets/<ad>.webp.yeni --ex <ex> --feather 48 --hizala`
2. Orta alan (3072x2048) PİKSEL PİKSEL orijinal (yalnız dikişe bitişik 48 px'lik feather bandı yeni görselle yumuşak karışır, smoothstep); yan şeritlerin rengi dikiş bandından eşlenip uzaklaştıkça söner; `--hizala` model çıktısını ±%2 ölçek/±24 px kayma aramasıyla orijinale oturtur (özdeşlik yeterliyse dokunmaz).
3. Dikiş testi: `dikis_olc` dikişin iki yanındaki satır-ortalama parlaklık basamağı < 2/255 olmalı (sentetik: 0,17 / 0,11); ardından 1:1 göz kırpığı (dikiş bölgesi 400x400, göz turu).
4. Kodda: `TABLO[...]` girdisine `ex: <ex>` ekle (resim x=-ex*k'dan başlar; yuva/yol/kale koordinatları DEĞİŞMEZ; koordinat kaydırma isteyen akış için kaydırma = ex*1,5 dünya birimi, betik `kaydir_dunya` yazar). Canlı video+maske olan tablolarda (6/7/8 tam) video yalnız orta alana oturur (kod hazır); videonun/maskenin yan şeritleri canlı olmaz (yan şerit sabit resim).
5. KTX2/yeni webp üretimi (`araclar/ktx_uret.py`), `python araclar/harita_genislet.py --durum --yaz` (ara zemin listesi küçülür), `gerileme.py` + `zoom_olcum.py` ile 932x430/844x390/16:9/4:3 ölçümü: dış şerit 0 beklenir; `BEKLEYEN`'den `duz_ara_zemin` silinir, tavan 8'e iner.
6. Perf: genişlik 3072 -> 3840-4768 doku (+%25-55 doku belleği/tablo); `t_doku_birakma` ve bellek bütçesi (T4) ölçümü zorunlu; gerekirse yan şerit için yarı çözünürlük ayrı doku.

## 2. aşama (öncelik sırasıyla)
Diğer 25 tablo (ilk 8 bölüm ve seçim alternatifleri: tablo_stage3_donus, _stage9_donus, _stage11_donus, _stage13_donus ve bölüm 17-31 tam/dönüş tabloları; tablo_stage99_tam, tablo_kizilay_tam): 932x430/844x390'da A yeter; 21:9 için gereken ex 76,7 mantıksal (asgari %12 = 184 öner). Tam liste: `python araclar/harita_genislet.py --durum`.

## Ayrı bulgu: bölüm 24 ve 28 oyun alanı bandı
(önceki bölüm; `zoom_n177.md`.) `alanY` bölüm 24'te [-92, 1040] (tablo_stage12_donus), bölüm 28'de [-36, 1320] (tablo_stage14_donus); bant 1356 hiçbir ölçekte menüler arasına sığmaz. İstek: yerleşim yeniden düzenlensin (bant <= 1060, üst sınır >= 0).
