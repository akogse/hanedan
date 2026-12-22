# 11c-2 taban: şimdiki dönüş görselinde yol ekseni sapması (dünya birimi; tolerans p90 <= 16) — `harita_baglama.py --taban`

| harita | medyan | p90 | azami | örnek |
|---|---|---|---|---|
| s14 dönüş | 24.4 | 27.4 | 28.5 | 102 |
| s10 dönüş | 8.2 | 25.1 | 28.9 | 59 |
| s4 dönüş | 8.2 | 22.9 | 28.1 | 51 |
| s16 dönüş | 13.9 | 22.6 | 28.5 | 47 |
| s8 dönüş | 14.8 | 26.2 | 28.5 | 70 |
| s7 dönüş | 10.1 | 22.9 | 27.4 | 49 |
| s15 dönüş | 9.0 | 22.4 | 27.0 | 55 |
| s1 dönüş | 11.4 | 20.5 | 28.5 | 52 |
| s9 dönüş | 11.1 | 22.1 | 28.5 | 34 |
| s11 dönüş | 13.5 | 25.5 | 27.4 | 28 |
| s13 dönüş | 17.4 | 23.2 | 27.0 | 26 |

Not: azami sapma 27-29 birimde hep doyuyor (ölçüm penceresi/arama sınırı); p90 değerleri "tolerans (16) üstü" demektir, kesin büyüklük değil. Yeni görselde ölçü sentetik testle doğrulanmış aralıkta (<=28) çalışır.
