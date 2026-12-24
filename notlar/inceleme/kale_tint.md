# kale_tint: kale sprite'i ortam isigi uyumu (otomatik: araclar/kale_tint.py)

Hedef luminans orani kale/cevre = 0.67 (okunur aralik 1.0-1.5). Halka = kale kutusunun 1.5 kati, kale ayak izi haric tablo pikselleri.
Phaser tint yalniz koyultur (kanal <= 1); kale cevreden zaten koyuysa tint 0xffffff (degisiklik yok). "once/sonra" = kale luminansi / cevre luminansi.
p90 = kale / cevre 90. yuzdelik luminans orani (parlak vurgularin oyuncak gorunumu icin). 
Mevcut havasi tinti (gece/kis/firtina, doku yoksa) kaleTint ile CARPILIR. Olcum kale_buyuk ana dokusu uzerindendir (hasar varyantlari ayni ton).

| bolum(ler) | tablo | kale dokusu | cevre lum | kale lum | once | sonra | p90 once | p90 sonra | R/B cevre | R/B kale | R/B sonra | oneri kaleTint |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 24 | tablo_stage12_donus | kale_buyuk_kis | 115 | 138 | 1.20 | 0.67 | 1.38 | 0.77 | 0.76 | 0.84 | 0.78 | 0x8b8f96 |

Not: bolum 24 (harita_stage12_donus, DENEME) icin deger TABLO'ya yazildi; digerleri yalniz oneri (onay sonrasi).
