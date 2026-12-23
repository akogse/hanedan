# N280/N286 toplu G10c olcumu (kroki spec, MEVCUT yol+yuva; ZIP/yeniden uretim yok)

Her kale_buyutme icin: avlu_yasak=True (yol kapiya kesilir), G8g AYAK IZI min birim (>=60 gerekir; 112 raporlu), avlu kapi-yol ihlali (>20 px), avlu duvar bandina giren yuva sayisi (kalan = yuva - cakisan), kale tepesi/B+ bu olcumde YOK. `max 8yuva` = G8g ayak izi tamam VE (yuva - cakisan) >= 8 olan en buyuk carpan (yuva_min 8; mevcut yuvalar, yeniden paketleme YOK). Gerekli yol kisalmasi = kesilen yol uzunlugu (birim, en buyuk kol).

| set | yuva | max 8yuva | G8g ayak@1.0/1.2/1.4/1.7 | cakisan yuva@1.0/1.2/1.4/1.7 | yol kisalma@1.4 / @1.7 | avlu ihlali@1.7 |
|---|---|---|---|---|---|---|
| s1_tam | 12 | 1.7 | 118/130/143/155 | 0/0/1/1 | 157 / 190 | 1 |
| s1_donus | 12 | 1.7 | 118/130/143/155 | 0/0/1/1 | 157 / 190 | 1 |
| s2_tam | 12 | 1.7 | 117/123/123/108 | 0/0/1/2 | 136 / 142 | 1 |
| s2_donus | 12 | 1.7 | 117/123/123/108 | 0/0/1/2 | 136 / 142 | 1 |
| s3_tam | 12 | 1.7 | 119/127/140/154 | 1/1/1/2 | 146 / 178 | 1 |
| s3_donus | 12 | 1.7 | 116/127/137/154 | 0/1/1/1 | 149 / 181 | 1 |
| s4_tam | 12 | 1.7 | 108/110/111/99 | 0/0/0/2 | 135 / 149 | 1 |
| s4_donus | 12 | 1.7 | 108/110/110/98 | 0/0/0/2 | 136 / 149 | 1 |
| s5_tam | 9 | YOK | 118/126/140/154 | 4/4/4/5 | 146 / 176 | 0 |
| s5_donus | 9 | 1.4 | 118/115/130/137 | 1/1/1/2 | 1168 / 1138 | 0 |
| s6_donus | 10 | 1.7 | 122/135/146/158 | 0/0/1/2 | 161 / 185 | 1 |
| s7_donus | 10 | YOK | 112/115/80/94 | 3/3/4/5 | 349 / 431 | 0 |
| s8_tam | 9 | YOK | 97/196/219/263 | 5/5/8/9 | 1390 / 1393 | 0 |
| s8_donus | 8 | YOK | 93/100/113/135 | 4/5/7/8 | 1390 / 1393 | 0 |
| s9_tam | 11 | 1.7 | 83/95/111/146 | 1/1/1/2 | 18 / 0 | 0 |
| s9_donus | 8 | 1.7 | 115/127/139/154 | 0/0/0/0 | -133 / 0 | 0 |
| s10_tam | 12 | 1.7 | 119/141/157/171 | 0/0/0/1 | 181 / 202 | 1 |
| s10_donus | 12 | 1.7 | 119/141/157/166 | 0/0/0/1 | 181 / 202 | 1 |
| s11_tam | 11 | 1.7 | 119/127/140/153 | 1/1/1/1 | 151 / 178 | 1 |
| s11_donus | 10 | 1.7 | 119/127/140/153 | 1/1/1/1 | 151 / 178 | 1 |
| s12_tam | 9 | 1.7 | 93/82/219/264 | 0/0/0/0 | 5475 / 5513 | 0 |
| s12_donus | 9 | 1.7 | 93/82/219/264 | 0/0/0/0 | 5475 / 5513 | 0 |
| s13_tam | 12 | 1.7 | 115/128/140/150 | 0/0/1/3 | 157 / 191 | 1 |
| s13_donus | 12 | 1.7 | 115/124/136/150 | 0/0/0/2 | 157 / 191 | 1 |
| s14_tam | 12 | 1.7 | 115/129/137/152 | 2/2/2/2 | 141 / 168 | 0 |
| s14_donus | 11 | 1.7 | 115/129/137/152 | 0/0/0/0 | 141 / 168 | 0 |
| s15_tam | 12 | 1.7 | 123/135/147/159 | 0/1/1/2 | 163 / 182 | 1 |
| s15_donus | 9 | 1.2 | 123/135/144/159 | 1/1/2/3 | 163 / 183 | 1 |
| s16_tam | 12 | 1.7 | 117/129/142/150 | 2/3/3/3 | 153 / 172 | 0 |
| s16_donus | 11 | 1.7 | 117/128/141/149 | 0/1/1/1 | 153 / 172 | 0 |

Notlar:
- Olcum MEVCUT yol/yuva/ankraj ile (yeniden tasarim yok); avlu_arka=0.25, DOLULUK 0.80, ayak izi=sprite kutusunun alt %40. "avlu ihlali@1.7 = 1": ankraj sag kenarda (x~1750-1950) oldugundan avlu x1 > 2592 (tuval disi): ankraj sola alinmali. 
- "yol kisalma" cok buyuk (s5_donus 1168, s7_donus 349-431, s8 1390, s12 5475): yol kale avlusunun icinden geciyor/erken giriyor; bu setlerde kale buyurse YOL YENIDEN CIZILMELI (s9 v4 gibi), yalniz kisaltma yetmez.
- max 8yuva: ayak izi G8g tamam VE cakisan yuva cikarilinca >=8 kalan; yuva_min 9 olan setlerde (s5/s12/s15d) 9 aranmadi, 8 esigi kullanildi: s5_tam icin YOK (4 yuva avlu icinde).
- Yeni paketleme, B+ kale tepesi ve N280 sayfasi bu tabloda YOK.
