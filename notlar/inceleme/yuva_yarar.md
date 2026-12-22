# Yuva yararlılık denetimi (N187/N188)

`python -E araclar/yuva_yarar.py --yaz`. Menzil kodtan (`oe`): archer 300-345, barracks 230-250, fire 280-310, frost 285-320, ballista 330-365, storm 290-315, eagle 380-410, alchemist 280-310, rune 260-300. Yuva = TABLO.spots (maden yuvaları ayrı, denetim dışı). Okçu sev.1 menzilinde (elips, dy*1,15) yolun yüzdesi; kışla toplanma noktası = yola menzil+90 içinde.

EŞİK (kullanıcı/inceleyen): kışla toplanma noktası yola ulaşamıyor ya da okçu menzilinde yolun <%8'i = **GEREKSIZ**. Plaka çakışması: iki yuva elipsi 245x113 (plaka+20) içinde = **ÇAKIŞMA**.

| harita | yuva | maden | yol birim | GEREKSIZ | ÇAKIŞAN çift | okçu %% min / med | gereksiz yuva no |
|---|---|---|---|---|---|---|---|
| harita_stage1_donus | 12 | 0 | 3816 | 0 | 0 | 11.9 / 14.5 | - |
| harita_stage1_tam | 12 | 0 | 2784 | 1 | 0 | 3.4 / 21.6 | 10 |
| harita_stage2_tam | 11 | 0 | 2472 | 4 | 0 | 0.0 / 13.6 | 3, 6, 8, 11 |
| harita_stage3_tam | 13 | 0 | 4272 | 1 | 0 | 6.7 / 14.6 | 13 |
| harita_stage4_tam | 17 | 2 | 3696 | 3 | 2 | 5.8 / 17.5 | 13, 16, 17 |
| harita_stage5_tam | 17 | 0 | 2304 | 6 | 0 | 0.0 / 20.8 | 2, 4, 9, 12, 15, 17 |
| harita_stage6_tam | 17 | 0 | 3528 | 4 | 6 | 0.0 / 19.0 | 2, 3, 6, 15 |
| harita_stage7_tam | 19 | 0 | 3768 | 5 | 4 | 0.0 / 14.6 | 2, 14, 15, 18, 19 |
| harita_stage8_tam | 19 | 0 | 3528 | 6 | 2 | 0.0 / 13.6 | 5, 10, 11, 16, 17, 19 |
| harita_stage2_donus | 11 | 0 | 2352 | 1 | 0 | 5.1 / 24.5 | 11 |
| harita_stage3_donus | 13 | 0 | 4080 | 1 | 0 | 4.1 / 18.8 | 13 |
| harita_stage5_donus | 17 | 0 | 2712 | 8 | 4 | 0.0 / 23.0 | 1, 6, 9, 12, 14, 15, 16, 17 |
| harita_stage6_donus | 17 | 0 | 3384 | 5 | 6 | 0.0 / 16.3 | 1, 4, 8, 10, 17 |
| harita_stage7_donus | 19 | 0 | 4368 | 4 | 5 | 0.0 / 12.6 | 1, 17, 18, 19 |
| harita_stage9_tam | 17 | 0 | 2208 | 3 | 7 | 0.0 / 21.7 | 1, 6, 16 |
| harita_stage10_tam | 15 | 0 | 3864 | 3 | 2 | 0.0 / 16.1 | 1, 3, 15 |
| harita_stage11_tam | 19 | 0 | 3336 | 3 | 4 | 0.0 / 17.3 | 5, 7, 18 |
| harita_stage14_tam | 20 | 0 | 3432 | 6 | 6 | 0.0 / 14.0 | 5, 14, 17, 18, 19, 20 |
| harita_stage15_tam | 20 | 0 | 3744 | 5 | 0 | 0.0 / 15.4 | 10, 13, 15, 18, 20 |
| harita_stage16_tam | 21 | 0 | 3600 | 6 | 2 | 0.0 / 12.7 | 1, 9, 11, 13, 18, 21 |
| harita_stage9_donus | 17 | 0 | 2592 | 4 | 4 | 0.0 / 19.4 | 6, 15, 16, 17 |
| harita_stage10_donus | 18 | 0 | 3816 | 7 | 4 | 0.0 / 15.7 | 2, 6, 9, 12, 13, 17, 18 |
| harita_stage11_donus | 19 | 0 | 2352 | 4 | 3 | 0.0 / 22.4 | 1, 8, 11, 14 |
| harita_stage12_donus | 20 | 0 | 4128 | 6 | 6 | 0.0 / 13.4 | 1, 11, 13, 17, 18, 20 |
| harita_stage15_donus | 20 | 0 | 3984 | 7 | 4 | 0.0 / 15.1 | 7, 10, 11, 15, 17, 19, 20 |
| harita_stage16_donus | 21 | 0 | 3600 | 10 | 6 | 0.0 / 8.0 | 1, 6, 8, 10, 14, 15, 18, 19, 20, 21 |
| harita_stage99_tam | 24 | 2 | 4584 | 4 | 7 | 0.5 / 13.1 | 8, 16, 23, 24 |
| harita_kizilay_tam | 12 | 0 | 2544 | 0 | 5 | 17.0 / 23.6 | - |
| harita_stage4_donus | 17 | 2 | 3648 | 4 | 2 | 0.7 / 14.5 | 9, 15, 16, 17 |
| harita_stage8_donus | 19 | 0 | 4296 | 3 | 2 | 0.0 / 15.1 | 1, 13, 14 |
| harita_stage12_tam | 20 | 0 | 4296 | 6 | 6 | 0.0 / 14.0 | 1, 7, 9, 11, 14, 20 |
| harita_stage13_tam | 19 | 0 | 2760 | 6 | 6 | 0.0 / 20.0 | 2, 4, 11, 14, 18, 19 |
| harita_stage13_donus | 19 | 0 | 2424 | 8 | 10 | 0.0 / 17.8 | 3, 4, 8, 10, 12, 16, 18, 19 |
| harita_stage14_donus | 20 | 0 | 3672 | 1 | 9 | 3.9 / 15.0 | 20 |
