# s11 (Fısıltılar Mezarlığı, bölüm 21, E iki giriş Y birleşimi) kroki önerisi: tutmadı

Taslak: `araclar/harita_tasarim/s11.json` (paketlenmedi). Tasarım: sol alttan giren ana kol + üst kenardan inip sol altta Y ile katılan ikinci kol; birleşen yol alt kenar boyunca doğuya, sağda tek geniş U ile batıya, kale üst orta.

## Neden tutmadı
- En iyi sonuç 6 yuva (hedef >=9-12) ve G8b kavis < 120. Kale üst orta olunca dönüş ayağı y~730'a iner; sağdaki U için bacaklar arası >=300 gerekir (iki 150 yarıçaplı köşe) ama yol y üst sınırı 990 -> alt bacak y>=1030 gerekir: ya U yarıçapı 125'e inip G8b kavis (ölçüm 92-110) bozuluyor ya da kale yukarı çıkıp kutusu ekran üstünü aşıyor.
- Yuva bölgesi x 639..1666: yalnız bacakların bu aralığa denk gelen kısmı yuva görüyor; Y birleşimi (sol alt) x<700'de kaldığı için yuvaya katkısı yok.
- 10+ denemede rastgele tırmanma bu çelişkiyi çözemedi.

## Alternatifler
1. s9'daki çalışan iskeleti (üst bacak doğuya, sağda aşağı, iki uzun dönüşle batıya, 11 yuva ihlalsiz) kullan; ikinci kolu sol kenarın alt yarısından yukarı çıkarıp ÜST bacağa Y ile katıl (doğuya akan tek bacak: yönler uyumlu). Kale sol orta kalır: s9 ile siluet benzerliği riski, bunu arazi (mezarlık yerine yan yana kuş bakışı kapı/yol düzeni) ve bacak oranlarını ters çevirerek (üst bacak kısa, alt bacak uzun) azalt.
2. Y'yi ortaya taşı: iki kol sol köşelerden girip x~900'de birleşsin, ardından s7'deki gibi kale altında kanca; kale 'merkez tepe'.
3. Kale konumunu 'sag orta'ya al (çok kullanılmış ama G8f 4+ konumu karşılıyor): U gerekmez, yol soldan sağa tek S ile gider.

## Hangi kural gevşemeli
- G8b kavis eşiği 120 -> 100 (yalnız iki köşe için) ya da yol y üst sınırı 990 -> 1010 (alt kenar bandı).
- ya da 'kale konumu çeşitliliği' tercihi (üst orta yerine kullanılmış sağ orta).

## G8g notu (N241)
Yol kale sprite kutusunun HER yerinden >= 60 px (113 birim) uzak durmalı (yalniz kapi koprusunde birlesir; kale ankrajinin 220 birimlik yaricapi serbest). Bu oneriyi uygularken ust/yan bacaklari kale kutusundan en az 113 birim uzak tut (`harita_paket.py --olc` g8g). Bkz. anayasa_G8g_onerisi.md.
