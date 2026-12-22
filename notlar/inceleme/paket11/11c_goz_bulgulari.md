# Paket 11c — görsel istekleri (N177/N178)

## B: genişletilmiş savaş haritası (zoom ölçümüyle gerekçeli)
Kod tarafı (N177) yanlardaki aynalı/gradyan dolguyu kaldırdı; geniş ekranda (932x430, 844x390) oyun alanı bandını sığdırmak için açılış ölçeği haritadan küçük kalan bölümlerde yanlarda GEÇİCİ düz ara zemin görünüyor (her yanda 246 px / 932x430, 248 px / 844x390). Gerçek çözüm: haritanın kendisi geniş.

- İstek: tablo görseli iki yana çizilerek genişletilmiş; her yanda en az %12 (toplam ~%124), orta alan piksel piksel aynı; geniş ekran için ~3600x2048 (şimdi 3072x2048; dünya 2304x1536 birim). Yön: mevcut yol/kale/kule yuvası yerleşimi değişmez.
- Tam ölçümle (4 sınıf x 32 bölüm) eklenen bölümler: 18, 22, 26, 27, 29, 30, 31 (932x430'da geçici düz şerit; 22/26/28 16:9'da ve 28 4:3'te üst/alt şerit de var).
- Öncelik (bandı zc'de %5'ten fazla kesen bölümler, 932x430'da ölçüldü): 8, 13, 14, 16, 32, 24, 28 (ve ölçülmemiş bölüm 17-31'in aynı sınıfı); sonra ilk 8 bölüm (1-7, 9: şu an zc'de çalışıyor, genişletme yalnız 4:3/geniş cihazlarda payı artırır).
- En yakın zoom doku 1:1'e indirildi (1.333 dünya/ekran birimi, 932x430@3). Daha yakın yakınlaşma isteniyorsa doku çözünürlüğü yükselmeli: 4096x2731 (dünya birimi başına 1.78 piksel) → 1:1 ölçek 1.78'e çıkar. İstek: bölüm başına 4096 genişlikli tablo (bellek/KTX2 etkisi önce ölçülmeli: tablo başına ~+%78 doku belleği).

## Ayrı bulgu: bölüm 24 ve 28 oyun alanı bandı
`alanY` (yerleşim bandı) bölüm 24'te [-92, 1040], bölüm 28'de [-36, 1320] (bölüm 10: [-92, 880], 12: [-2, 890]). Negatif üst sınır = yol/kule yuvası haritanın üst kenarından taşıyor ya da kenara değiyor; bölüm 28'in bandı 1356 birim (öteki bölümler 870-1030): hiçbir ölçekte menüler arasına sığmıyor (932x430'da zc'de %37 kesik). İstek: bölüm 24 ve 28 yerleşimini (araclar/tablo_yerlesim.py) bandı ≤ 1030 birim ve üst sınırı ≥ 0 olacak şekilde yeniden düzenle; kod alanı (kamera) bunları kendiliğinden çözemez.
