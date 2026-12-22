# Kızıl Ay seti: yeniden üretim isteği (N156)

Ölçüm aracı: `python -E -P araclar/kule_siluet.py` (taban genişliği, taban bandı ve tam siluet örtüşmesi; kale kapı/köprü noktaları).
Hepsinde taban dairesi genişliği referansla eşit (±0,5 birim) ve ayak noktası referansın `xt` kaynak noktasıdır. Taban bandı örtüşmesi 18 kulenin 18'inde ≥%93. Tam siluet örtüşmesi ≥%92 yalnız ejder 1-2, ayaz 3 ve kale (%95,4).

## Siluet örtüşmesi < %92 (gövde tasarımı referanstan farklı; ölçek/ayak ile düzelmez)
| parça | referans | ne bozuk | tam siluet |
|---|---|---|---|
| kule_kisla_1/2/3 | kule_kisla_N | çatı üstünde iki heykel asker ve bayrak direği: referanstan %45-60 daha yüksek, silüet çok uzun | 0,73 / 0,70 / 0,74 |
| kule_firtina_2/3 | kule_firtina_N | gövde çok daha geniş (yan sancaklar), tepe küresi + yıldırım referansın üstüne taşıyor | 0,78 / 0,75 |
| kule_gozcu_1/2/3 | kule_gozcu_N | çatı ve korkuluk daha alçak/geniş, yanlarda sarkan sancaklar | 0,85 / 0,85 / 0,84 |
| kule_balista_1/2/3 | kule_balista_N | mancınık kolu ve kaide süsleri referanstan farklı açıda | 0,88 / 0,90 / 0,86 |
| kule_firtina_1, ejder_3, ayaz_1/2 | ilgili referans | küçük taşmalar | 0,85 / 0,91 / 0,91 / 0,91 |

İstenen: kışla ve fırtına için referans silüeti (yükseklik ≤ referans × 1,1, taşma yok) verilerek yeniden üretim; diğerleri oyunda sorun çıkarmazsa kalabilir.

## Sanat notları (inceleyen N156)
- **kule_firtina_1_kizilay**: referanstaki parlak beyaz kıvılcım halesi ve yukarı çıkan kalın yıldırım yok; küre çevresinde yalnız ince soluk yıldırım çizgileri var, açık zeminde neredeyse kayboluyor. Kimlik zayıf. İstek: referansla aynı kalınlıkta 3-4 yıldırım, küre çevresinde beyaz halo.
- **kule_ayaz_1/2/3_kizilay**: kızıl giydirme (kırmızı sancak, altın şerit) buz hissini azaltıyor: kristal parlaklığı ve kar/buz sarkıtları referanstan az. İstek: kızıl sancaklar kalsın, taş yüzeyde buz/kırağı ve mavi iç ışık referans düzeyinde.
- **Kalan pembe**: balista_3 tekerlek parmaklığı ve yay altında 3 küçük (≤4 px) soluk pembe-somon alan var (ham görselde zeminle karışmış). Ayrı yeniden üretim gerektirmez.

## Video
- **kizilay_isabet**: kare 0 siyah, kare 1-3 düz beyaz daire, kare 28-29 siyah. 0-3 ve 28-29 atıldı; kalan ilk iki kareye sıcak ton eşlemesi uygulandı (kalan 24 kare). Yeniden üretimde ilk kare doğrudan turuncu-sarı çekirdekle başlamalı.
- **kizilay_hale**: ilk-son kare farkı 0 (tam çözünürlükte ve sayfada). Her 3. kare alındı (31 kare, son kare = ilk).
- **kizilay_tac_giyme**: ffmpeg yok; mp4 olduğu gibi (5,1 MB, 1920x1080) kondu, webm üretilmedi. ffmpeg gelince 1280x720 H.264 (≈1,5 MB) + VP9 webm önerilir.
