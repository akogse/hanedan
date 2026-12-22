# Yuva yarar önerisi: haritalar GEREKSİZ yuva sayısına göre (çoktan aza) (N189)

`python -E araclar/yuva_oner.py --yaz`: veri ÖNERİSİ (uygulanmadı). Her harita `yuva_yarar_<harita>.json`. Görsel zemin bilinmez: tam haritada yeni yerler 1:1 kontrol edilmeli.

| sıra | harita | tür | GEREKSİZ | çakışan | yuva eski -> yeni | taşınan | kaldırılan | sonra: gereksiz/çakışan | maden (dokunulmaz) |
|---|---|---|---|---|---|---|---|---|---|
| 1 | harita_stage16_donus | donus | 10 | 6 | 21 -> 20 | 10 | 21 | 0/0 | - |
| 2 | harita_stage13_donus | donus | 8 | 10 | 19 -> 19 | 10 | - | 0/0 | - |
| 3 | harita_stage5_donus | donus | 8 | 4 | 17 -> 17 | 8 | - | 0/0 | - |
| 4 | harita_stage10_donus | donus | 7 | 4 | 18 -> 18 | 9 | - | 0/0 | - |
| 5 | harita_stage15_donus | donus | 7 | 4 | 20 -> 20 | 9 | - | 0/0 | - |
| 6 | harita_stage14_tam | tam | 6 | 6 | 20 -> 19 | 8 | 20 | 0/0 | - |
| 7 | harita_stage12_donus | donus | 6 | 6 | 20 -> 17 | 5 | 18, 19, 20 | 0/0 | - |
| 8 | harita_stage12_tam | tam | 6 | 6 | 20 -> 18 | 7 | 15, 20 | 0/0 | - |
| 9 | harita_stage13_tam | tam | 6 | 6 | 19 -> 17 | 6 | 18, 19 | 0/0 | - |
| 10 | harita_stage8_tam | tam | 6 | 2 | 19 -> 19 | 8 | - | 0/0 | - |
| 11 | harita_stage16_tam | tam | 6 | 2 | 21 -> 21 | 7 | - | 0/0 | - |
| 12 | harita_stage5_tam | tam | 6 | 0 | 17 -> 17 | 6 | - | 0/0 | - |
| 13 | harita_stage6_donus | donus | 5 | 6 | 17 -> 13 | 4 | 10, 15, 16, 17 | 0/0 | - |
| 14 | harita_stage7_tam | tam | 5 | 4 | 19 -> 19 | 7 | - | 0/0 | - |
| 15 | harita_stage15_tam | tam | 5 | 0 | 20 -> 19 | 5 | 20 | 0/0 | - |
| 16 | harita_stage99_tam | tam | 4 | 7 | 24 -> 24 | 7 | - | 2/0 | [19, 21] |
| 17 | harita_stage6_tam | tam | 4 | 6 | 17 -> 17 | 6 | - | 0/0 | - |
| 18 | harita_stage7_donus | donus | 4 | 5 | 19 -> 19 | 7 | - | 0/0 | - |
| 19 | harita_stage9_donus | donus | 4 | 4 | 17 -> 17 | 6 | - | 0/0 | - |
| 20 | harita_stage11_donus | donus | 4 | 3 | 19 -> 19 | 7 | - | 0/0 | - |
| 21 | harita_stage4_donus | donus | 4 | 2 | 17 -> 17 | 5 | - | 2/0 | [5, 11] |
| 22 | harita_stage2_tam | tam | 4 | 0 | 11 -> 11 | 4 | - | 0/0 | - |
| 23 | harita_stage9_tam | tam | 3 | 7 | 17 -> 16 | 5 | 16 | 0/0 | - |
| 24 | harita_stage11_tam | tam | 3 | 4 | 19 -> 19 | 5 | - | 0/0 | - |
| 25 | harita_stage4_tam | tam | 3 | 2 | 17 -> 17 | 4 | - | 2/0 | [8, 11] |
| 26 | harita_stage10_tam | tam | 3 | 2 | 15 -> 15 | 6 | - | 0/0 | - |
| 27 | harita_stage8_donus | donus | 3 | 2 | 19 -> 19 | 5 | - | 0/0 | - |
| 28 | harita_stage14_donus | donus | 1 | 9 | 20 -> 20 | 8 | - | 0/0 | - |
| 29 | harita_stage1_tam | tam | 1 | 0 | 12 -> 12 | 2 | - | 0/0 | - |
| 30 | harita_stage3_tam | tam | 1 | 0 | 13 -> 13 | 1 | - | 0/0 | - |
| 31 | harita_stage2_donus | donus | 1 | 0 | 11 -> 11 | 1 | - | 0/0 | - |
| 32 | harita_stage3_donus | donus | 1 | 0 | 13 -> 13 | 2 | - | 0/0 | - |
| 33 | harita_kizilay_tam | tam | 0 | 5 | 12 -> 12 | 2 | - | 0/0 | - |
| 34 | harita_stage1_donus | donus | 0 | 0 | 12 -> 12 | 1 | - | 0/0 | - |
