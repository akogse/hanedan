# 11c-1c (a) Düzen tasarımı: s12 dönüş (bölüm 24) - G8
Araç: `araclar/duzen_tasarim.py [--yaz]` (veri `duzen_s12d.json`, kroki `kroki_s12d.png`: kahverengi yol, gri yuva, sarı kale avlusu). TABLO'ya YAZMAZ; yürüyüş/yuva/zor dokunulmadı.

## Tasarım
- 3 kol ekran DIŞINDAN girer (üst: üstten, orta: soldan, alt: alttan), her biri önce kısa bir giriş geriye-kıvrımı yapar, sonra ayrı şeritlerde (çaprazlamadan) x=1500'e kadar yatay zikzak kat eder (genlik 120, dalga 320). Kollar ekranın %65'inden sonra birleşir (x~1560).
- Birleşik yol hendek aralarından S kıvrımlarla (yukarı döngü, orta, aşağı döngü) sağdaki KÜÇÜK avluya iner. Kale boyu 440, ankraj (1880,700); avlu ekranın %2,6'sı (hedef <=%6).
- Yuvalar (5): (1360,390) (856,684) (800,348) (1234,684) (1122,348): şeritler arası dönemeç/kavşak boşluklarında; giriş koşusunda yuva yok.

## G8 ölçümü (statik, `yuva_yarar` kuralları)
| Madde | Sonuç | Hedef |
|---|---|---|
| G8a ilk menzil (en uzun menzil 410, elips) | ihlal 0; ilk menzile giriş yol mesafesi: üst 941, orta 1100, alt 941 birim (>=3 sn ve ilk %15: 687-737 birim). Yürüyüş hızı 58-135 birim/sn: **7-19 sn** sonra (hızlı birim 135: 7 sn) | >=3 sn ve ilk %15 |
| G8b alan | yol x aralığı 3-1904 + avlu: ekran genişliğinin %98'i | >=%85 |
| G8b avlu | %2,6 | <=%6 |
| G8b yol uzunluğu | üst 4916, orta 4578, alt 4802 birim | >=2,2xW=5069: **DÜŞÜK (%90-97)** |
| G8c | 5 yuva, okçu sev.1 görüşü min %12,2 ort %15,8; gereksiz 0, çakışan 0 | >=%8 |

## Açık noktalar (KARAR çalışan)
- Yol uzunluğu 2,2xW'ye %3-10 eksik: iki seçenek, ya giriş çıkıntıları büyütülür ya da kural W=görünür genişlik 2304 yerine kamera genişliği sayılır. Ben giriş çıkıntısını büyütmeyi öneririm (resim aşamasında ressamın zikzağı zaten uzatır); inceleyen karar verir.
- 5 yuva az görünür (kule sayısı 3 kol için 1,7/kol): greedy G8c eşiği (>=%8 ve önü kesilmez) sıkı; bot "yeter mi" cevabını verir. Yuva eklemek için eşik gevşetilmeli ya da şeritler arası aralık artırılmalı.
- KALAN (mesai/GPU, akşam): `bot32 24` ile 3 sn canavar ilk-vurulma anı ölçümü (statik tahmin yukarıda) ve b24 hedef bandı; yeni yol yürüyüş süresini değiştirdiği için TABLO.zor'a dokunmadan yuva sayısı/konum ayarlanır.
- 11c-1b klasörü `REDDEDILDI.md` ile işaretlendi.
