# Paket 11a: yeniden üretim isteği (N164-4)

Ölçüm: `python -E -P araclar/p11a_gorunurluk.py` (932x430@3 = 2796x1290 kırpığı, ADD karışım, kaplama = eklenen ışığı >= 10/255 olan piksel oranı).

| ambiyans | alfa/ölçek | kaplama | parçacık kontrastı koyu zemin (35) | açık zemin (170) | tepe ek |
|---|---|---|---|---|---|
| amb_kul | 1.0 / 1.0 | %0.46 | 0.70 | 0.14 | 167/255 |
| amb_kul | 1.0 / 1.6 | %0.50 | 0.70 | 0.14 | 123/255 |
| amb_toz | 1.0 / 1.0 | %0.14 | 0.68 | 0.14 | 208/255 |
| amb_toz | 1.0 / 1.6 | %0.16 | 0.67 | 0.14 | 190/255 |

Sonuç: karışım şiddeti zaten tavanda (ADD'de alfa 1'in üstü yok); ölçeği büyütmek parçacığı seyreltir, kaplamayı artırmaz. Koyu zeminde (savaş, harita, pencere içi lacivert) nokta okunuyor; açık zeminde (parşömen, krem plaka) kontrast 0.14 ile görünmez. Telefonda oyun içi görüntüde kül 15-20, toz 5-8 nokta seçilebiliyor: "hava canlı" hissi vermek için seyrek.

## İstek
- **amb_kul**: parçacık sayısı ~3-4 kat, çekirdek parlaklığı daha yüksek (en az 200/255 tepe, şu an kaynakta 232 ama çoğu 90 civarı), çap 2-3 px yerine ~4-6 px (1920x1080 kaynakta), yavaş yükselen kor kırmızısı ve gri karışık. Kaplama hedefi %1,5-2.
- **amb_toz**: aynı: ~4 kat sayı, 4-6 px yumuşak çekirdek, ışık huzmesinde parlayan türde. Kaplama hedefi %0,6-1.
- İkisi de açık zemin için ayrı sürüm GEREKMEZ (ADD açıkta zaten görünmez); parşömen ekranlarında ambiyans kapalı kalır.
- Döngü ilk-son kare farkı 0 kalmalı; çözünürlük 1920x1080, siyah zemin.
