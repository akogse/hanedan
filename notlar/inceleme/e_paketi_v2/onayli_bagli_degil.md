# Onayli ama oyuna bagli olmayan haritalar (N282): gelen/ son onayli resim <-> TABLO img

Yontem: TABLO img asset (2x ise yariya) ile gelen/ en son surum SIFT eslesmesi; inlier/eslesme >= %90 -> bagli. E genisletilmis dokularda onayli resim dokunun icinde (olcek 1, kayma = pad).

| harita | TABLO img | son onayli (gelen/) | eslesme / inlier / oran | olcek | kayma | sonuc |
|---|---|---|---|---|---|---|
| stage1_donus | tablo_stage1_donus_e | harita01_donus.png | 2336 / 2278 / 0.975 | 1.0 | [-213.0, -142.5] | **BAGLI** |
| stage1_tam | tablo_stage1_tam_e | harita01_tam.png | 3181 / 3121 / 0.981 | 1.0 | [-456.0, -304.0] | **BAGLI** |
| stage2_donus | tablo_stage2_donus_e | harita02_donus.png | 3313 / 3270 / 0.987 | 1.0 | [-213.0, -142.5] | **BAGLI** |
| stage2_tam | tablo_stage2_tam_e | harita02_tam_v3.png | 3441 / 3399 / 0.988 | 1.0 | [-213.0, -142.0] | **BAGLI** |
| stage3_donus | tablo_stage3_donus | harita03_donus.png | 20 / 2 / 0.1 | 1.956 | [1582.5, 2692.2] | **BAGLI DEGIL** |
| stage3_tam | tablo_stage3_tam_e | harita03_tam_v3.png | 3557 / 3519 / 0.989 | 1.0 | [-213.0, -142.0] | **BAGLI** |
| stage4_donus | tablo_stage4_donus_boyali | harita04_donus_v2.png | 4492 / 4448 / 0.99 | 1.0 | [0.0, -0.0] | **BAGLI** |
| stage4_tam | tablo_stage4_tam_e | harita04_tam.png | 3528 / 3475 / 0.985 | 1.0 | [-213.0, -142.0] | **BAGLI** |
| stage5_tam | tablo_stage5_tam_e | harita05_tam.png | 3195 / 3154 / 0.987 | 1.0 | [-213.0, -142.0] | **BAGLI** |
| stage6_donus | tablo_stage6_donus_boyali | harita06_donus.png | 4674 / 4624 / 0.989 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage6_tam | tablo_stage6_tam_e | harita06_tam.png | 3485 / 3430 / 0.984 | 1.0 | [-213.0, -142.0] | **BAGLI** |
| stage7_donus | tablo_stage7_donus_boyali | harita07_donus.png | 4384 / 4356 / 0.994 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage7_tam | tablo_stage7_tam_boyali | harita07_tam.png | 4287 / 4255 / 0.993 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage9_tam | tablo_stage9_tam_boyali | harita09_tam.png | 4488 / 4438 / 0.989 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage10_donus | tablo_stage10_donus_yeni | harita10_donus.png | 4344 / 4324 / 0.995 | 1.0 | [-0.0, 102.5] | **BAGLI** |
| stage10_tam | tablo_stage10_tam_boyali | harita10_tam_v2.png | 4474 / 4437 / 0.992 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage11_tam | tablo_stage11_tam_boyali | harita11_tam.png | 4576 / 4524 / 0.989 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage13_donus | tablo_stage13_donus_yeni | harita13_donus.png | 4515 / 4491 / 0.995 | 1.0 | [-0.0, 102.5] | **BAGLI** |
| stage13_tam | tablo_stage13_tam_boyali | harita13_tam_v2.png | 4413 / 4356 / 0.987 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage14_tam | tablo_stage14_tam_boyali | harita14_tam.png | 4916 / 4875 / 0.992 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage15_donus | tablo_stage15_donus_boyali | harita15_donus.png | 4527 / 4500 / 0.994 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage15_tam | tablo_stage15_tam_boyali | harita15_tam_v2.png | 4759 / 4731 / 0.994 | 1.0 | [-0.0, -0.0] | **BAGLI** |
| stage16_tam | tablo_stage16_tam_boyali | harita16_tam.png | 4736 / 4697 / 0.992 | 1.0 | [0.0, -0.0] | **BAGLI** |

BAGLI DEGIL / sorunlu: stage3_donus
