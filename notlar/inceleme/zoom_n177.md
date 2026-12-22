# N177/N178 savaş yakınlaştırma uçları

Kullanıcı (TestFlight 10.4): "savaşta iki parmakla uzaklaşınca ve yakınlaşınca görüntü hoşuma gitmedi"; ayrıntı: uzaklaşınca kenarlarda ızgara, yukarıdan aşağı inen çizgiler, buğulu, düşük kalite; yakında büyük sorun yok.
Araç: `python araclar/zoom_olcum.py <bölümler> <sınıflar> [--kare] [--etiket=x]` (headless Chrome, tuval px). Kareler: `notlar/inceleme/kullanici_gorsel/n177_b<bölüm>_<sınıf>_<uzak|varsayilan|yakin>_<once|sonra>.jpg` (+ `_kirpik_`). Ham veri: `zoom_olcum_once.json`, `zoom_olcum_tum_sonra.json`.

## ÖNCE (ölçüm, 932x430@3 = tuval 2796x1290; tablo 2304x1536 dünya birimi, doku 3072x2048)
| durum | ölçek | görüş (birim) | harita dışı şerit |
|---|---|---|---|
| EN UZAK, bölüm 8/13/14/16/32 | 0.60 | 4660x2150 | her yanda 707 px (%25; toplam %50) + üst/alt 184 px |
| EN UZAK, bölüm 1-7,9,11,15 | 0.71 | 3936x1816 | her yanda 580 px (%21) + 100 px |
| VARSAYILAN bölüm 8/13/14/16/32 | 1.00 | 2796x1290 | her yanda 246 px (%8,8) |
| VARSAYILAN bölüm 1 | 1.18 | 2362x1090 | 34 px |
| EN YAKIN (hepsi) | 2.03 | 1377x635 | 0 (ama doku 1:1 ölçeği 1.333: 1.52x büyütme, bulanık) |

Kök neden (DOĞRULANDI): dış şerit "gerilmiş piksel" değil; haritanın aynalanmış kopyası (`setupCamera` tablo dalı) 8x8 gradyan dörtgenle karartılıyordu. Kareler `n177_b14_932x430_uzak_once.jpg` + `_kirpik_sol_once.jpg`: baş aşağı aynalı dağlar (sağ üst 'sarkan' şekiller), karartma dilimlerinin dikey sınırları ('ızgara/inen çizgiler'), koyu buğulu zemin, sol üstte açık dikdörtgen leke. Ayrıca en uzak ölçek varsayılanın %60'ı olduğundan şerit toplam ekranın yarısı. Yakında: doku en çok 1.52x büyütülüyordu (`n177_b14_932x430_yakin_kirpik_once.jpg` yumuşak).

## SONRA (kod: `kaynak/oyun.js` setupCamera, setZoom, lastikOtur)
- EN UZAK = `kaplaZoom` (harita genişliği ekranı doldurur) → `minZoom = min(kapla, açılış)`.
- Açılış: oyun alanı bandı kaplada ≤%5 kesiliyorsa açılış = kapla (harita dışı 0); >%5 kesiliyorsa açılış bandı sığdıran ölçekte kalır (oyun alanı kesilmesin) ve yanlarda haritanın sol/sağ kenar rengi ortalamasından TEK RENK düz ara zemin (GEÇİCİ, B gelene dek: aynalama/gradyan/çizgi yok).
- EN YAKIN = doku 1:1: `maxZoom = max(açılış, doku_px / dünya_birimi / (ekran-css-px/tuval-px × dpr))` (932x430@3: 1.333; 4:3 iPad letterbox: 1.778; 16:9 960x540@2: 1.333).
- Lastik: parmak yakın sınırı aşınca en çok %6 direnerek fazla yakınlaşır, bırakınca 220 ms'de geri oturur. Uzak uçta lastik yok (aşım harita dışı gösterirdi; KARAR (çalışan): uzak uçta sert durma, çünkü 'harita dışı asla görünmez' ilkesi lastikten önce gelir).
- Geçişler: pinch hâlâ orantılı sürekli ölçek (basamak yok).

Tablo (932x430@3, `zoom_olcum_tum_sonra.json`; px = tuval px; 'ara zemin' = düz geçici şerit var):
| sınıf | bölüm | min | açılış | kapla | max | 1:1 | uzakta yan şerit px | uzakta üst/alt px | alan bandı | ara zemin |
|---|---|---|---|---|---|---|---|---|---|---|
| 932x430 | 1 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 2 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 3 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 4 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 5 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 6 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 7 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 8 | 1.000 | 1.000 | 1.214 | 1.333 | 1.333 | 246 | 0 | 1030 | evet |
| 932x430 | 9 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 10 | 1.060 | 1.060 | 1.214 | 1.333 | 1.333 | 177 | 0 | 972 | evet |
| 932x430 | 11 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 12 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 892 | hayır |
| 932x430 | 13 | 1.000 | 1.000 | 1.214 | 1.333 | 1.333 | 246 | 0 | 1030 | evet |
| 932x430 | 14 | 1.000 | 1.000 | 1.214 | 1.333 | 1.333 | 246 | 0 | 1030 | evet |
| 932x430 | 15 | 1.214 | 1.214 | 1.214 | 1.333 | 1.333 | 0 | 0 | 870 | hayır |
| 932x430 | 16 | 1.000 | 1.000 | 1.214 | 1.333 | 1.333 | 246 | 0 | 1030 | evet |
| 932x430 | 20 | 1.150 | 1.150 | 1.214 | 1.333 | 1.333 | 74 | 0 | 896 | evet |
| 932x430 | 24 | 0.971 | 0.971 | 1.214 | 1.333 | 1.333 | 280 | 0 | 1132 | evet |
| 932x430 | 28 | 0.971 | 0.971 | 1.214 | 1.333 | 1.333 | 280 | 0 | 1356 | evet |
| 932x430 | 32 | 1.000 | 1.000 | 1.214 | 1.333 | 1.333 | 246 | 0 | 1030 | evet |

Diğer oranlar (`zoom_olcum_sonra.json` ve ilk koşu): 844x390@3 kapla 1.099 (bölüm 1 şerit 0; 8/14/32 248 px ara zemin), 16:9 960x540@2 kapla 0.833 (bölüm 1/8/14/32 şerit 0; bölüm 28 192 px + 28 px üst/alt ara zemin), 4:3 1024x768@2 (letterbox 16:9, bölüm 1 şerit 0). En yakın hepsinde = doku 1:1 (tabloda max=1:1 sütunu).
Kareler: `n177_b{1,14,28,32}_{932x430,16x9_960x540}_{uzak,varsayilan,yakin}_sonra.jpg` (+ `n177_b14_932x430_yakin_kirpik_sonra.jpg`, `n177_b14_932x430_uzak_kirpik_sol_sonra.jpg`). Bölüm 1 en uzak: harita ekranı tam dolduruyor, şerit/aynalama yok. Bölüm 14 en uzak (=varsayılan): yanlarda 246 px düz kahve zemin, sert dikiş var (geçici; hâlâ 'harita dışı' sayılır).

## Bölüm 28 (ve 24) menüler arasına sığmıyor: ölçülü seçenekler (932x430, kullanılabilir yükseklik 1030 px)
Açılış tabanı 0.8 x kapla = 0.971 → o ölçekte 1061 birimlik bant sığar. Bant (alanY): bölüm 24 = 1132 (%6 kesik), bölüm 28 = 1356 (%22 kesik); bölüm 28 tam sığması için ölçek 0.76 gerekir (yanlarda ~490 px düz zemin).
- Seçenek 1 (ÖNERİLEN): bölüm 28 (ve 24) yerleşimini düzelt: yol girişi, kule yuvaları, kale bandı ≤ 1060 birim ve üst sınır ≥ 0 (`araclar/tablo_yerlesim.py`, `alanY` negatif = haritanın üstünden taşma). Ölçü: `zoom_olcum.py` alan bandı sütunu ≤ 1061. Sanat değişmez, kamera hep kapla'ya yakın kalır.
- Seçenek 2: taban 0.8 → 0.65 x kapla (yalnız bu iki bölüm): 28'de bant sığar, yanlarda ~490 px düz geçici zemin; harita 'küçük' ve ara zemin ekranın %35'i: ürün olarak kötü, önerilmez.
- Seçenek 3: kamera olduğu gibi (taban 0.971), %22 kesik pay kaydırılarak görülür: bugünkü uygulama; üst-alt hizalama kuralı düşmanın girişini üst çubuk altında tutar, taşan pay alt menü altında kalır (kale yakınındaki yuvalar çoğunlukla alt tarafta; erişilebilir).
Karar: şimdilik 3 (uygulamada), 1'in Paket 11c'ye isteği yazıldı.

## Kararlar
- KARAR (çalışan): bölüm 8,10,13,14,16,20,24,28,32 (932x430) açılışı bandı kesmemek için kapla'nın altında kalıyor; yanlarda düz ara zemin. Neden: kaplada oyun alanı %16-37 kesiliyor (kule yuvası/giriş menü altında); inceleyen onayı (nabız) ile.
- KARAR (çalışan): en uzak ölçek bu bölümlerde açılış ölçeğidir (daha uzağa gidilemez); eskiden 0.6x'e kadar gidilebiliyordu.
- Perf: nesne sayısı azaldı (8x8 gradyan dörtgen + 4 aynalı görüntü kalktı, 1 dikdörtgen geldi); kare maliyeti ölçülmedi (headless GPU yok), azalma beklenir; cihaz 60 fps doğrulaması: cihaz.

## Kör noktalar
- KTX2 cihaz dokusu: headless webp 3072 kullanıyor; cihazda KTX2 sıkıştırması (doku çözünürlüğü aynı, blok sıkıştırma) 1:1'de farklı görünebilir; 1:1 hesabı kaynak genişliğine göre. Cihazda doğrulat.
- dpr>3 cihazlar: `Math.min(dpr,3)` tuval ölçeği; hesapta `devicePixelRatio` serbest, 1:1 biraz uzaklaşır.
- Ölçülmeyen bölümler 17-23, 25-27, 29-31 ve 33+ (bu çalıştırmada); gerileme `t_zoom_uclari` yalnız 1/14/28 koşar. Bölüm 24/28 yerleşim bandı ayrı bulgu: `paket11/11c_goz_bulgulari.md`.
- Ara zemin tek renk; kenar renginden dikey olarak farklı bölgelerde (gökyüzü/zemin) dikiş görünür kalır (B ile kalkacak). Non-tablo (eski genis/aynalı) dalları bu görevde dokunulmadı (tablo dışı bölüm yok sanılıyor, doğrulanmadı).
- 'Göz turu neden bulmadı': kalibrasyon.md N177 bölümünde.

## Tarayıcı hissi (ANAYASA T4/T9 ek, `anayasa_kapsam.md`)
Ayrıntı `anayasa_kapsam.md` 'Tarayıcı hissi' bölümü.

## Tam ölçüm (bölüm 1-32 x 4 ekran sınıfı = 128 satır, `zoom_olcum_tum_sonra.json`)
- Hepsinde tablo var; en yakın ölçek > doku 1:1 olan satır yok; ara zemin olmadan dış şerit olan satır yok.
- En uzakta yan şerit (geçici düz ara zemin) olan bölümler: 932x430 = 8,10,13,14,16,18,20,22,24,26,27,28,29,30,31,32; 844x390 = aynı + 12; 16:9 960x540 = 22,24,26,28; 4:3 1024x768 = 22,26,28. Üst/alt şerit: 16:9'da 22,26,28; 4:3'te 28. Bu bölümler Paket 11c önceliğine eklendi: 18,22,26,27,29,30,31 (932x430'da kapla'da sığmıyor).
- `t_zoom_uclari` artık 932x430 (b1/14/28) + 844x390 ve 4:3 (b1/14) koşuyor: 0 bulgu.

## Ayarlar > Titreşim / Vibration (B13.1) — YAPILDI
`Ee.haptik` (varsayılan açık, `hk-ses` cihaz ayarı; kayıt dosyası biçimi değişmedi), `We()` kapalıyken çıkar, Ayarlar'da düğme (pencere 780 → 960 yüksek, yazı küçülmedi). Geçit `ayarlar` tr 932x430: ihlal 0 (ilk denemede 880'de dugme_cerceve 1 çıkmıştı, 960'a büyütüldü). BEKLEYEN'den `b13_titresim_ayari` çıktı, tavan 8; gerileme `titresim_anahtari_kodda`. Cihazda titreşimin gerçekten kesildiği doğrulanmalı. En (İngilizce) ayarlar karesi 880 sürümde alındı, 960 için yeniden alınmadı.

## kol-kapi (kk4) çakışma kontrolü
`git merge-tree HEAD kol-kapi`: temiz (kol-kapi'de henüz commit yok). kk4 çalışma dizininde oyun.js değişikliği yok (yalnız araclar/n179_*.py). Benim oyun.js bölgelerim: Ee/La/We (~7554-7845), settings() (~19806), setupCamera/setZoom/lastikOtur (~24070-24290), çeviri tabloları; kale konumu verisi/çizimi bunlarla örtüşmez.

## KALAN İŞLER
- Bölüm 33+ (varsa tablolu) ölçülmedi.
- Bölüm 28/24 seçenek 1 (yerleşim düzeltme) Paket 11c'de; karar sende.
- İngilizce Ayarlar karesi (960) geçitle yeniden alınmalı; Titreşim cihaz doğrulaması.
- Cihaz: KTX2 1:1 görünümü, iOS jestleri, 60 fps.

## N186: bölüm 33+ ve ek haritalar (zoom_olcum.py 33,34,99,199)

Bölüm 33 ve 34 oyunda savaş bölümü DEĞİL (SEFER 1-32; başlatma `stage.sonsuz` hatası veriyor): N179 notundaki "33-34 dönüş varyantları" ayrı bölüm değil, dönüş tabloları (harita_stageN_donus) olup 16 dönüş + 16 tam + Kızıl Ay + Sonsuz = 34 TABLO girdisinin hepsi `harita_denetim.py` ile statik ölçüldü (kenar sütunları). Tarayıcıyla ölçülen ek bölümler: 99 (Sonsuz, `harita_stage99_tam`) ve 199 (Kızıl Ay, `harita_kizilay_tam`).

| bölüm | sınıf | en uzak (minZoom) | açılış | en yakın | yan şerit px (en uzak) | alan bandı | kesik % (açılışta, kapla=zc) | ara zemin |
|---|---|---|---|---|---|---|---|---|
| 99 | 932x430 | 1.000 | 1.000 | 1.333 | 246 | [118, 1148] (1030) | 17.6 | var |
| 199 | 932x430 | 1.000 | 1.000 | 1.333 | 246 | [111, 1141] (1030) | 17.6 | var |
| 99 | 844x390 | 0.883 | 0.883 | 1.333 | 248.2 | [118, 1148] (1030) | 19.6 | var |
| 199 | 844x390 | 0.883 | 0.883 | 1.333 | 248.2 | [111, 1141] (1030) | 19.6 | var |
| 99 | 16x9_960x540 | 0.833 | 0.833 | 1.333 | 0 | [118, 1148] (1030) | 4.5 | yok |
| 199 | 16x9_960x540 | 0.833 | 0.833 | 1.333 | 0 | [111, 1141] (1030) | 4.5 | yok |
| 99 | 4x3_1024x768 | 1.185 | 1.185 | 1.778 | 0 | [118, 1148] (1030) | 0.0 | yok |
| 199 | 4x3_1024x768 | 1.185 | 1.185 | 1.778 | 0 | [111, 1141] (1030) | 0.0 | yok |

Yorum: 99 ve 199 bandı 1030; 4:3 ve 16:9'da kapla ile şeritsiz (kesik <=5), 19,5:9 (844x390) ve 932x430'da açılış zc'nin %88'inde -> yan düz ara zemin (21:9 daha fazla). Kesik >%5 olan: 99 ve 199 yalnız geniş ekranlarda (yan şerit, oyun alanı kesilmez). Bu iki harita 11c-3 yan şerit listesindedir (11c_plan.md Gün 5-6, "Sonsuz/Kızıl Ay").
