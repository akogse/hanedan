# kale_tint: kale sprite'i ortam isigi uyumu (otomatik: araclar/kale_tint.py)

Hedef luminans orani kale/cevre = 1.1 (okunur aralik 1.0-1.5). Halka = kale kutusunun 1.5 kati, kale ayak izi haric tablo pikselleri.
Phaser tint yalniz koyultur (kanal <= 1); kale cevreden zaten koyuysa tint 0xffffff (degisiklik yok). "once/sonra" = kale luminansi / cevre luminansi.
p90 = kale / cevre 90. yuzdelik luminans orani (parlak vurgularin oyuncak gorunumu icin). 
Mevcut havasi tinti (gece/kis/firtina, doku yoksa) kaleTint ile CARPILIR. Olcum kale_buyuk ana dokusu uzerindendir (hasar varyantlari ayni ton).

| bolum(ler) | tablo | kale dokusu | cevre lum | kale lum | once | sonra | p90 once | p90 sonra | R/B cevre | R/B kale | R/B sonra | oneri kaleTint |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | tablo_stage1_tam | kale_buyuk | 89 | 99 | 1.11 | 1.10 | 1.22 | 1.21 | 1.48 | 1.61 | 1.54 | 0xf2fffc |
| 2 | tablo_stage2_tam | kale_buyuk | 99 | 99 | 1.00 | 0.95 | 1.26 | 1.21 | 1.97 | 1.61 | 1.78 | 0xfff1e7 |
| 3 | tablo_stage1_donus | kale_buyuk_gece | 56 | 55 | 0.99 | 0.91 | 1.10 | 1.01 | 0.40 | 0.71 | 0.53 | 0xbff6ff |
| 4 | tablo_stage2_donus | kale_buyuk_firtina | 77 | 62 | 0.81 | 0.64 | 1.03 | 0.82 | 0.62 | 1.23 | 0.87 | 0xb5cdff |
| 5 | tablo_stage3_tam | kale_buyuk | 109 | 99 | 0.91 | 0.79 | 1.11 | 0.97 | 1.02 | 1.61 | 1.28 | 0xcbe4ff |
| 6 | tablo_stage4_tam | kale_buyuk | 113 | 99 | 0.87 | 0.81 | 0.96 | 0.90 | 1.11 | 1.61 | 1.33 | 0xd3f6ff |
| 7 | tablo_stage3_donus | kale_buyuk_kis | 118 | 138 | 1.17 | 1.09 | 1.36 | 1.26 | 0.60 | 0.84 | 0.71 | 0xd7f2ff |
| 8 | tablo_stage4_donus | kale_buyuk_gece | 74 | 55 | 0.75 | 0.73 | 1.02 | 0.99 | 0.65 | 0.71 | 0.68 | 0xe4ffed |
| 9 | tablo_stage5_tam | kale_buyuk | 83 | 99 | 1.19 | 1.10 | 1.39 | 1.28 | 1.34 | 1.61 | 1.47 | 0xe6ecfc |
| 10 | tablo_stage6_tam | kale_buyuk | 76 | 99 | 1.30 | 1.10 | 1.65 | 1.40 | 1.15 | 1.61 | 1.36 | 0xc2dfe5 |
| 11 | tablo_stage5_donus | kale_buyuk_firtina | 76 | 62 | 0.82 | 0.64 | 1.05 | 0.82 | 0.82 | 1.23 | 1.00 | 0xd0bfff |
| 12 | tablo_stage6_donus | kale_buyuk_kis | 118 | 138 | 1.17 | 1.10 | 1.55 | 1.46 | 0.82 | 0.84 | 0.83 | 0xeef1f2 |
| 13 | tablo_stage7_tam | kale_buyuk | 89 | 99 | 1.11 | 1.03 | 1.48 | 1.37 | 2.16 | 1.61 | 1.86 | 0xffe6dc |
| 14 | tablo_stage8_tam | kale_buyuk | 74 | 99 | 1.33 | 1.10 | 1.54 | 1.27 | 1.84 | 1.61 | 1.72 | 0xe2cdd4 |
| 15 | tablo_stage7_donus | kale_buyuk | 82 | 99 | 1.20 | 1.10 | 1.44 | 1.32 | 1.87 | 1.61 | 1.74 | 0xf3e6e1 |
| 16 | tablo_stage8_donus | kale_buyuk_firtina | 73 | 62 | 0.85 | 0.72 | 1.06 | 0.90 | 0.81 | 1.23 | 1.00 | 0xcfd9ff |
| 17 | tablo_stage9_tam | kale_buyuk | 68 | 99 | 1.45 | 1.10 | 1.74 | 1.31 | 1.50 | 1.61 | 1.55 | 0xc3c0ca |
| 18 | tablo_stage10_tam | kale_buyuk | 104 | 99 | 0.95 | 0.92 | 1.09 | 1.06 | 1.36 | 1.61 | 1.48 | 0xe5fffa |
| 19 | tablo_stage9_donus | kale_buyuk_gece | 57 | 55 | 0.97 | 0.69 | 1.32 | 0.96 | 2.49 | 0.71 | 1.33 | 0xffa788 |
| 20 | tablo_stage10_donus | kale_buyuk_kis | 122 | 138 | 1.13 | 1.10 | 1.36 | 1.32 | 0.73 | 0.84 | 0.78 | 0xedf9ff |
| 21 | tablo_stage11_tam | kale_buyuk | 73 | 99 | 1.34 | 1.07 | 1.54 | 1.22 | 0.43 | 1.61 | 0.83 | 0x84e0ff |
| 22 | tablo_stage12_tam | kale_buyuk | 78 | 99 | 1.27 | 1.10 | 1.49 | 1.30 | 2.83 | 1.61 | 2.13 | 0xf7d7ba |
| 23 | tablo_stage11_donus | kale_buyuk_firtina | 77 | 62 | 0.81 | 0.71 | 1.08 | 0.95 | 0.91 | 1.23 | 1.06 | 0xdbe1ff |
| 24 | tablo_stage12_donus | kale_buyuk_kis | 102 | 138 | 1.36 | 1.10 | 1.39 | 1.13 | 0.80 | 0.84 | 0.82 | 0xcdcfd3 |
| 25 | tablo_stage13_tam | kale_buyuk | 107 | 99 | 0.92 | 0.87 | 1.10 | 1.04 | 2.01 | 1.61 | 1.80 | 0xffede4 |
| 26 | tablo_stage14_tam | kale_buyuk | 89 | 99 | 1.10 | 0.95 | 1.32 | 1.14 | 1.12 | 1.61 | 1.34 | 0xd5dcff |
| 27 | tablo_stage13_donus | kale_buyuk_gece | 67 | 55 | 0.82 | 0.81 | 1.15 | 1.14 | 0.78 | 0.71 | 0.75 | 0xfdfff0 |
| 28 | tablo_stage14_donus | kale_buyuk_firtina | 79 | 62 | 0.78 | 0.60 | 1.05 | 0.81 | 0.78 | 1.23 | 0.98 | 0xcbbcff |
| 29 | tablo_stage15_tam | kale_buyuk | 89 | 99 | 1.10 | 1.04 | 1.31 | 1.24 | 2.30 | 1.61 | 1.92 | 0xffedd5 |
| 30 | tablo_stage16_tam | kale_buyuk | 75 | 99 | 1.31 | 0.87 | 1.56 | 1.04 | 0.82 | 1.61 | 1.15 | 0xb69fff |
| 31 | tablo_stage15_donus | kale_buyuk | 86 | 99 | 1.15 | 1.04 | 1.33 | 1.21 | 1.26 | 1.61 | 1.42 | 0xe1e8ff |
| 32 | tablo_stage16_donus | kale_buyuk_firtina | 82 | 62 | 0.76 | 0.55 | 1.06 | 0.77 | 0.84 | 1.23 | 1.02 | 0xd3abff |

Not: bolum 24 (harita_stage12_donus, DENEME) icin deger TABLO'ya yazildi; digerleri yalniz oneri (onay sonrasi).
