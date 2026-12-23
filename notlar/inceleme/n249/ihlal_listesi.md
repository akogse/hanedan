# N249 ihlal listesi: kule ust uste kurali (yuva_yarar eksigi)

Kural (SERT, assert): iki yuva arasinda |dx| < 60 ise |dy| >= 150 - 24*|dx|/60 (dx=0: 150, dx=60: 126). Ondan sonra UYARI (onerilen): |dx| < 80 ise |dy| >= 180 - 54*|dx|/80.
Olcum dayanagi: `rapor.md` (gercek oyun, 844x390 + 667x375). Uretim: `python -X utf8 -E araclar/harita_paket.py --n249 notlar/inceleme/n249/tablo_yuvalar.json` (yuva_kule_assert.patch uygulandiktan sonra).

## ONAYLI (oyundaki TABLO): 34 duzen, SERT ihlal 0, yalniz uyari 12

| harita | yuva | SERT | ihlalli ciftler (a-b: dx,dy -> gereken dy) | uyari cift | tepe tasan yuva (y<294) |
|---|---|---|---|---|---|
| stage1_donus | 12 | uygun | - | 0 | - |
| stage1_tam | 12 | uygun | - | 0 | 2 |
| stage2_tam | 11 | uygun | - | 0 | - |
| stage3_tam | 13 | uygun | - | 0 | 6 |
| stage4_tam | 17 | uygun | - | 0 | - |
| stage5_tam | 17 | uygun | - | 1 | - |
| stage6_tam | 17 | uygun | - | 1 | 2,10,14 |
| stage7_tam | 19 | uygun | - | 0 | 8,11,15 |
| stage8_tam | 19 | uygun | - | 2 | - |
| stage2_donus | 11 | uygun | - | 0 | - |
| stage3_donus | 13 | uygun | - | 0 | - |
| stage5_donus | 17 | uygun | - | 1 | - |
| stage6_donus | 17 | uygun | - | 2 | 1,4,10,12,17 |
| stage7_donus | 19 | uygun | - | 0 | 4,7,10,12,15 |
| stage9_tam | 17 | uygun | - | 0 | - |
| stage10_tam | 15 | uygun | - | 0 | - |
| stage11_tam | 19 | uygun | - | 0 | 5,17 |
| stage14_tam | 20 | uygun | - | 2 | - |
| stage15_tam | 20 | uygun | - | 1 | 4,6,9,13 |
| stage16_tam | 21 | uygun | - | 2 | - |
| stage9_donus | 17 | uygun | - | 0 | - |
| stage10_donus | 18 | uygun | - | 0 | - |
| stage11_donus | 19 | uygun | - | 0 | - |
| stage12_donus | 20 | uygun | - | 0 | 3,6 |
| stage15_donus | 20 | uygun | - | 1 | - |
| stage16_donus | 21 | uygun | - | 0 | - |
| stage99_tam | 24 | uygun | - | 0 | 2,22 |
| kizilay_tam | 12 | uygun | - | 0 | - |
| stage4_donus | 17 | uygun | - | 0 | 2,8 |
| stage8_donus | 19 | uygun | - | 0 | 5,7,9 |
| stage12_tam | 20 | uygun | - | 1 | 5 |
| stage13_tam | 19 | uygun | - | 0 | - |
| stage13_donus | 19 | uygun | - | 1 | - |
| stage14_donus | 20 | uygun | - | 4 | 10,14 |

## BEKLEYEN (harita_tasarim, kol-harita): 30 duzen, SERT ihlal 26, yalniz uyari 1

| harita | yuva | SERT | ihlalli ciftler (a-b: dx,dy -> gereken dy) | uyari cift | tepe tasan yuva (y<294) |
|---|---|---|---|---|---|
| stage1_tam | 12 | IHLAL 3 | 1-4: 0,132 -> 150; 1-7: 36,132 -> 136; 3-10: 24,132 -> 140 | 0 | 4,8,11 |
| stage1_donus | 12 | IHLAL 4 | 1-5: 36,132 -> 136; 3-11: 24,132 -> 140; 5-8: 24,132 -> 140; 6-9: 24,132 -> 140 | 0 | 6 |
| stage2_tam | 12 | IHLAL 3 | 1-4: 36,132 -> 136; 1-8: 36,132 -> 136; 3-7: 12,132 -> 145 | 0 | 11 |
| stage2_donus | 12 | IHLAL 4 | 1-3: 0,132 -> 150; 1-7: 36,132 -> 136; 2-12: 36,132 -> 136; 4-9: 12,132 -> 145 | 0 | 11 |
| stage3_tam | 12 | IHLAL 1 | 10-11: 12,132 -> 145 | 1 | 6 |
| stage3_donus | 12 | IHLAL 1 | 9-10: 0,132 -> 150 | 0 | 7,9 |
| stage4_tam | 12 | IHLAL 2 | 1-5: 24,132 -> 140; 2-3: 0,132 -> 150 | 1 | 9,11,12 |
| stage4_donus | 12 | IHLAL 2 | 1-5: 24,132 -> 140; 2-3: 0,132 -> 150 | 1 | 9,11,12 |
| stage5_tam | 9 | IHLAL 1 | 7-9: 24,132 -> 140 | 1 | 1,2,3,5 |
| stage5_donus | 9 | IHLAL 1 | 7-8: 12,144 -> 145 | 0 | 1,2,3,4,5,6 |
| stage6_donus | 10 | uygun | - | 0 | 5,8 |
| stage7_donus | 10 | IHLAL 1 | 9-10: 0,132 -> 150 | 2 | 4 |
| stage8_tam | 9 | IHLAL 1 | 3-5: 0,132 -> 150 | 1 | 3,5 |
| stage8_donus | 9 | IHLAL 1 | 3-5: 0,132 -> 150 | 1 | 3,5 |
| stage9_tam | 11 | IHLAL 1 | 4-8: 0,132 -> 150 | 0 | 3,6 |
| stage9_donus | 11 | uygun | - | 0 | 4,5,8 |
| stage10_tam | 12 | IHLAL 1 | 1-4: 24,132 -> 140 | 0 | 8,12 |
| stage10_donus | 12 | IHLAL 1 | 1-4: 24,132 -> 140 | 0 | 8,12 |
| stage11_tam | 11 | IHLAL 1 | 3-7: 0,132 -> 150 | 0 | 5,8,9 |
| stage11_donus | 11 | IHLAL 1 | 3-7: 0,132 -> 150 | 0 | 5,8,9 |
| stage12_tam | 9 | IHLAL 3 | 2-7: 12,144 -> 145; 3-5: 0,132 -> 150; 4-8: 0,144 -> 150 | 2 | 4,6,9 |
| stage12_donus | 9 | IHLAL 3 | 2-7: 12,144 -> 145; 3-5: 0,132 -> 150; 4-8: 0,144 -> 150 | 2 | 4,6,9 |
| stage13_tam | 12 | IHLAL 4 | 1-3: 12,132 -> 145; 2-11: 36,132 -> 136; 5-9: 36,132 -> 136; 7-12: 36,132 -> 136 | 0 | - |
| stage13_donus | 12 | IHLAL 1 | 1-8: 36,132 -> 136 | 1 | - |
| stage14_tam | 12 | IHLAL 4 | 1-5: 12,132 -> 145; 2-6: 24,132 -> 140; 7-12: 12,132 -> 145; 11-12: 0,132 -> 150 | 2 | 5,10 |
| stage14_donus | 11 | IHLAL 3 | 2-6: 0,132 -> 150; 2-9: 0,144 -> 150; 4-9: 12,132 -> 145 | 1 | 6 |
| stage15_tam | 12 | IHLAL 1 | 10-12: 12,132 -> 145 | 2 | 6,7,9,12 |
| stage15_donus | 9 | uygun | - | 0 | 3,5,6,8 |
| stage16_tam | 12 | IHLAL 1 | 1-9: 24,132 -> 140 | 1 | 2,4,8,10 |
| stage16_donus | 8 | uygun | - | 1 | 1,2,6,8 |
