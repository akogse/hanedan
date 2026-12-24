# N306 (4): UYARI ciftleri, oyun-ici DOLU KULE karesi (844x390, tum plakalar kuleli) + ust kule gorunurluk + dokunma
Arac: araclar/n306_uyari_kare.py (tek chromium; taban/ust/alt/dolu 4 kare; gorunur% = |U\L|/|U| piksel farki; dokunma: ust kulenin en buyuk gorunur parcasinin ortasina mouse tikla, Battle.menu acildi mi + dogru kuleye mi). Kareler: uyari_<harita>_<a>_<b>.jpg (sari halka ust plaka, mavi alt plaka, kirmizi kare tik noktasi), .json.
Esik: ust kule >= %58 gorunur VE tik dogru kuleye menu aciyor -> KALIR.
**Numara notu**: cift numaralari TABLO yuva sirasidir (n303 UYARI listesi). Koordinatorun verdigi h04d (2,5), h09t (4,10), h07t (6,7) TABLO'da UYARI cifti DEGIL (h09t/h07t'de UYARI yok; h04d'nin UYARI'si (8,10)): kol A kendi indeksi/resim ya da plaka-tasima SONRASI numara kullanmis olabilir. h13d (595,854) icin koordinat verildi, TABLO'da UYARI yok; adayin ciftini bilmiyorum.

| harita | cift (ust,alt) | ust kule gorunur | tik | hukum |
|---|---|---|---|---|
| h10d | (11,9) dx54 dy129 | %92,3 (5,5 sn/esik 90 yeniden kosuldu) | menu acildi, dogru kule | KALIR |
| h15t | (6,7) dx0 dy178 | %97,6 (ilk iki kosuda sis/toz piksellerle yanlis %27-78: esik 90 + 5,5 sn bekleme ile duzeltildi) | dogru kule | KALIR |
| h13t | (1,3) dx6 dy154 | %88,6 (yeniden) | dogru kule | KALIR |
| h13d | (3,9) dx31 dy159 | %89,7 (yeniden) | dogru kule | KALIR |
| h13d | (6,11) dx12 dy154 | %90,5 (yeniden) | dogru kule | KALIR |
| h04d | (8,10) dx4 dy152 | %89,0 | dogru kule | KALIR |
Not: h15t ve h04d(8,10) ile birlikte altisi 5,5 sn bekleme + esik 90 ayariyla (sis/toz kirintisi sayilmaz) kosuldu; h10d, h13t, h13d x2 yeniden kosuldu, hukumler degismedi.
Tasima onerisi gelmedi (kol A gecerli aday bulamadi); TASI env'i ile deneme override hazir: TASI="9:x,y" ETIKET=deneme python araclar/n306_uyari_kare.py <harita> a,b.
Yani 6 UYARI cifti: hepsi KALIR (ust kule >= %58 gorunur ve tiklanabilir).
